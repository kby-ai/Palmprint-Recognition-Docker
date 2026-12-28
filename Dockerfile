FROM ubuntu:24.04

# ca-certificates is needed for online license keys (HTTPS).
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        ca-certificates libcurl4t64 libgomp1 \
        python3 python3-flask python3-pil python3-waitress \
    && rm -rf /var/lib/apt/lists/*

ENV PYTHONUNBUFFERED=1

# Keep running as root. The SDK reads the hardware UUID, which only root can
# read. Without it the machine code can change with every new container.
WORKDIR /home/ubuntu/kby-ai-palmprint
COPY libpalmsdk.so libimutils.so libcrypto.so.1.1 ./
COPY models ./models
COPY palmsdk.py app.py ./

EXPOSE 8080
STOPSIGNAL SIGINT
CMD ["python3", "app.py"]
