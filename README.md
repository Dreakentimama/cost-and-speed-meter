# Cost and Speed Meter

**Compare what AI models cost, how fast they are and how often they pass.**

The cheapest model per call is not always the cheapest per correct answer.

![Cost and Speed Meter screenshot](screenshot.png)

The table and charts compare each model. **The models, runs and prices are made up.** Type real prices in the sidebar.

## How it works

```
runs + prices  ->  meter.py  ->  table and charts
```

## Run it

You need Python 3 and Git.

```bash
git clone https://github.com/Dreakentimama/cost-and-speed-meter.git
cd cost-and-speed-meter
pip install -r requirements.txt
streamlit run app.py
```

Your browser opens at http://localhost:8501. No API key is needed.

## Try this

1. Change a price in the sidebar.
2. Upload your own runs.
3. Break it: set one run of a model to 60 seconds. The median barely shows it.

## What is in the folder

| File | What it does |
|---|---|
| `meter.py` | The sums |
| `app.py` | The web page |
| `fixtures/` | Sample runs and prices |

## Data format

Run: `{"model", "input_tokens", "output_tokens", "seconds", "passed"}`. Prices are per million tokens.

## Run the tests

```bash
python -m unittest discover -s tests -t .
```

## Limits / What this does NOT stop

- It does not call models or look up prices.
- A median hides rare slow runs.
- Discounts, caching and extra fees are not counted.
- Three runs are far too few to choose a model.
