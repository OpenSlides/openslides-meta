# Commands inside the container
paths = src/ tests/ sql/

lint: pyupgrade black autoflake isort flake8 mypy sqruff

pyupgrade:
	pyupgrade --py310-plus --exit-zero-even-if-changed $$(find . -name '*.py')

check-pyupgrade:
	pyupgrade --py310-plus $$(find . -name '*.py')

cleanup-yaml:
	find ../collections ../*.yml -type f -name "*.yml" | while read f ; do yq -i '.' $$f ; done

black:
	black $(paths)

check-black:
	black --check --diff $(paths)

autoflake:
	autoflake $(paths)

isort:
	isort $(paths)

check-isort:
	isort --check-only --diff $(paths)

flake8:
	flake8 $(paths)

mypy:
	mypy src/

sqruff:
	sqruff fix sql/ --config setup.cfg

check-sqruff:
	@tmp=$$(mktemp -d); \
	trap 'rm -rf "$$tmp"' EXIT; \
	cp -a sql/ setup.cfg "$$tmp"/; \
	echo "copied sql/ to $$tmp/"
	(cd "$$tmp" && sqruff fix sql/ --config setup.cfg --format none || true); \
	status=0; \
	for p in sql/; do \
		diff -ruN "$$p" "$$tmp/$$p" || status=1; \
	done; \
	if [ $$status -ne 0 ]; then \
		echo "SQL doesn't fit sqruff format – please 'make sqruff' again and commit."; \
		exit 1; \
	fi

sqruff-relational:
	@tmp=$$(mktemp); \
	trap 'mv $$tmp .sqruffignore' EXIT; \
	mv .sqruffignore $$tmp; \
	sqruff fix sql/schema_relational.sql --config setup.cfg


pg_format-relational:
	pg_format -o sql/schema_relational.sql sql/schema_relational.sql

validate-models:
	python -m src.validate

join-models-yml:
	python -m src.join_models_yml

generate-relational-schema:
	python -m src.generate_sql_schema

drop-database:
	dropdb -f -e --if-exists -h ${DATABASE_HOST} -p ${DATABASE_PORT} -U ${DATABASE_USER} ${DATABASE_NAME}

create-database:
	createdb -e -h ${DATABASE_HOST} -p ${DATABASE_PORT} -U ${DATABASE_USER} ${DATABASE_NAME}

apply-db-schema:
	scripts/apply_db_schema.sh

apply-test-data:
	scripts/apply_data.sh base_data.sql
	scripts/apply_data.sh test_data.sql

create-database-with-schema: drop-database create-database apply-db-schema

create-test-data: create-database-with-schema apply-test-data

run-psql:
	psql -h ${DATABASE_HOST} -p ${DATABASE_PORT} -U ${DATABASE_USER} -d ${DATABASE_NAME}

# Docker manage commands

run-dev:
	USER_ID=$$(id -u $${USER}) GROUP_ID=$$(id -g $${USER}) docker compose up -d --build
	docker compose exec models bash --rcfile /etc/bash_completion

stop-dev:
	docker compose down
