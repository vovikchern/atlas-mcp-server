FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ app/
COPY server/ server/
COPY tools/ tools/
COPY database/ database/
COPY data/ data/

RUN python -m database.seed

EXPOSE 8000

CMD ["python", "-m", "app.main", "--transport", "streamable-http", "--host", "0.0.0.0", "--port", "8000"]
