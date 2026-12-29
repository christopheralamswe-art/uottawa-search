"""Count how often the right page is in the top 3 results."""

import new_questions
import questions
from search import search


def evaluate(name, tests):
    print()
    print(name)
    found = 0
    for query, right_page in tests.items():
        top_3 = [filename for score, filename in search(query)[:3]]
        if right_page in top_3:
            found += 1
            print("YES", query)
        else:
            print("NO ", query)
    print(found, "of", len(tests), "in the top 3")


evaluate("First 20 searches", questions.QUESTIONS)
evaluate("New searches", new_questions.QUESTIONS)