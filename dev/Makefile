# Commands inside the container
paths = scripts/ src/ tests/

lint: pyupgrade black autoflake isort flake8 mypy sqlfluff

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
	mypy $(paths)

sqlfluff:
	sqlfluff fix --dialect postgres --verbose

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

test-file:
# f= to pass the file name
# k= to pass a test name
# v=1 to run verbose test output
# da=1 debug anything without using pytest.
# now=1 no wait for execution for attach. In other words: execute now.
# cap=1 to capture print to system out
# cov=1 to run coverage report
# ARGS Any other arguments to pass to a script.
	python -m debugpy --listen 0.0.0.0:5678 $(if $(now),,--wait-for-client) $(if $(da),,/usr/local/bin/pytest) $f $(if $(k),-k $k) $(if $(v),-vv) $(if $(cap),--capture=no) $(if $(cov),--cov --cov-report term-missing:skip-covered) $(ARGS)

# Docker manage commands

run-dev:
	USER_ID=$$(id -u $${USER}) GROUP_ID=$$(id -g $${USER}) docker compose up -d --build
	docker compose exec models bash --rcfile /etc/bash_completion

stop-dev:
	docker compose down
