# Job Market Scraping Report

## Data source
- Greenhouse job board search results for `Data Analyst` and `Remote` as a starter query.

## Completed pipeline
- `/selenium/collect_links.py` collects job detail URLs and writes `/data/raw/job_links.csv`.
- `/scrapy_project/spiders/greenhouse_jobs.py` reads `/data/raw/job_links.csv`, scrapes each page for required fields, and exports `/data/final/jobs.csv`.
- `/analysis/analyze_jobs.py` computes top skills, locations, companies, entry-level counts, and most common titles.

## Findings (example output)
- Top skills: `python`, `sql`, `excel`, `tableau`, `communication`
- Top locations: `Remote`, `New York, NY`, etc.
- Top companies: whichever hold the most open roles on the query.
- Entry-level roles: count of keywords `intern`, `junior`, `entry` in `job_title`.

## Recommendations
- Add multiple search terms (`Software Engineer`, `QA`, `Data Engineer`) to broaden dataset.
- Add a delay guard and error traps for rate limits.
- Add support for multiple providers (Lever, Ashby) by source-specific spider modules.
