"""A small search engine for saved uOttawa pages."""

import math
import os
import re

from bs4 import BeautifulSoup


def split_words(text):
    return re.findall(r"[\w-]+", text.lower())


# Step 1: load the pages and split each one into words
page_words = {}

for filename in os.listdir("pages"):
    if not filename.endswith(".html"):
        continue  # skip other files, like .DS_Store on a Mac

    with open(os.path.join("pages", filename), encoding="utf-8") as file:
        html = file.read()

    soup = BeautifulSoup(html, "html.parser")
    main = soup.find("main") or soup  # leave out the menus
    text = main.get_text(separator=" ", strip=True)
    page_words[filename] = split_words(text)

print("Loaded", len(page_words), "pages")


def rarity(word):
    pages_with_word = 0
    for words in page_words.values():
        if word in words:
            pages_with_word += 1
    if pages_with_word == 0:
        return 0
    return math.log(len(page_words) / pages_with_word)


# Step 2: score every page and return the best ones first
def search(query):
    weights = {}
    for word in split_words(query):
        weights[word] = rarity(word)

    results = []
    for filename, words in page_words.items():
        score = 0
        for word, weight in weights.items():
            score += words.count(word) * weight
        if score > 0:
            results.append((score, filename))

    results.sort(reverse=True)
    return results


# Step 3: ask for searches, but only when you run this file directly
if __name__ == "__main__":
    while True:
        query = input("Search (or q to quit): ").lower().strip()
        if query == "q":
            break

        results = search(query)
        print(len(results), "pages found")
        for score, filename in results[:10]:
            print(round(score, 2), filename)