# Contributing
1. Create a branch: `feature/<role>-<topic>` or `fix/<topic>`. Never push to `main`.
2. Write or update tests. Run `pytest -q` locally.
3. Commit with a prefix: `feat:`, `fix:`, `docs:`, `test:`, `refactor:`.
4. Open a pull request. Checklist:
   - [ ] No real data or patient-level output committed
   - [ ] Tests pass (including leakage and split tests)
   - [ ] Docs updated (feature dictionary, label definition, experiment log)
   - [ ] Figures say "synthetic" or "real"
5. A reviewer from another role approves; then merge.

Log every experiment in `docs/experiment_log.md` (date, commit, data source, metrics, conclusion).
Keep notebooks for exploration; move reusable code into `scripts/aki/`.
