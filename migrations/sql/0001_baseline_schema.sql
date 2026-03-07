CREATE TABLE IF NOT EXISTS module_registry (
    module_name TEXT PRIMARY KEY,
    module_category TEXT NOT NULL,
    api_boundary TEXT NOT NULL,
    dto_prefix TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS service_healthcheck (
    service_name TEXT PRIMARY KEY,
    status TEXT NOT NULL,
    checked_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

INSERT OR IGNORE INTO service_healthcheck(service_name, status)
VALUES ('ibms', 'ok');
