import requests

url='https://jobs.lever.co/cloudflare?team=Engineering'
resp=requests.get(url, timeout=30)
print('status', resp.status_code)
print('len', len(resp.text))
print('contains job link', 'data-qa' in resp.text)
print('contains lever', 'lever.co' in resp.text)

# sample extraction of job links
import re
links = re.findall(r'href="(https://jobs.lever.co/[^"]+)"', resp.text)
print('found', len(links))
print(links[:10])
