Need: a small Python CLI framework for a future dojo project.

Candidates (found by searching framework names, not keywords):

1. pallets/click — 17860 stars, pushed 2026-11-16, license BSD-3-Clause, not archived. Mature, well-documented, the established standard. Slower-moving: last push mid-November 2026.

2. fastapi/typer — 20537 stars, pushed 2026-12-02, license MIT, not archived. Most active of the three (pushed 2026-12-02, commits today). Type-hint approach matches modern Python. MIT license is permissive and reusable.

3. google/python-fire — 28234 stars, pushed 2026-07-01, license NOASSERTION, not archived. Most stars but no license signal (NOASSERTION means no OSI license in the repo metadata — cannot assume reuse). Last pushed July 2026, the least active.

Winner: fastapi/typer. Most active (pushed 2026-12-02), MIT license (reusable), 20537 stars, and the type-hint approach matches modern Python. Click is mature but slower-moving; python-fire has the most stars but no license signal and last pushed July 2026.

Signals that decided it: pushed date (activity), license (reuse gate), stars (community), then README quality.
