# uOttawa Search Engine

A small search engine for public University of Ottawa web pages, written in Python. Type one or more words and it lists the matching pages, best match first.

**Status:** in progress. It currently searches 20 pages from the terminal.

## Example

```
Search (or q to quit): the deadlines
5 pages found
4.16 study_undergraduate-studies.html
1.39 study_applying-uottawa.html
1.39 study.html
1.39 en_current-students.html
1.39 campus-life.html
```

"The" is on every page, so it adds nothing to the score. "Deadlines" is rarer, so it decides the order.

## How it works

1. `save_pages.py` downloads 20 public pages, waiting one second between requests.
2. `search.py` pulls the main text out of each page with BeautifulSoup and splits it into lowercase words.
3. Each page is scored with TF-IDF: how often a search word appears on the page, times how rare that word is across all pages.

## Run it

On a Mac, with Python 3 installed:

```
git clone https://github.com/christopheralamswe-art/uottawa-search.git
cd uottawa-search
python3 -m venv .venv
source .venv/bin/activate
pip install requests beautifulsoup4
python save_pages.py
python search.py
```

The downloaded pages aren't included here because they are uOttawa's content.

## Known limits

- It matches exact words only, so "exam" doesn't find "exams".
- Long pages have an advantage because they repeat words more often.

## Next steps

- [ ] Add more pages
- [ ] Match different forms of a word
- [ ] Add a web page with a search box
- [ ] Measure how often the right page comes first

This is a student project and is not affiliated with the University of Ottawa.
