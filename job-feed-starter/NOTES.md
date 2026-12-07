# NOTES
- **Broke:** tests could not import `jobfeed` (no pytest path), so pytest stopped before running anything. Fixed with `pytest.ini` (`pythonpath = .`); tests untouched.
- **Broke:** `min_years` used the last number ("0-2 yrs" → 2); now uses the smallest. `normalize_city` looked up aliases case-sensitively ("Bangalore" missed); now lowercases first.
- **Broke:** `dedupe` was case-sensitive. Bigger issue: company+title+city alone merges *different* posts (e.g. J005 Fresher vs J024 3-5 yrs, same title/city), and since dedupe runs before the fresher filter, a senior post could swallow a fresher one: 42 fresher posts lost.
- **Changed:** dedupe key = company + title + normalized city + URL without query/fragment, all case-insensitive. Checked: all 25 `?utm_source=feed` rows are exact copies of another row. Result: 325 → 300 unique → 206 fresher.
- **Added:** `search(jobs, city, role_contains, fresher_only)` (alias-aware city, case-insensitive title substring, newest first) and `server.py`: `GET /jobs?city=Pune&q=analyst` (+ `fresher=false`), stdlib only, no deps. 5 extra tests in `tests/test_search.py`.
- **Threw away:** an exact-URL-only dedupe (would miss a repost under a new URL) and Flask/FastAPI (one route didn't justify a dependency).
- **Not done / limits:** "Navi Mumbai → Mumbai" alias kept as given, though it's arguably a different city. 17 "Senior ..." titles are tagged Fresher in the data; I trust the experience field and left them in. Ties on `posted_on` keep file order (no time of day in the data).
