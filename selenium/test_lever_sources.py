import requests, re
urls=['https://jobs.lever.co/spotify','https://jobs.lever.co/twilio','https://jobs.lever.co/coinbase','https://jobs.lever.co/zoom']
for u in urls:
    try:
        r=requests.get(u, timeout=8)
        hs=bool(re.search(r'https://jobs.lever.co/[^"]+', r.text))
        print(u, r.status_code, 'len', len(r.text), 'has', hs)
    except Exception as e:
        print(u, 'ERR', e)
