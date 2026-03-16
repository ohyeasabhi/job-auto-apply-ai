# AI Job Auto Apply Bot (Naukri Automation)

A Python automation tool that automatically searches and applies for relevant jobs on **Naukri.com** using the **Easy Apply** feature.

The system scans job listings across multiple keywords, applies filters such as experience level and job age, and automatically submits applications while logging all activity into a structured Excel report.

---

## Key Features

* Automated job search for multiple keywords
* Applies **only Easy Apply jobs**
* Skips **external application links**
* Automatically answers recruiter chatbot questions
* Filters jobs by **experience level**
* Filters jobs by **job posting age**
* Multi-page scanning to discover more jobs
* Prevents duplicate job applications
* Stores processed jobs locally
* Generates timestamped Excel reports of all actions

---

## Job Filters Used

The automation applies the following filters before applying:

* Job posted within **last 4 days**
* Experience range around **4 years**
* Only **Easy Apply** jobs
* Maximum **5 applications per keyword**

---

## Keywords Used

The automation searches jobs for the following keywords:
```
* Data Analyst
* Power BI
* BI Analyst
* Analytics
```
Each keyword can apply to **5 jobs**, making a total possible **20 applications per run**.

---

## Technologies Used

* Python
* Playwright (Browser Automation)
* Pandas (Data Processing)
* OpenPyXL (Excel Export)
* Web Automation Techniques

---
```
## Project Structure

job-auto-apply-ai
│
├── main.py
├── requirements.txt
├── README.md
│
├── modules
│   └── report.py
│
├── utils
│   ├── browser.py
│   ├── human.py
│   └── storage.py
```
---

## Installation

Clone the repository:
```
git clone https://github.com/YOUR_USERNAME/ai-job-auto-apply.git
```
Move into the project folder:
```
cd ai-job-auto-apply
```
Install dependencies:
```
pip install -r requirements.txt
```
Install Playwright browser:
```
playwright install
```
---

## Running the Automation

Run the script using:
```
python main.py
```
The browser will open and use a **persistent login session** so you only need to log in once.

---

## Output

After execution, the script generates a timestamped Excel report:

YYYY-MM-DD_HH-MM-SS.xlsx

The report includes:

* Company Name
* Job Title
* Job Link
* Application Status

Example statuses:

* Applied
* External Apply Skipped
* Already Applied
* No Apply Button
* Apply Failed

---

## Safety and Automation Design

The automation includes several mechanisms to reduce bot detection risk:

* Randomized human-like delays
* Scrolling behavior simulation
* Duplicate job detection
* Session-based job memory

---

## Disclaimer

This project is intended for **learning automation and web scraping techniques**.
Users should ensure compliance with the platform's terms of service before using such tools.

---

## Author

Abhishray Gangwar
