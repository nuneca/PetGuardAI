FROM python:3.11-slim

# Dependências de sistema necessárias para OpenCV / YOLOv8
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copia e instala as dependências do seu requirements.txt
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o código da API e o modelo yolov8n.pt
COPY . .

EXPOSE 8000

# Inicia a aplicação (ajuste 'main:app' se o seu arquivo ou porta forem diferentes)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]