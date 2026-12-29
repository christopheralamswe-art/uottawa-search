"""Download up to 200 public uOttawa pages by following links."""

import os
import time
from urllib.parse import urljoin, urlparse
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup

SITE = "https://www.uottawa.ca"
MAX_PAGES = 3000
START = [
    SITE + "/en/current-students",
    SITE + "/study/new-students",
    SITE + "/study/undergraduate-studies",
    SITE + "/campus-life/",
    SITE + "/campus-life/health-wellness",
    SITE + "/library/services",
    SITE + "/about-us/information-technology/services",
    SITE + "/about-us/leadership-governance/policies-regulations",
]


def clean_link(page_url, href):
    """Return the full address, or None if it's not a www.uottawa.ca page."""
    parts = urlparse(urljoin(page_url, href))
    if parts.netloc != "www.uottawa.ca":
        return None
    path = parts.path.strip("/")
    if "/" not in path and path not in ("", "en", "fr"):
        path += "/"  # main sections, like campus-life/, need the slash
    return SITE + "/" + path


# Step 1: read the site's rules for crawlers
rules_page = requests.get(SITE + "/robots.txt", timeout=20)
rules_page.raise_for_status()  # stop here if the rules can't be read
rules = RobotFileParser()
rules.parse(rules_page.text.splitlines())

# Step 2: visit pages, adding new links to the end of the line
os.makedirs("pages", exist_ok=True)
to_visit = list(START)
seen = set(START)
saved = 0

while to_visit and saved < MAX_PAGES:
    url = to_visit.pop(0)
    if not rules.can_fetch("*", url):
        continue

    time.sleep(1)  # be polite to the server
    try:
        response = requests.get(url, timeout=20)
    except requests.RequestException as error:
        print("FAILED", url, error)
        continue

    # skip errors, other sites, and files that aren't web pages
    is_html = "text/html" in response.headers.get("Content-Type", "")
    if response.status_code != 200 or not is_html or not clean_link(url, response.url):
        print("SKIPPED", url)
        continue

    soup = BeautifulSoup(response.text, "html.parser")
    language = soup.html.get("lang", "en") if soup.html else "en"
    if not language.startswith("en"):
        continue  # English only for now

    name = urlparse(url).path.strip("/").replace("/", "_") or "home"
    filename = name + ".html"
    with open(os.path.join("pages", filename), "w", encoding="utf-8") as file:
        file.write(response.text)
    saved += 1
    print(saved, filename)

    for tag in soup.find_all("a", href=True):
        link = clean_link(url, tag["href"])
        if link and link not in seen:
            seen.add(link)
            to_visit.append(link)

print("Saved", saved, "pages")