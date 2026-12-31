"""A web page for the uOttawa search engine."""

import os

from bs4 import BeautifulSoup
from flask import Flask, render_template_string, request

from search import search

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>uOttawa Student Search</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 680px; margin: 60px auto; padding: 0 20px; color: #222; }
    h1 { color: #8f001a; }
    form { display: flex; gap: 8px; }
    input { flex: 1; min-width: 0; padding: 12px; font-size: 16px; border: 1px solid #999; border-radius: 8px; }
    button { padding: 12px 20px; font-size: 16px; color: white; background: #8f001a; border: 0; border-radius: 8px; }
    .result { margin: 24px 0; }
    .result a { font-size: 18px; color: #8f001a; }
    .address { font-size: 13px; color: #666; overflow-wrap: anywhere; }
  </style>
</head>
<body>
  <h1>uOttawa Student Search</h1>
  <form>
    <input name="q" value="{{ query }}" placeholder="Try: final exam schedule" aria-label="Search" autofocus>
    <button>Search</button>
  </form>

  {% for result in results %}
    <div class="result">
      <a href="{{ result.url }}">{{ result.title }}</a>
      <div class="address">{{ result.url }}</div>
    </div>
  {% endfor %}

  {% if query and not results %}
    <p>No pages found. Try different words.</p>
  {% endif %}

  <p class="address">A student project, not an official uOttawa site.</p>
</body>
</html>
"""


def page_url(filename):
    """Turn a saved filename back into its web address."""
    path = filename.removesuffix(".html").replace("_", "/")
    if "/" not in path:
        path += "/"  # main sections, like campus-life/, need the slash
    return "https://www.uottawa.ca/" + path


def page_title(filename):
    """Read the title out of a saved page."""
    with open(os.path.join("pages", filename), encoding="utf-8") as file:
        soup = BeautifulSoup(file.read(), "html.parser")
    if soup.title:
        return soup.title.get_text().split("|")[0].strip()
    return filename


@app.route("/")
def home():
    query = request.args.get("q", "").strip()
    results = []
    if query:
        for score, filename in search(query)[:10]:
            results.append({"title": page_title(filename), "url": page_url(filename)})
    return render_template_string(PAGE, query=query, results=results)


if __name__ == "__main__":
    app.run(port=8000)