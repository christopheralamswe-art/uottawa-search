"""A small search engine for saved uOttawa pages."""

import os

from bs4 import BeautifulSoup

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
while True:
    word = input("Search (or q to quit): ").lower().strip()
    if word == "q":
        break

    results = []
    for filename, text in pages.items():
        count = text.lower().split().count(word)
        if count > 0:
            results.append((count, filename))

    results.sort(reverse=True)
    print(len(results), "pages found")
    for count, filename in results:
        print(count, filename)
