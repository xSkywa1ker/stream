# Запуск контейнера postgres отдельно
```bash
docker pull postgres
docker run --name potstgres-db-stream -e POSTGRES_PASSWORD=mypassword -e POSTGRES_USER=myuser -e POSTGRES_DB=stream_work -d postgres
```

# Предзапуск
```bash
touch .env
```

# Создание миграций вручную
```bash
python3 manage.py makemigration
python3 manage.py migrate
```