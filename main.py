from utils.browser import start_browser
from utils.human import delay, scroll
from utils.storage import load_jobs, save_job
from modules.report import generate_report, log
import random
import time

KEYWORD_TARGETS = {
    "data-analyst":5,
    "power-bi":5,
    "bi-analyst":5,
    "analytics":5
}

processed_links = load_jobs()
visited_links = set()

playwright,browser,page = start_browser()

page.goto("https://www.naukri.com")

time.sleep(4)

def pause():
    time.sleep(random.uniform(2.5,5))

def collect_links():

    links = page.eval_on_selector_all(
        "a",
        "elements => elements.map(e => e.href)"
    )

    job_links=[]

    for link in links:

        if link and "/job-listings-" in link:
            job_links.append(link)

    return list(set(job_links))


def answer_chatbot():

    answers = {
        "ctc":"8",
        "current":"8",
        "expected":"12",
        "notice":"30",
        "experience":"4",
        "year":"4",
        "join":"yes",
        "location":"Vadodara"
    }

    for i in range(6):

        pause()

        try:
            question = page.locator("div").last.inner_text().lower()
        except:
            break

        answer="4"

        for key,val in answers.items():
            if key in question:
                answer=val
                break

        try:

            chat_input = page.locator("textarea")

            if chat_input.count()==0:
                break

            chat_input.first.fill(answer)

            chat_input.first.press("Enter")

            pause()

        except:
            break


for keyword,target in KEYWORD_TARGETS.items():

    applied_for_keyword = 0

    print("\nSearching keyword:",keyword)

    for page_no in range(1,6):

        if applied_for_keyword >= target:
            break

        search_url = f"https://www.naukri.com/{keyword}-jobs-{page_no}?experience=3&jobAge=4"

        page.goto(search_url)

        pause()

        for i in range(5):
            scroll(page)

        pause()

        job_links = collect_links()

        print("Page",page_no,"jobs:",len(job_links))

        for link in job_links:

            if applied_for_keyword >= target:
                break

            if link in visited_links:
                continue

            if link in processed_links:
                continue

            visited_links.add(link)

            print("Opening:",link)

            try:
                page.goto(link)
            except:
                continue

            pause()

            scroll(page)

            try:
                title_el = page.query_selector("h1")
                job_title = title_el.inner_text() if title_el else "Unknown"
            except:
                job_title = "Unknown"

            try:
                comp_el = page.query_selector("a.comp-name")
                company = comp_el.inner_text() if comp_el else "Unknown"
            except:
                company = "Unknown"

            try:

                if page.locator("text=Applied").count()>0:

                    log(company,job_title,link,"Already Applied")

                    processed_links.add(link)
                    save_job(link)

                    continue

            except:
                pass

            try:

                apply_btn = page.locator("button:has-text('Apply')")

                if apply_btn.count()==0:

                    log(company,job_title,link,"No Apply Button")

                    processed_links.add(link)
                    save_job(link)

                    continue

                text = apply_btn.first.inner_text().lower()

                if "company site" in text:

                    log(company,job_title,link,"External Apply Skipped")

                    processed_links.add(link)
                    save_job(link)

                    continue

                print("Easy Apply detected")

                apply_btn.first.click()

                pause()

                answer_chatbot()

                applied_for_keyword+=1

                log(company,job_title,link,"Applied")

                processed_links.add(link)
                save_job(link)

                print("Applied:",job_title)

                pause()

            except:

                log(company,job_title,link,"Apply Failed")

                processed_links.add(link)
                save_job(link)

browser.close()

generate_report()

print("\nAutomation finished")