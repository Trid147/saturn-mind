FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .
COPY bot/ ./bot/

RUN useradd -u 1001 saturn_mind_user

RUN mkdir -p /app/data && chown -R saturn_mind_user:saturn_mind_user /app

USER saturn_mind_user

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1

CMD ["python", "main.py"]