# Working notes: what counts as a duplicate post?

Built with AI tools (Claude Code). The short summary is in [NOTES.md](NOTES.md).

## The problem
All the tests passed with a duplicate key of company + title + city, which is what the starter's docstring says.
But that key throws away real fresher openings. A real pair from `data/jobs.json`:

| id | Company | Title | City | Experience | Link |
|---|---|---|---|---|---|
| J058 | Lotus Health | Associate Product Manager | Pune | 2+ years | /58 |
| J125 | Lotus Health | Associate Product Manager | PUNE | Fresher | /125 |

J058 comes first, so J125 was dropped as a "duplicate", then J058 was filtered out as not fresher.
A fresher saw neither.

## What was compared (325 raw posts)

| Approach | Fresher posts shown |
|---|---|
| company + title + city, dedupe then filter | 164 |
| company + title + city, filter then dedupe | 176 |
| company + title + city + link (query string ignored) | **206** (kept) |

Filtering first only fixes the J058/J125 case. It still merges different fresher openings.
Adding the link keeps those apart, while `/6` and `/6?utm_source=feed` still count as one post.

## Trade-off and limits
- This goes against the starter's docstring. A test expecting the three-field rule would fail.
- The same job reposted under a new link now shows twice.
- The whole query string is ignored, which would be wrong if a job id ever lived there.
- To switch back: remove `url` from the key in `dedupe()` in `jobfeed/feed.py`.
- Not deployed.
