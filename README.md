# Assignment 1: Selenium + Scrapy Job Market Scraper

This repository implements the assignment requirements for collecting and analyzing public job listings from approved sources using Selenium and Scrapy.

## Structure
- `/selenium`: Selenium script for dynamic page navigation and job URL harvesting
- `/scrapy_project`: Scrapy project for structured detail extraction
- `/data/raw`: Job links produced by Selenium
- `/data/final`: Final `jobs.csv` output from Scrapy
- `/analysis`: Analysis script for insights
- `/docs`: Reporting, assumptions, and README notes

## Quick usage
1. Create venv and install dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

2. Run Selenium link collection:

```bash
python selenium/collect_links.py
```

3. Run Scrapy crawl and export CSV:

```bash
cd scrapy_project
scrapy crawl greenhouse_jobs
```

4. Run analysis:

```bash
python analysis/analyze_jobs.py
```

## Data source
- Greenhouse job board search (public) for role keywords like `Data Analyst`, `Software Engineer`, `Intern`.

## Outputs
- `/data/raw/job_links.csv`
- `/data/final/jobs.csv`
- `/docs/report.md`
