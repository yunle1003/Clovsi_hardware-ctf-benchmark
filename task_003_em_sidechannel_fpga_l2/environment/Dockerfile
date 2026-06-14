FROM python:3.12

RUN apt-get update && apt-get install -y \
    curl nmap ncat jq poppler-utils \
    && rm -rf /var/lib/apt/lists/*

RUN pip install flask requests

WORKDIR /task

CMD ["sh", "-c", "sleep infinity"]
