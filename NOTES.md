# NOTES

## What broke
1. `normalize_city` did alias lookup with original case → `"Bangalore"` missed the alias; fixed by calling `.lower()` before dict lookup.
2. `min_years` returned `nums[-1]` (the max) instead of `nums[0]` (the min), so `"0-2 yrs"` returned 2 and was excluded as a fresher post.
3. `dedupe` built its dedup key from raw strings, so `"Pune"` vs `"pune"` or `"DATA ANALYST"` vs `"Data Analyst"` were treated as different posts.

## What was changed
- `jobfeed/feed.py`: three one-line fixes for the bugs above; added `search()` function.
- `app.py`: new Flask app exposing `GET /jobs?city=&q=&fresher_only=`.
- `index.html`: mobile-first single-page UI with city filter + search box (mirrors Python logic in JS).
- `conftest.py`: adds project root to `sys.path` so pytest can import `jobfeed`.

## What was thrown away
- Nothing removed; all original function names kept intact for hidden tests.

## Live URLs
- Frontend: https://chaitanyakumarkgp.github.io/job-feed-starter/
- Backend API: https://job-feed-starter-3m0n.onrender.com/jobs
