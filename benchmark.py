import time
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup
import collections

def benchmark_legacy(links, base_domain):
    visited = set(['http://example.com/page0'])
    queue = ['http://example.com/page1', 'http://example.com/page2']
    url = 'http://example.com'

    start_time = time.time()
    for _ in range(10):
        for href in links:
            full_url = urljoin(url, href)
            # Legacy check
            if urlparse(full_url).netloc == base_domain and full_url not in visited and full_url not in queue:
                queue.append(full_url)
    return time.time() - start_time

def benchmark_optimized(links, base_domain):
    visited = set(['http://example.com/page0'])
    queue = collections.deque(['http://example.com/page1', 'http://example.com/page2'])
    queued_urls = set(queue)
    url = 'http://example.com'

    start_time = time.time()
    for _ in range(10):
        for href in links:
            full_url = urljoin(url, href)
            # Optimized check
            if full_url not in visited and full_url not in queued_urls:
                if urlparse(full_url).netloc == base_domain:
                    queue.append(full_url)
                    queued_urls.add(full_url)
    return time.time() - start_time

links = [f'/page{i}' for i in range(5000)]
links.extend([f'http://external.com/page{i}' for i in range(1000)])
base_domain = 'example.com'

print(f"Legacy: {benchmark_legacy(links, base_domain):.4f}s")
print(f"Optimized: {benchmark_optimized(links, base_domain):.4f}s")
