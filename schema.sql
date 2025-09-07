-- GENSET Lightweight EA schema v0.1

CREATE TABLE IF NOT EXISTS business_capabilities (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT,
    owner TEXT,
    maturity TEXT
);

CREATE TABLE IF NOT EXISTS processes (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    level TEXT,
    capability_id TEXT,
    inputs TEXT,
    outputs TEXT,
    owner TEXT,
    FOREIGN KEY (capability_id) REFERENCES business_capabilities(id)
);

CREATE TABLE IF NOT EXISTS applications (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    purpose TEXT,
    capability_id TEXT,
    interfaces TEXT,
    status TEXT,
    FOREIGN KEY (capability_id) REFERENCES business_capabilities(id)
);

CREATE TABLE IF NOT EXISTS data_objects (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT,
    used_by_process_id TEXT,
    owner TEXT,
    sensitivity TEXT,
    FOREIGN KEY (used_by_process_id) REFERENCES processes(id)
);
