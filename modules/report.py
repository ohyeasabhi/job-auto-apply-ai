import pandas as pd
from datetime import datetime

records = []

def log(company,title,link,status):

    records.append({
        "Company":company,
        "Job Title":title,
        "Link":link,
        "Status":status
    })


def generate_report():

    df = pd.DataFrame(records)

    filename = datetime.now().strftime("%Y-%m-%d_%H-%M-%S") + ".xlsx"

    df.to_excel(filename,index=False)

    print("Report saved:",filename)