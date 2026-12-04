# 5. Docker Compose: start multiple services together

## The simple idea
A real application may need a website and a database. Compose describes the services in one YAML file and starts them together.

This example uses a small Flask website and Redis counter so it runs without database setup.

## Run it
```bash
docker compose up --build
```
Open `http://localhost:5000`. Refresh the page; the visit counter should increase.

Stop:
```bash
docker compose down
```
The named Redis volume remains unless you add `-v`.

## Main ideas in compose.yaml
- `services`: the containers that make up the application.
- `build`: build an image from the current folder.
- `ports`: map computer port to container port.
- `depends_on`: sets startup ordering (not necessarily readiness).
- `volumes`: saves Redis data outside the container.
