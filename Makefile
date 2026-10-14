poetry-export:
	poetry export -f requirements.txt --output requirements.txt --without-hashes
test-api:
	docker compose -f docker-compose.test.yml down --remove-orphans
	docker compose -f docker-compose.test.yml build
	docker compose -f docker-compose.test.yml up --abort-on-container-exit --remove-orphans
build-docker:
	docker compose build

start-docker:
	docker compose up -d

stop-docker:
	docker compose down

restart-docker:
	docker compose down
	docker compose up -d --build

test-docker:
	docker compose -p mc101-test -f docker-compose.test.yml down -v --remove-orphans
	docker compose -p mc101-test -f docker-compose.test.yml up --build --abort-on-container-exit --exit-code-from pytest

stop-test-docker:
	docker compose -p mc101-test -f docker-compose.test.yml down

#curl endpoint ofr health
test-app-running:
	curl -fsSL -k "https://$(PRODUCTION_SERVER_IP)/health"