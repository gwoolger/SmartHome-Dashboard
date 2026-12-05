FROM debian:bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 \
    python3-pil \
    python3-requests \
    python3-numpy \
    python3-spidev \
    python3-gpiozero \
    python3-libgpiod \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /share/epaper_dashboard
COPY run.sh /run.sh
RUN chmod a+x /run.sh

CMD [ "/run.sh" ]
