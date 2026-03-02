FROM python:3.9-slim

WORKDIR /app

RUN mkdir -p /home/data/output

COPY scripts.py /app/scripts.py
COPY IF.txt /home/data/IF.txt
COPY AlwaysRememberUsThisWay.txt /home/data/AlwaysRememberUsThisWay.txt

ENTRYPOINT ["python", "/app/scripts.py"]