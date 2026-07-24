
.PHONY: static test evidence up down reset logs shell

static:
	python -m compileall -q src tests static_tests
	pytest -q static_tests

test:
	docker compose up --build --abort-on-container-exit --exit-code-from test test

evidence:
	mkdir -p evidence
	docker compose up -d --build db
	docker compose run --rm migrate
	docker compose run --rm test pytest -q tests | tee evidence/pytest.txt
	docker compose run --rm test python scripts/pooling_probe.py | tee evidence/pooling-a-b-a.txt
	docker compose exec -T db psql -U postgres -d phase0 -Atc "SELECT version();" > evidence/postgres-version.txt
	docker compose exec -T db psql -U postgres -d phase0 -P pager=off -c "SELECT rolname, rolsuper, rolcreaterole, rolcreatedb, rolbypassrls FROM pg_roles WHERE rolname IN ('phase0_owner','phase0_runtime') ORDER BY rolname;" > evidence/roles.txt
	docker compose exec -T db psql -U postgres -d phase0 -P pager=off -c "SELECT schemaname, tablename, policyname, roles, cmd, qual, with_check FROM pg_policies WHERE tablename IN ('catalog_application','runtime_record') ORDER BY tablename, policyname;" > evidence/policies.txt

up:
	docker compose --profile manual up --build web

down:
	docker compose down

reset:
	docker compose down -v --remove-orphans

logs:
	docker compose logs -f db migrate test web

shell:
	docker compose run --rm test python src/manage.py shell
