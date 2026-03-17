# Используем официальный образ Python
FROM python:3.14-slim

# Устанавливаем переменные окружения, чтобы Python не создавал файлы .pyc и выдавал логи сразу
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Устанавливаем рабочую директорию внутри контейнера
WORKDIR /app

# Устанавливаем системные зависимости (нужны для некоторых библиотек Python)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libc-dev \
    && rm -rf /var/lib/apt/lists/*

# Копируем файл зависимостей и устанавливаем их
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь проект в контейнер
COPY . /app/

# Запускаем команду для старта сервера
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]