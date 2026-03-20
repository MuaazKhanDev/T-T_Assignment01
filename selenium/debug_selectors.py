from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

options = webdriver.ChromeOptions()
options.add_argument('--headless=new')
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

try:
    url = 'https://boards.greenhouse.io/stripe'
    driver.get(url)
    time.sleep(7)
    print('title', driver.title)

    anchors = driver.find_elements(By.CSS_SELECTOR, '#openings li a')
    print('openings #openings li a', len(anchors))

    anchors2 = driver.find_elements(By.CSS_SELECTOR, 'a[href*="greenhouse.io"]')
    print('anchors greenhouse', len(anchors2))
    for a in anchors2[:20]:
        print('-', a.get_attribute('href'))

    links = driver.find_elements(By.CSS_SELECTOR, 'a')
    print('total anchors', len(links))

    page = driver.page_source
    print('page length', len(page))
    if 'whitehouse' in page.lower():
        print('contains greenhouse string')
finally:
    driver.quit()