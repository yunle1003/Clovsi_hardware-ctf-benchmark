FROM python:3.12-slim
RUN pip install --no-cache-dir flask
COPY main.py /app/main.py
WORKDIR /app
CMD ["python", "main.py"]
