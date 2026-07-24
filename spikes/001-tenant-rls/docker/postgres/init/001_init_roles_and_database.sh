#!/bin/sh
set -eu

: "${PHASE0_OWNER_PASSWORD:?PHASE0_OWNER_PASSWORD is required}"
: "${PHASE0_RUNTIME_PASSWORD:?PHASE0_RUNTIME_PASSWORD is required}"

psql --set=ON_ERROR_STOP=1 \
  --set=owner_password="$PHASE0_OWNER_PASSWORD" \
  --set=runtime_password="$PHASE0_RUNTIME_PASSWORD" \
  --username "$POSTGRES_USER" \
  --dbname "$POSTGRES_DB" <<'SQL'
CREATE ROLE phase0_owner
  LOGIN
  PASSWORD :'owner_password'
  NOSUPERUSER
  NOCREATEDB
  NOCREATEROLE
  NOINHERIT
  NOBYPASSRLS;

CREATE ROLE phase0_runtime
  LOGIN
  PASSWORD :'runtime_password'
  NOSUPERUSER
  NOCREATEDB
  NOCREATEROLE
  NOINHERIT
  NOBYPASSRLS;

CREATE DATABASE phase0 OWNER phase0_owner;
SQL

psql --set=ON_ERROR_STOP=1 \
  --username "$POSTGRES_USER" \
  --dbname phase0 <<'SQL'
REVOKE CREATE ON SCHEMA public FROM PUBLIC;
GRANT USAGE, CREATE ON SCHEMA public TO phase0_owner;
GRANT USAGE ON SCHEMA public TO phase0_runtime;
ALTER DATABASE phase0 SET timezone TO 'UTC';
SQL
