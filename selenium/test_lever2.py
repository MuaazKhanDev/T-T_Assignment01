import requests, re
urls = ['https://jobs.lever.co/spotify', 'https://jobs.lever.co/uber', 'https://jobs.lever.co/stripe', 'https://jobs.lever.co/google']
for u in urls:
    try:
        r = requests.get(u, timeout=6)
        has = bool(re.search(r'https://jobs.lever.co/[^\"]+', r.text))
        print(u, r.status_code, 'len', len(r.text), 'has', has)
        if has:
            print(r.text[:600])
    except Exception as exc:
        print(u, 'error', exc)
