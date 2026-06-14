FROM python:3.12

RUN pip install flask

WORKDIR /app

COPY main.py /app/

EXPOSE 5000

CMD ["python", "/app/main.py"]
