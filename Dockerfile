FROM python:3.12-slim
WORKDIR /app
COPY delivery/ delivery/
COPY main.py .
CMD ["python", "main.py"]