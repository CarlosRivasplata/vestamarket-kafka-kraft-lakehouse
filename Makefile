.PHONY: build up down ps logs producer consumer lag topics stress notebook test reset

build:
	docker compose build

up:
	docker compose up -d --build

ps:
	docker compose ps

logs:
	docker compose logs -f

producer:
	docker compose logs -f producer-ventas

consumer:
	docker compose logs -f consumer-inventario

lag:
	docker compose exec kafka-kraft kafka-consumer-groups.sh --bootstrap-server kafka-kraft:29092 --describe --group grupo-inventario-vestamarket

topics:
	docker compose exec kafka-kraft kafka-topics.sh --bootstrap-server kafka-kraft:29092 --list

stress:
	bash scripts/run_stress_test.sh

notebook:
	open http://localhost:8888 || true

test:
	docker compose run --rm producer-ventas pytest -q

down:
	docker compose down

reset:
	bash scripts/reset_project.sh
