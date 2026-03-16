import json
import os

FILE = "processed_jobs.json"

def load_jobs():

    if not os.path.exists(FILE):
        return set()

    with open(FILE,"r") as f:
        return set(json.load(f))


def save_job(link):

    jobs = load_jobs()

    jobs.add(link)

    with open(FILE,"w") as f:
        json.dump(list(jobs),f)