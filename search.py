"""A small search engine for saved uOttawa pages."""

import os

from bs4 import BeautifulSoup

# ---------- Step 1: load the pages ----------

# 1. Make an empty dictionary called pages
pages = {}

# 2. Loop over every filename in the pages folder
#        open the file and read its HTML
#        turn the HTML into plain text
#        store the text in the dictionary, with the filename as the key
for filename in os.listdir("pages"):
    if not filename.endswith(".html"):
        continue  # skip other files, like .DS_Store on a Mac

    with open(os.path.join("pages", filename), encoding="utf-8") as file:
        html = file.read()

    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text(separator=" ", strip=True)
    pages[filename] = text

# 3. Print how many pages you loaded (it should be 20)
print("Loaded", len(pages), "pages")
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
