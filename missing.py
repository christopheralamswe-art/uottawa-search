"""List the test searches whose right page hasn't been saved."""

import os

from questions import QUESTIONS

for query, right_page in QUESTIONS.items():
    if not os.path.exists(os.path.join("pages", right_page)):
        print("MISSING", query)