FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY clinical_pipeline.py demo.py test_pipeline.py ./
RUN useradd --create-home --uid 10001 runner && mkdir -p /app/evidence /app/data && chown -R runner:runner /app
USER runner
CMD ["python", "demo.py", "--output", "/app/evidence/demo.json"]
