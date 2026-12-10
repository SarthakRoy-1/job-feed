# NOTES
- Broke 1: `normalize_city` looked up aliases case-sensitively ("Bangalore" fell through to `.title()`, never "Bengaluru"). Now lowercases the key.
- Broke 2: `min_years` took the LAST number, so "0-2 yrs" -> 2 and "1-3 years" -> 3. Now takes the smallest.
- Broke 3: `dedupe` key was case-sensitive and used the raw city. Now lowercases company/title and uses `normalize_city`.
- Added `search()` in `jobfeed/feed.py` reusing dedupe/normalize_city/is_fresher; filters are ANDed, None = skip; results newest first (per ISSUE.md).
- Added `api/jobs.py` (stdlib, Vercel `handler` shape) + `vercel.json` rewrite; `GET /jobs?city=&q=&fresher_only=false` -> `{"count","jobs"}`, 404 elsewhere. Empty `conftest.py` so plain `pytest -q` can import the package.
- Judgement call: the starter says duplicate = company+title+city, but 56 such groups hold different posts, so the link (minus query string) is in the key: 325 -> 300 unique -> 206 fresher.
- Threw away: no framework, no pagination, no frontend track.
- Limits: not deployed. Spaces inside city/q are not collapsed; a blank city=" " returns nothing. "Senior" titles that accept 0-1 years in the data stay in the feed.

