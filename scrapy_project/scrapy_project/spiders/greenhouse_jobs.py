import csv
import re
from pathlib import Path

import scrapy
from scrapy_project.items import JobItem


class GreenhouseJobsSpider(scrapy.Spider):
    name = 'greenhouse_jobs'
    custom_settings = {
        'FEEDS': {
            str(Path(__file__).resolve().parents[3] / 'data' / 'final' / 'jobs.csv'): {
                'format': 'csv',
                'encoding': 'utf-8',
            }
        }
    }

    def start_requests(self):
        self.logger.info('spider file path: %s', Path(__file__).resolve())
        self.logger.info('spider path parents: %s', [str(p) for p in Path(__file__).resolve().parents[:6]])
        input_path = Path(__file__).resolve().parents[3] / 'data' / 'raw' / 'job_links.csv'
        self.logger.info('input_path computed: %s', input_path)
        if not input_path.exists():
            self.logger.error('job_links.csv not found: %s', input_path)
            return

        with input_path.open(newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                url = row.get('job_url')
                if url:
                    yield scrapy.Request(url=url.strip(), callback=self.parse)

    def parse(self, response):
        item = JobItem()
        item['job_url'] = response.url

        if 'jobs.lever.co' in response.url:
            item['job_title'] = response.css('h2::text').get(default='').strip()
            company = response.url.split('/')[3] if len(response.url.split('/')) > 3 else ''
            item['company_name'] = company.title().replace('-', ' ')

            item['location'] = response.css('span.sort-by-location::text').get(default='').strip()
            item['department'] = response.css('span.sort-by-team::text').get(default='').strip()
            item['employment_type'] = response.css('span.sort-by-time::text').get(default='').strip()
            item['posted_date'] = response.css('span.sort-by-posted::text').get(default='').strip()

            desc = response.css('div.content').get(default='')
            item['job_description'] = ' '.join(response.css('div.content *::text').getall()).strip()

            bullets = response.css('div.content li::text').getall()
            if bullets:
                item['required_skills'] = ', '.join([b.strip() for b in bullets if b.strip()])
            else:
                text = item['job_description'].lower()
                skill_keywords = ['python', 'sql', 'pandas', 'java', 'javascript', 'react', 'aws', 'docker', 'excel', 'tableau', 'communication', 'team']
                item['required_skills'] = ', '.join([kw for kw in skill_keywords if kw in text])

            item['experience_level'] = 'Junior' if any(x in item['job_title'].lower() for x in ['junior', 'entry', 'intern']) else 'Mid/Senior'
            item['salary'] = ''

            yield item
            return

        item['job_title'] = response.css('h1::text').get(default='').strip()
        item['company_name'] = response.css('[data-company-name]::text').get() or response.css('meta[property="og:site_name"]::attr(content)').get() or ''

        location = response.css('.location::text').get() or ''
        item['location'] = location.strip()

        department = response.xpath("//span[contains(@class,'department')]/text() | //div[contains(@class,'department')]/text()").get() or ''
        item['department'] = department.strip()

        employment_type = response.xpath("//strong[text()='Type']/following-sibling::text() | //span[contains(text(),'Full-time') or contains(text(),'Part-time') or contains(text(),'Internship')]/text()").get()
        item['employment_type'] = employment_type.strip() if employment_type else ''

        posted_date = response.xpath("//span[contains(@class,'posting-date')]/text() | //p[contains(text(),'Posted')]/text()").get() or ''
        item['posted_date'] = posted_date.strip()

        description_parts = response.css('.content .section .body *::text, .job-description *::text, .opening .desc *::text').getall()
        item['job_description'] = ' '.join([p.strip() for p in description_parts if p.strip()])

        bullets = response.css('ul li::text').getall()
        if bullets:
            item['required_skills'] = ', '.join([b.strip() for b in bullets if len(b.strip()) > 3])
        else:
            text = item['job_description'].lower()
            skill_keywords = ['python', 'sql', 'pandas', 'java', 'javascript', 'react', 'aws', 'docker', 'excel', 'tableau', 'communication', 'team']
            item['required_skills'] = ', '.join([kw for kw in skill_keywords if kw in text])

        experience = response.xpath("//span[contains(text(),'Junior') or contains(text(),'Entry') or contains(text(),'Senior')]/text()").get() or ''
        item['experience_level'] = experience.strip()

        salary = response.xpath("//span[contains(text(),'Salary') or contains(text(),'Compensation')]/text()").get() or ''
        item['salary'] = salary.strip()

        yield item
