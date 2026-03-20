import requests
from bs4 import BeautifulSoup

url='https://jobs.lever.co/spotify/0251983a-03aa-4891-b5fc-a0f07aab4051'
r=requests.get(url, timeout=20)
print('status', r.status_code)

s = BeautifulSoup(r.text, 'html.parser')
print('h1', s.select_one('h1') and s.select_one('h1').text.strip())
print('h2', s.select_one('h2') and s.select_one('h2').text.strip())
print('h3', s.select_one('h3') and s.select_one('h3').text.strip())
print('h4', s.select_one('h4') and s.select_one('h4').text.strip())
print('posting-categories count', len(s.select('span.posting-categories')))
for i,cat in enumerate(s.select('span.posting-categories')):
    print('cat',i,cat.text.strip())

print('description section exists', bool(s.select_one('div.content')))
print('description sample', s.select_one('div.content').text.strip()[:200])

# print the first visible breadcrumb or header
print('body snippet', s.body.text.strip()[:400])
