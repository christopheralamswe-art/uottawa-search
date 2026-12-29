"""Count how often the right page is in the top 3 results."""

from questions import QUESTIONS
from search import search

found = 0
for query, right_page in QUESTIONS.items():
    top_3 = [filename for score, filename in search(query)[:3]]
    if right_page in top_3:
        found += 1
        print("YES", query)
    else:
        print("NO ", query)

print(found, "of", len(QUESTIONS), "in the top 3")