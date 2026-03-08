import unittest
from urllib.parse import urlparse, urljoin

# Example functions from crawler logic

def format_url(url):
    if not url.startswith("http"):
        url = "https://" + url
    return url

def get_robots_url(url):
    parsed = urlparse(url)
    return f"{parsed.scheme}://{parsed.netloc}/robots.txt"

class TestWebCrawler(unittest.TestCase):

    # Test URL formatting
    def test_format_url(self):
        self.assertEqual(format_url("google.com"), "https://google.com")
        self.assertEqual(format_url("https://example.com"), "https://example.com")

    # Test robots.txt generation
    def test_robots_url(self):
        url = "https://example.com/page"
        robots = get_robots_url(url)
        self.assertEqual(robots, "https://example.com/robots.txt")

    # Test URL joining
    def test_url_join(self):
        base = "https://example.com"
        link = "/about"
        result = urljoin(base, link)
        self.assertEqual(result, "https://example.com/about")

    # Test URL parsing
    def test_url_parse(self):
        url = "https://example.com/test"
        parsed = urlparse(url)
        self.assertEqual(parsed.netloc, "example.com")

if __name__ == "__main__":
    unittest.main()