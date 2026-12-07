from jobfeed.feed import normalize_city, min_years, is_fresher, dedupe, search

def test_city_aliases_ignore_case():
    assert normalize_city("bangalore") == "Bengaluru"
    assert normalize_city("Bangalore") == "Bengaluru"
    assert normalize_city("PUNE") == "Pune"

def test_min_years_takes_the_lowest_number():
    assert min_years("0-2 yrs") == 0
    assert min_years("1-3 years") == 1
    assert min_years("5+ years") == 5

def test_dedupe_ignores_case_and_tracking_params():
    a = {"company": "Acme Labs", "title": "Data Analyst", "city": "Pune", "url": "https://x/1"}
    b = {"company": "Acme Labs", "title": "DATA ANALYST", "city": "pune", "url": "https://x/1?utm_source=feed"}
    assert len(dedupe([a, b])) == 1

def test_search_filters_city_and_role_case_insensitively_and_sorts_newest_first():
    jobs = [
        {"id": "older", "company": "A", "title": "Data Analyst", "city": "Pune", "experience": "Fresher", "posted_on": "2026-01-01"},
        {"id": "newer", "company": "B", "title": "Business Analyst", "city": "PUNE", "experience": "0-2 years", "posted_on": "2026-02-01"},
        {"id": "other", "company": "C", "title": "Data Analyst", "city": "Mumbai", "experience": "Fresher", "posted_on": "2026-03-01"},
    ]

    results = search(jobs, city="pune", role_contains="ANALYST")

    assert [job["id"] for job in results] == ["newer", "older"]
    assert all(job["city"] == "Pune" for job in results)

def test_search_can_include_non_fresher_jobs():
    jobs = [
        {"id": "senior", "company": "A", "title": "Analyst", "city": "Pune", "experience": "5+ years", "posted_on": "2026-02-01"},
        {"id": "fresher", "company": "B", "title": "Analyst", "city": "Pune", "experience": "Fresher", "posted_on": "2026-01-01"},
    ]

    assert [job["id"] for job in search(jobs, fresher_only=False)] == ["senior", "fresher"]
