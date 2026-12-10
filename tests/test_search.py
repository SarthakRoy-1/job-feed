import json
from jobfeed.feed import load, search

J = [
    {"id": 1, "title": "Data Analyst", "company": "A", "city": "bangalore", "experience": "0-1 years", "posted_on": "2026-11-01"},
    {"id": 2, "title": "Senior Analyst", "company": "B", "city": "Pune", "experience": "5+ years", "posted_on": "2026-11-05"},
    {"id": 3, "title": "Frontend Developer", "company": "C", "city": "PUNE", "experience": "Fresher", "posted_on": "2026-11-09"},
    {"id": 4, "title": "Data Analyst", "company": "a", "city": "Bengaluru", "experience": "0-1 years", "posted_on": "2026-11-02"},
]

def ids(r): return [j["id"] for j in r]

def test_city_filter_is_case_and_space_tolerant():
    assert ids(search(J, city=" pune ")) == [3]
    assert ids(search(J, city="Bangalore")) == [1]  # alias + dup (id 4) collapsed

def test_q_filter_is_case_insensitive_substring():
    assert ids(search(J, role_contains="ANALYST")) == [1]

def test_fresher_only_default_and_override():
    assert 2 not in ids(search(J))
    assert 2 in ids(search(J, fresher_only=False))

def test_no_filters_returns_all_freshers_newest_first():
    assert ids(search(J)) == [3, 1]

def test_real_data_loads():
    assert len(search(load("data/jobs.json"))) > 0

def test_dedupe_uses_link_but_ignores_tracking():
    a = dict(J[0], url="https://x/1")
    assert len(search([a, dict(a, url="https://x/1?utm_source=feed"), dict(a, url="https://x/2")])) == 2
