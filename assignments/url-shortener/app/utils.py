# app/utils.py

import re
import random
import string
from urllib.parse import urlparse

def is_valid_url(url):
    try:
        result = urlparse(url)
        return all([result.scheme in ('http', 'https'), result.netloc])
    except:
        return False

def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))
