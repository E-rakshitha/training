# Website / API Response Monitor

Checks a list of web/API endpoints, records status code and response time,
handles timeouts/connection errors, and produces a console result, a CSV report and a log file.

## Structure
```
api_monitor/
├── app.py            # Streamlit dashboard
├── monitor.py        # Participant 1: config loading, requests, response handling
├── reporter.py       # Participant 2: logging, CSV + console report, summary
├── demo.py           # Console demo (python demo.py)
├── test.py           # Unit tests (mocked, no network)
├── config.json       # Endpoint list + thresholds
├── requirements.txt
├── __init__.py
├── logs/monitor.log  # created at runtime
└── reports/*.csv     # created at runtime
```

## Setup
```
python -m venv venv
venv\Scripts\activate        # Windows   (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
```

## Run
```
python demo.py               # console + CSV + log
streamlit run app.py         # dashboard
python -m unittest test -v   # tests
```

## Config format
```json
{
  "settings": {"default_timeout": 5, "default_expected_status": 200, "slow_threshold_ms": 1500},
  "endpoints": [
    {"name": "Google", "url": "https://www.google.com"},
    {"name": "Custom", "url": "https://...", "expected_status": 404, "timeout": 2}
  ]
}
```

## Status meanings
| Status  | Meaning |
|---------|---------|
| UP      | Expected status code, within slow threshold |
| SLOW    | Expected status code but slower than threshold |
| DOWN    | Unexpected status code |
| TIMEOUT | No response within timeout |
| ERROR   | Connection/DNS/other failure |
