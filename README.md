# Qualify

Probability simulator for cricket qualification scenarios based on live points table and fixture data.

## Why This Project Exists

When tournaments get close, fans want to know which teams are likely to qualify under different match outcomes.
This project fetches current points/NRR and upcoming fixtures, simulates all possible result combinations, and estimates qualification probabilities.

## What It Does

1. Scrapes current points table data from Cricbuzz.
2. Scrapes remaining match fixtures from ESPN Cricinfo.
3. Enumerates all possible match result combinations.
4. Computes qualification probability for each team.
5. Prints a likely winner for each remaining fixture based on qualifying scenarios.

## Tech Stack

1. Python
2. Scrapy for web scraping
3. termcolor for CLI output
4. python-dotenv for lightweight state

## Project Structure

- main.py: orchestrates scraping + simulation and prints probabilities
- points_table.py: scraper for team points + NRR
- matches.py: scraper for upcoming fixtures
- points_table.json: generated points/NRR snapshot
- matches.json: generated fixtures snapshot

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

You can press Enter at both prompts to use the default tournament URLs.

## Example Output

```text
India: 92.3%
Australia: 78.1%
...
TeamA vs TeamB                TeamA
```

## Limitations

1. Depends on external site HTML structure.
2. Assumes binary match outcomes (no tie/no result modeling).
3. Targeted to a tournament schedule URL at run-time.

## What I Built

1. End-to-end pipeline from live scrape to combinatorial simulation.
2. Team probability evaluation from points + NRR sorting logic.
3. Scenario aggregation to derive likely outcomes from qualification constraints.

## Roadmap

1. Add tie/no-result probability support.
2. Add export to CSV/JSON for analysis.
3. Add unit tests for ranking and probability calculations.
4. Add reusable CLI flags to avoid interactive prompts.
