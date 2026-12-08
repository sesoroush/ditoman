FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends git chromium fonts-noto-cjk fonts-liberation \
    && rm -rf /var/lib/apt/lists/* \
    && pip install --no-cache-dir playwright==1.58.0 Pillow==12.1.1 lxml==6.0.2 protego==0.5.0
ENV QA_CHROMIUM=/usr/bin/chromium PYTHONDONTWRITEBYTECODE=1 TZ=UTC HOME=/tmp
