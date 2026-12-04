# 3. Build your own Docker image: a Python web app

## What we are building
A tiny Flask website. Docker will package the Python app and its dependencies.

## Files
- `app.py`: application code.
- `requirements.txt`: libraries to install.
- `Dockerfile`: instructions for building the image.

## Build and run
From this folder:
```bash
docker build -t hello-flask .
docker run -d --name hello-flask-app -p 5000:5000 hello-flask
```
Open `http://localhost:5000`. Expected page: `Hello from my Docker container!`

## Understand the Dockerfile
- `FROM`: chooses a starting image with Python.
- `WORKDIR`: sets the working folder inside the image.
- `COPY`: copies project files into the image.
- `RUN`: runs a command while building the image.
- `EXPOSE`: documents the port the app listens on.
- `CMD`: command used when the container starts.

## Useful checks and cleanup
```bash
docker ps
docker logs hello-flask-app
docker stop hello-flask-app
docker rm hello-flask-app
```
