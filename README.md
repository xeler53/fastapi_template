# FastAPI template with PostgreSQL
This small template allows to quickly start developing FastAPI application
## What's inside
* FastAPI
* PostgreSQL
* async SQLAlchemy
* Alembic migrations
## Requirements
* Docker
* Docker Compose
## Quick start
### Enviroment variables
Create `.env` file in the project root:
```env
postgres_user=postgres
postgres_password=postgres
postgres_db=postgres
postgres_host_port=5432
core_host_port=5432
```
### Running development build
Dev version has hot-reloading.

```sh
docker compose -f docker-compose.dev.yml up --build -d
```

### Running production build
```sh
docker compose up --build -d
```

### Stopping containers
```sh
docker compose -f docker-compose.dev.yml down
# or
docker compose down 
```

### Running migrations manually
```sh
docker compose -f docker-compose.dev.yml exec fastapi-dev alembic upgrade head
```