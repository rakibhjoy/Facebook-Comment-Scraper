# Advanced Facebook Comment Scraper

🚀 **Advanced Facebook Comment Scraper** is a Python-based tool that uses **Selenium** to scrape comments from public Facebook posts. It extracts meaningful comments and saves them in **CSV** and **Excel** formats for further analysis or research.

---

## Features

* Scrapes **Facebook post comments** using multiple strategies.
* Extracts **comment text, user (placeholder), and timestamp (if available)**.
* Saves results in **CSV** and **Excel** formats.
* Captures a **screenshot** of the post for debugging purposes.
* Handles dynamic content loading with Selenium waits.
* Customizable maximum number of comments to scrape.
* Friendly console output for easy monitoring.

---

## Requirements

* Python 3.8+
* Google Chrome
* ChromeDriver (matching your Chrome version)
* Required Python packages:

```bash
pip install selenium pandas openpyxl
```

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/advanced-facebook-scraper.git
cd advanced-facebook-scraper
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Ensure **ChromeDriver** is installed and in your system PATH.

---

## Usage

1. Run the script:

```bash
python main.py
```

2. Input the Facebook post URL when prompted.
3. Input the maximum number of comments to scrape (default is 50).
4. Wait for scraping to complete. A screenshot of the page will be saved automatically.
5. Results are saved as:

* `facebook_comments_advanced.csv`
* `facebook_comments_advanced.xlsx`



I can also make a **more visually attractive version with badges, Python version, GitHub stars, and workflow** if you want it to look fully professional for GitHub.

Do you want me to create that version?
