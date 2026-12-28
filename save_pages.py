"""Download 20 public uOttawa pages and save them in the pages folder."""

import os
import time

import requests

BASE = "https://www.uottawa.ca/"
PATHS = [
    "about-us/",
    "about-us/faculties",
    "about-us/careers",
    "about-us/media",
    "about-us/administration-services/human-resources",
    "about-us/administration-services/facilities/campus-maps",
    "about-us/administration-services/office-chief-risk-officer/parking",
    "alumni/",
    "campus-life/",
    "campus-life/health-wellness/immediate-support",
    "campus-life/welcome-week",
    "en/current-students",
    "en/contact",
    "giving",
    "library/",
    "research-innovation/",
    "study/",
    "study/applying-uottawa",
    "study/graduate-studies",
    "study/undergraduate-studies",
]

os.makedirs("pages", exist_ok=True)

saved = 0
for path in PATHS:
    # "about-us/careers" becomes "about-us_careers.html"
    filename = path.strip("/").replace("/", "_") + ".html"

    try:
        response = requests.get(BASE + path, timeout=20)
    except requests.RequestException as error:
        print("FAILED", path, error)
        continue

    if response.status_code == 200:
        with open(os.path.join("pages", filename), "w", encoding="utf-8") as file:
            file.write(response.text)
        saved += 1
        print("Saved", filename)
    else:
        print("FAILED", path, "status code", response.status_code)

    time.sleep(1)  # wait a second between downloads to be polite to the server

print("Saved", saved, "of", len(PATHS), "pages")
