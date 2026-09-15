FROM python:3.12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends nodejs \
    && rm -rf /var/lib/apt/lists/* \
    && pip install --no-cache-dir openpyxl

WORKDIR /app
COPY phi-worker/daily_qa_runner.py /app/daily_qa_runner.py

ENTRYPOINT ["python", "/app/daily_qa_runner.py"]
