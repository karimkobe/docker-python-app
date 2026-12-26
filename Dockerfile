# I start from the slim Python image: same Python, much smaller download
# and less attack surface than the full image.
FROM python:3.13-slim

# I run as a non root user, so if my app is ever compromised the
# attacker does not get root inside the container.
RUN useradd --create-home appuser
WORKDIR /home/appuser/app

COPY app.py .
USER appuser

EXPOSE 8080

# I give Docker a health check so it can tell "running" apart from
# "actually answering requests".
HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8080/health')"

CMD ["python", "app.py"]