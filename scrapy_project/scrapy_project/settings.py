# Scrapy spider for job data extraction
BOT_NAME = 'scrapy_project'

SPIDER_MODULES = ['scrapy_project.spiders']
NEWSPIDER_MODULE = 'scrapy_project.spiders'

ROBOTSTXT_OBEY = True
CONCURRENT_REQUESTS = 8
DOWNLOAD_DELAY = 1
AUTOTHROTTLE_ENABLED = True
AUTOTHROTTLE_START_DELAY = 1
AUTOTHROTTLE_MAX_DELAY = 5

ITEM_PIPELINES = {
    'scrapy_project.pipelines.DeduplicateAndCleanPipeline': 300,
}

FEEDS = {
    'data/final/jobs.csv': {
        'format': 'csv',
        'encoding': 'utf-8',
        'store_empty': False,
        'fields': [
            'job_title', 'company_name', 'location', 'department', 'employment_type', 'posted_date', 'job_url', 'job_description', 'required_skills', 'experience_level', 'salary'
        ],
    }
}
