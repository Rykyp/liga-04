FROM python:3.12-slim

LABEL version="1.0.0"
LABEL description="Gestor de temporada de la liga de videojuegos LIGA-04"
LABEL authors="Companero A, Ricardo Palomares"

WORKDIR /app
COPY . .

RUN pip install --no-cache-dir -r requirements.txt
RUN python -m pytest -q

CMD ["python", "main.py"]