import csv
import re
from pathlib import Path

from scrapy.exceptions import DropItem


class DeduplicateAndCleanPipeline:
    def __init__(self):
        self.seen_urls = set()

    def process_item(self, item, spider):
        url = item.get('job_url')
        if not url:
            raise DropItem('Missing job_url')

        if url in self.seen_urls:
            raise DropItem(f'Duplicate job url: {url}')
        self.seen_urls.add(url)

        item['job_title'] = self.clean_text(item.get('job_title'))
        item['company_name'] = self.clean_text(item.get('company_name'))
        item['location'] = self.clean_text(item.get('location'))
        item['department'] = self.clean_text(item.get('department'))
        item['employment_type'] = self.clean_text(item.get('employment_type'))
        item['posted_date'] = self.clean_text(item.get('posted_date'))
        item['job_description'] = self.clean_text(item.get('job_description'))
        item['required_skills'] = self.clean_text(item.get('required_skills'))

        bad_titles = {'company_name', 'department', 'employment_type', 'posted_date', 'job_description', ''}
        if item['job_title'].strip().lower() in bad_titles:
            raise DropItem(f'Invalid job title: {item["job_title"]}')

        return item

    @staticmethod
    def clean_text(val):
        if not val:
            return ''
        if isinstance(val, list):
            val = ' '.join([str(x) for x in val if x])
        val = str(val).strip()
        val = re.sub(r'\s+', ' ', val)
        return val
