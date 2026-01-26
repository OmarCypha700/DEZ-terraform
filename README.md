# DEZ-Homework
Data Engineering Zoom camp homework 1

#### Create postgres db and pgadmin
``` bash
docker-compose up
```

#### Ingest data into postgres db

``` bash
docker build --no-cache -t ny_ingest:v001 .
```

``` bash
docker run -it --rm \
  --network=dez-terraform_default \
  -e PG_USER=root \
  -e PG_PASSWORD=root \
  -e PG_HOST=pgdatabase \
  -e PG_PORT=5432 \
  -e PG_DB=ny_db \
  ny_ingest:v001
```
