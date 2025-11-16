FROM python:3.11-alpine AS builder


WORKDIR /app


RUN apk add --no-cache \
    gcc \
    g++ \
    musl-dev \
    libffi-dev \
    make

COPY requirements.txt .

RUN pip install --upgrade pip && \
    pip wheel --wheel-dir=/wheels -r requirements.txt
    

# BUILDER PART

FROM python:3.11-alpine 

WORKDIR /app

ENV TZ=America/Sao_Paulo
ENV DISPLAY=:99

RUN apk add --no-cache \
    firefox \
    dbus \
    ttf-freefont \
    xorg-server \
    xf86-video-vesa \
    bash \
    curl \
    unzip \
    xvfb-run \
    su-exec \
    libjpeg \
    libpng \
    tzdata

COPY --from=builder /wheels /wheels
RUN pip install --no-cache-dir /wheels/*

COPY . .
    

RUN curl -sSL https://github.com/mozilla/geckodriver/releases/download/v0.35.0/geckodriver-v0.35.0-linux64.tar.gz \
    | tar xz -C /usr/local/bin

RUN chmod +x ./app/run.sh

ENTRYPOINT ["./app/run.sh"]


