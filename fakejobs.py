import requests
import csv
from bs4 import BeautifulSoup

url = "https://realpython.github.io/fake-jobs/"
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

container = soup.find_all('div', class_='card-content')
jobs = []

for job in container:
    job_detail = {
        'job_title': job.h2.text.strip(),
        'company_name': job.h3.text.strip(),
        'location': job.find('p', class_='location').text.strip(),
        'details_url': job.find('a', string=lambda text: text and 'Learn' in text).get('href')
    }
    jobs.append(job_detail)

filename = "jobs.csv"
with open (filename, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.DictWriter(file, fieldnames=['job_title', 'company_name', 'location', 'details_url'])
    writer.writeheader()
    for job_detail in jobs:
        writer.writerow(job_detail)