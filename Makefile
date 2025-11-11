migrations:
	alembic revision --autogenerate

migrate:
	alembic upgrade head

downgrade:
	alembic downgrade -1