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
