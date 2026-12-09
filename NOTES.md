# NOTES
- Broke 1: `normalize_city` looked up aliases case-sensitively ("Bangalore" fell through to `.title()`, never "Bengaluru"). Now lowercases the key.
- Broke 2: `min_years` took the LAST number, so "0-2 yrs" -> 2 and "1-3 years" -> 3. Now takes the first (lowest).
- Broke 3: `dedupe` key was case-sensitive and used the raw city. Now lowercases company/title and uses `normalize_city`.
- Added `search()` in `jobfeed/feed.py` reusing dedupe/normalize_city/is_fresher; filters are ANDed, None = skip; results newest first (per ISSUE.md).
- Added `api/jobs.py` (stdlib, Vercel `handler` shape) + `vercel.json` rewrite; `GET /jobs?city=&q=&fresher_only=false` -> `{"count","jobs"}`, 404 elsewhere.
- Messy data: city aliases (Bangalore, Gurgaon...) are normalized so "bangalore" finds Bengaluru; duplicates collapse (first kept). All 325 rows had every field, so no missing-field handling.
- Threw away: no framework, no pagination, no URL tracking-param stripping (not needed; dedupe key excludes URL), no frontend track.
- Limits: NOT deployed, not pushed. Internal whitespace in city/q ("navi  mumbai") is not collapsed. "0-2 yrs" now counts as fresher, a judgement call from ISSUE.md.

