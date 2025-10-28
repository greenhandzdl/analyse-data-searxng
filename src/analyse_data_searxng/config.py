import os
from dotenv import load_dotenv


def load_config():
    """
    Load configuration from .env file
    """
    load_dotenv()
    
    config = {
        'SEARXNG_HOST': os.getenv('SEARXNG_HOST', 'localhost'),
        'SEARXNG_PORT': int(os.getenv('SEARXNG_PORT', 8888)),
        'KEY_WORDS': os.getenv('KEY_WORDS', ''),
        'TIME_INTERVAL': os.getenv('TIME_INTERVAL', 'month'),
        'LIMITS': int(os.getenv('LIMITS', 300)),
        'FONT_DIR': os.getenv('FONT_DIR', './fonts'),
        'OUTPUT_DIR': os.getenv('OUTPUT_DIR', './output'),
        'OUTPUT_DATA': os.getenv('OUTPUT_DATA', './output/json'),
        'OUTPUT_DB': os.getenv('OUTPUT_DB', './output/db'),
        'OUTPUT_PIC': os.getenv('OUTPUT_PIC', './output/pic'),
    }
    
    return config