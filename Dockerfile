FROM python:3.11-slim

WORKDIR /app
RUN useradd -m -u 1000 appuser

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY marketing_intel.py ./
USER appuser

EXPOSE 8001
CMD ["uvicorn", "marketing_intel:app", "--host", "0.0.0.0", "--port", "8001"]
