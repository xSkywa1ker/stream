# Предзапуск
```bash
touch .env
```
Перед тем как включать 

# Создание миграций вручную
```bash
python3 manage.py makemigrations
python3 manage.py migrate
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