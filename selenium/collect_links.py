# Selenium script for job link extraction
import csv
import time
from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager


def collect_job_links(search_term="Data Analyst", location="Remote"):
    data_dir = Path(__file__).resolve().parents[1] / "data" / "raw"
    data_dir.mkdir(parents=True, exist_ok=True)
    output_file = data_dir / "job_links.csv"

    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    wait = WebDriverWait(driver, 20)

    try:
        # Prefer lever.com company boards for reliable scraping in this environment.
        company_boards = [
            "https://jobs.lever.co/spotify",
            "https://jobs.lever.co/twilio",
            "https://jobs.lever.co/cloudflare",
        ]

        job_links = set()
        for url in company_boards:
            print(f"Opening {url}")
            driver.get(url)
            time.sleep(4)

            # collect every lever job link
            anchors = driver.find_elements(By.CSS_SELECTOR, "a[href*='jobs.lever.co']")
            for a in anchors:
                link = a.get_attribute("href")
                if link:
                    # normalize track file by removing query strings and fragments
                    link = link.split('?', 1)[0].split('#', 1)[0].strip()
                    if link.startswith('https://jobs.lever.co/') and link.count('/') >= 4:
                        job_links.add(link)

        if not job_links:
            print("No links extracted from company boards.")
            print("Trying fallback search approach...")
            query = search_term.replace(" ", "+")
            search_url = f"https://jobs.lever.co/search?query={query}"
            print(f"Opening {search_url}")
            driver.get(search_url)

            try:
                wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "a[href*='jobs.lever.co']")))
            except TimeoutException:
                print("No job links found on search page")
            else:
                anchors = driver.find_elements(By.CSS_SELECTOR, "a[href*='jobs.lever.co']")
                for a in anchors:
                    link = a.get_attribute("href")
                    if link:
                        link = link.split('?', 1)[0].split('#', 1)[0].strip()
                        if link.startswith('https://jobs.lever.co/') and link.count('/') >= 4:
                            job_links.add(link)

        if not job_links:
            print("No links extracted")
            return

        with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["job_url"])
            for url in sorted(job_links):
                writer.writerow([url])

        print(f"Saved {len(job_links)} job links to {output_file}")

    finally:
        driver.quit()


if __name__ == "__main__":
    collect_job_links(search_term="Data Analyst", location="Remote")
