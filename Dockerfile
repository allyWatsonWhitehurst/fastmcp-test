# Use an official Python runtime as a parent image
FROM python:3.13-slim

WORKDIR /app

COPY server1.py /app

COPY ca-bundle3.pem .
COPY . /app
COPY server.py /app
RUN pip config set global.cert ca-bundle3.pem
RUN pip install --no-cache-dir mcp uvicorn fastapi Starlette fastmcp


EXPOSE 8000

CMD ["uvicorn", "fastapitest:app", "--host", "0.0.0.0", "--port", "8000"]

