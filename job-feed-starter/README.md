# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## Run it
```
pip install pytest && pytest -q          # 8 tests: 3 original + 5 for search()
python server.py                          # PORT env var, default 8000
curl 'localhost:8000/jobs?city=Pune&q=analyst'
```
`GET /jobs` params: `city` (aliases + any case, e.g. `bangalore`), `q` (title substring), `fresher=false` to include all experience levels. Returns a JSON list, newest first. See `NOTES.md`.
