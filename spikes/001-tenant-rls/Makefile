.PHONY: static up down reset logs shell

static:
	python -m compileall -q src

up:
	docker compose --profile manual up --build web

down:
	docker compose down

reset:
	docker compose down -v --remove-orphans

logs:
	docker compose logs -f db migrate web

shell:
	docker compose run --rm web python src/manage.py shell
