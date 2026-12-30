FROM python:3.12-alpine
WORKDIR /app
COPY agentmem.py ./
ENTRYPOINT ["python3", "agentmem.py"]
