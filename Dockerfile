FROM python:3.13

WORKDIR /build

COPY build/ .

CMD ["python", "Client.py"]
