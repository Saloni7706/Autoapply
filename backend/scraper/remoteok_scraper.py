import requests
from bs4 import BeautifulSoup

def fetch_remoteok_jobs(query="python"):
    url = f"https://remoteok.com/remote-{query}-jobs"
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        return {"error": "Failed to fetch jobs"}

    soup = BeautifulSoup(response.text, "html.parser")
    jobs = []

    job_rows = soup.find_all("tr", class_="job")
    for job in job_rows:
        try:
            title = job.find("h2").text.strip()
            company = job.find("h3").text.strip()
            link = "https://remoteok.com" + job.get("data-href")
            jobs.append({
                "title": title,
                "company": company,
                "link": link
            })
        except:
            continue

    return jobs
