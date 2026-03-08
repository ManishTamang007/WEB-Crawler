import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import tkinter as tk
from tkinter import scrolledtext
import threading
import time
import urllib.robotparser

visited = set()
results = []

def start_crawl():
    thread = threading.Thread(target=crawl)
    thread.start()

def crawl():

    start_url = url_entry.get().strip()

    if not start_url.startswith("http"):
        start_url = "https://" + start_url

    try:
        depth = int(depth_entry.get())
    except:
        depth = 2

    result_box.delete(1.0, tk.END)
    visited.clear()
    results.clear()

    check_robots(start_url)

    crawl_page(start_url, depth)

def check_robots(url):

    parsed = urlparse(url)
    robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"

    rp = urllib.robotparser.RobotFileParser()
    rp.set_url(robots_url)

    try:
        rp.read()
        result_box.insert(tk.END, f"Robots.txt checked: {robots_url}\n\n")
    except:
        result_box.insert(tk.END, "Robots.txt not found\n\n")

def crawl_page(url, depth):
    if depth == 0 or url in visited:
        return
    try:
        visited.add(url)
        headers = {"User-Agent": "WebCrawlerBot"}
        response = requests.get(url, headers=headers, timeout=5)
        if response.status_code != 200:
            return
        soup = BeautifulSoup(response.text, "html.parser")
        result_box.insert(tk.END, f"Crawled: {url}\n")
        result_box.update()
        results.append(url)
        for link in soup.find_all("a", href=True):
            absolute = urljoin(url, link["href"])
            if absolute.startswith("http") and absolute not in visited:
                result_box.insert(tk.END, f"  Found: {absolute}\n")
                result_box.update()
                crawl_page(absolute, depth - 1)
        time.sleep(1)
    except Exception as e:
        result_box.insert(tk.END, f"Error: {url}\n")

def save_results():

    with open("sitemap.txt", "w", encoding="utf-8") as f:
        for url in results:
            f.write(url + "\n")

    result_box.insert(tk.END, "\nSitemap saved to sitemap.txt\n")

def clear_screen():
    result_box.delete(1.0, tk.END)

# GUI
window = tk.Tk()
window.title("Advanced Web Crawler")
window.geometry("800x550")

tk.Label(window, text="Target URL").pack()

url_entry = tk.Entry(window, width=70)
url_entry.pack()

tk.Label(window, text="Crawl Depth").pack()

depth_entry = tk.Entry(window, width=10)
depth_entry.insert(0, "2")
depth_entry.pack()

tk.Button(window, text="Start Crawl", command=start_crawl).pack(pady=5)

tk.Button(window, text="Save Sitemap", command=save_results).pack(pady=5)

tk.Button(window, text="Clear", command=clear_screen).pack(pady=5)

result_box = scrolledtext.ScrolledText(window, width=95, height=28)
result_box.pack()

window.mainloop()