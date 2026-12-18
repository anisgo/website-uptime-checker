# Website Uptime Checker

A small Python tool that checks whether websites are up, measures response time, and logs every check to a CSV file. A GitHub Actions workflow runs it automatically every hour, for free.

## Features
- Reads any list of URLs from `urls.txt`
- Reports UP / DOWN, HTTP status code and response time (ms)
- Appends results to `results.csv` so you can see history over time
- Exits with an error code if any site is down (useful for automation)
- Runs on a schedule with GitHub Actions, no server needed

## Run it locally
```bash
git clone https://github.com/anisgo/website-uptime-checker.git
cd website-uptime-checker
pip install -r requirements.txt
python uptime_checker.py
```

Example output:
```
STATUS CODE   MS      URL
UP     200    182     https://github.com
UP     200    240     https://www.python.org
DOWN   ERROR  10003   https://this-site-does-not-exist.example

2/3 sites up. Saved to results.csv
```

Options: `--file`, `--output`, `--timeout`. Run `python uptime_checker.py --help`.

## Run it automatically (free)
The workflow in `.github/workflows/uptime.yml` (uploaded as `uptime.yml`, then renamed to that path) runs every hour and commits the new results to this repo. Enable it in the **Actions** tab, or trigger it with **Run workflow**.

## What I learned
- Making HTTP requests and handling timeouts and errors with `requests`
- Reading and writing CSV files
- Command-line arguments with `argparse`
- Scheduling jobs with GitHub Actions (cron)

## Ideas to extend
- Send an email or Telegram alert when a site goes down
- Package it in Docker
- Move it to AWS Lambda + EventBridge
- Build a chart of response times from `results.csv`
