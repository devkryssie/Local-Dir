FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install "fastapi[standard]" 
CMD ["uvicorn", "jos_market:app", "--host", "0.0.0.0", "--port", "8000"]

