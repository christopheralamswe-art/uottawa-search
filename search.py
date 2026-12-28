"""A small search engine for saved uOttawa pages."""
import re

import os

import math

from bs4 import BeautifulSoup

def split_words(text):
    return re.findall(r"[\w-]+", text.lower())

# Step 1: load the pages
pages = {}

for filename in os.listdir("pages"):
    if not filename.endswith(".html"):
        continue  # skip other files, like .DS_Store on a Mac

    with open(os.path.join("pages", filename), encoding="utf-8") as file:
        html = file.read()

    soup = BeautifulSoup(html, "html.parser")
    main = soup.find("main") or soup  # leave out the menus
    text = main.get_text(separator=" ", strip=True)
    pages[filename] = text

print("Loaded", len(pages), "pages")

# Step 2: search the pages
# Step 2: split every page into words once
page_words = {}
for filename, text in pages.items():
    page_words[filename] = split_words(text)


def rarity(word):
    pages_with_word = 0
    for words in page_words.values():
        if word in words:
            pages_with_word += 1
    if pages_with_word == 0:
        return 0
    return math.log(len(page_words) / pages_with_word)


# Step 3: search the pages
while True:
    query = input("Search (or q to quit): ").lower().strip()
    if query == "q":
        break

    query_words = split_words(query)
    results = []
    for filename, words in page_words.items():
        score = 0
        for word in query_words:
            score += words.count(word) * rarity(word)
        if score > 0:
            results.append((score, filename))

    results.sort(reverse=True)
    print(len(results), "pages found")
    for score, filename in results:
        print(round(score, 2), filename)
