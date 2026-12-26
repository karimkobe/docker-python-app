# Docker Python App

I packaged a small Python web app with Docker. The app uses only the
Python standard library, so my image stays small and I have no
dependencies to patch.

## My security decisions

- I start from `python:3.13-slim`: same Python, smaller image and less
  attack surface than the full image.
- I run as a non-root user, so a compromised app does not get root
  inside the container.
- I add a health check on `/health`, so Docker can tell "running"
  apart from "actually answering requests".
- I keep secrets out of the image. Configuration comes from
  environment variables, for example `PORT`.

## Run it

    docker build -t docker-python-app .
    docker run -d -p 8080:8080 --name my-app docker-python-app

Then I open http://localhost:8080 and http://localhost:8080/health.

## What I learned

- A Dockerfile is the recipe, an image is the finished package, and a
  container is one running copy. Containers are disposable, images are
  not.
- Port mapping connects a port on my machine to a port inside the
  container. My app listens on 8080 inside, so I map 8080 to 8080.
- On Windows, Docker needs WSL 2 and virtualization enabled before
  the engine will start.
