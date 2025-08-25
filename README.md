# Предзапуск
```bash
touch .env
```
Перед тем как включать 

# Запуск проекта
```bash
docker compose -f docker_compose.yaml up --build
```

# Создание миграций вручную
```bash
python3 stream/manage.py makemigrations
python3 stream/manage.py migrate
```
# Вход в админ панель django
```request
http://127.0.0.1:5000/admin
```

## Запуск контейнера postgres отдельно
```bash
docker pull postgres
docker run --name potstgres-db-stream -e POSTGRES_PASSWORD=mypassword -e POSTGRES_USER=myuser -e POSTGRES_DB=stream_work -d -p 5433:5432 postgres
```
## Подключение к postgres
```bash
docker ps
docker exec -it id bash
psql -U mypassword -d stream_work
```