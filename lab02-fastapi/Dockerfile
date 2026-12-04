FROM python:3.12-slim

ARG APP_UID=1001
ARG APP_GID=1001

RUN groupadd -g $APP_GID appgroup \
    && useradd \
    --uid $APP_UID \
    --gid $APP_GID \
    --no-create-home \
    --shell /usr/sbin/nologin \
    appuser

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

COPY requirements.txt . 

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py . 

RUN mkdir -p /app/data /app/config \
    && chown appuser:appgroup /app/data \
    && chmod 750 /app/data \
    && chmod 644 /app/app.py

USER appuser

EXPOSE 8000

CMD ["python" , "-m" , "uvicorn" , "app:app" , "--host" , "0.0.0.0" , "--port" , "8000"]