from jobfeed.feed import load, search, fresher_feed, dedupe

JOBS = load()

def test_search_city_alias_and_query_case():
    res = search(JOBS, city="bangalore", role_contains="ANALYST")
    assert res and all(j["city"] == "Bengaluru" and "analyst" in j["title"].lower() for j in res)

def test_search_newest_first():
    dates = [j["posted_on"] for j in search(JOBS)]
    assert dates == sorted(dates, reverse=True)

def test_search_fresher_only_flag():
    assert len(search(JOBS, fresher_only=False)) > len(search(JOBS))

def test_dedupe_keeps_different_posts_with_same_title():
    a = {"company": "A", "title": "Intern", "city": "Pune", "url": "https://x/1", "experience": "5+ years"}
    b = {"company": "A", "title": "Intern", "city": "Pune", "url": "https://x/2", "experience": "Fresher"}
    assert len(dedupe([a, b])) == 2
    assert len(fresher_feed([a, b])) == 1  # senior post must not swallow the fresher one

def test_feed_drops_tracking_copies():
    assert len(dedupe(JOBS)) == 300
