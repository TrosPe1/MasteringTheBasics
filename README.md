# 9 Beginner Python Console Projects

A humble, hands-on collection of **9 small Python projects** I built to master the basics.  
Each project is a single, runnable script with clear input/output in the terminal.

> Goals: practice Python fundamentals, get comfortable with user input, control flow, functions, simple files/APIs, and basic scraping.

---

## Getting Started

### Prerequisites
- Python 3.10+
- (Recommended) a virtual environment

```bash
# create & activate a venv (Windows PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

### Install dependencies (only needed for projects that use requests/BeautifulSoup)
```bash
pip install -r requirements.txt
```

### Run any project
```bash
python <script_name>.py
# e.g.
python calc.py
python guess.py
```

---

## Projects

### 1) Simple Calculator — `calc.py`
Basic four operations with input validation. Great warm‑up for functions, branching, and loops.
- Run: `python calc.py`

### 2) Number Guessing Game — `guess.py`
Try to guess a random number from 1–10. Repeats until you choose to stop.
- Run: `python guess.py`

### 3) Rock–Paper–Scissors — `rps.py`
Play 5 rounds against the computer. Tracks round wins and declares the match result.
- Run: `python rps.py`

### 4) To‑Do List (in‑memory) — `to_do_lst.py`
Add, view, and delete tasks in a simple list. Practice control flow and lists.
- Run: `python to_do_lst.py`

### 5) Expense Tracker (JSON storage) — `expense_tracker.py`
Add/delete expenses stored in a JSON file and view monthly totals vs. your income.
- Data file path used by the script: `expense_tracker/expenses.json` (create folders if needed)
- Run: `python expense_tracker.py`

### 6) Input Story Generator — `inp_story_generator.py`
Enter four words (place/adjective/animal/past‑tense verb); the script assembles a random short story. Optional save to `inp_story_generator/stories.txt`.
- Run: `python inp_story_generator.py`

### 7) Currency Converter — `currency_converter.py`
Converts between EUR/USD/GBP using the Frankfurter API. Good intro to HTTP requests & JSON parsing.
- Run: `python currency_converter.py`

### 8) Weather App — `weather_app.py`
Type a city and choose how many days (1–5). Uses Open‑Meteo (plus their geocoding service) to show temps, precipitation probability, WMO weather codes (mapped to human‑readable strings), wind direction (degrees → compass), and max wind speed.
- Run: `python weather_app.py`

### 9) Web Scraper (Books to Scrape) — `web_scraper.py`
Scrapes book titles, ratings, prices from https://books.toscrape.com/ with BeautifulSoup, filters by max price & min rating, and writes results to `web_scraper/books.txt`. Also follows pagination.
- Run: `python web_scraper.py`