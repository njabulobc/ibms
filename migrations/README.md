# Migration Scaffolding

- SQL migrations live in `migrations/sql` and must be version-prefixed.
- `migrations/framework.py` applies migrations idempotently and tracks applied versions in `schema_migrations`.
- Baseline initialization is in `0001_baseline_schema.sql`.

Run with:

```bash
python migrations/framework.py
```
