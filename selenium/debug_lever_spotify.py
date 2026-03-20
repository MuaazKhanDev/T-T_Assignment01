import requests
from bs4 import BeautifulSoup

r = requests.get('https://jobs.lever.co/spotify', timeout=10)
print('status', r.status_code, 'len', len(r.text))

s = BeautifulSoup(r.text, 'html.parser')
cards = s.select('div.posting')
print('posting cards', len(cards))
if cards:
    first = cards[0].select_one('a')
    print('first href', first['href'] if first else None)

links = [a['href'] for a in s.select('a[href*="jobs.lever.co"]')]
print('lever links', len(links))
print(links[:10])
