-- init.sql

-- Exemple de table des utilisateurs
CREATE TABLE IF NOT EXISTS users (
    id          serial PRIMARY KEY,
    email       text NOT NULL UNIQUE,
    password    text NOT NULL,
    created_at  timestamptz NOT NULL DEFAULT now()
);