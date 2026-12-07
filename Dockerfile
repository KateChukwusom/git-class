<<<<<<< HEAD
FROM python:3.12.16-slim

WORKDIR /quote-app

COPY . .

RUN pip install -r requirements.txt

CMD ["python", "quote.py"]
=======
# FROM python:3.12.16-slim

# WORKDIR /quote-app

# COPY . .

# RUN pip install -r requirements.txt

# CMD ["python", "quote.py"]
>>>>>>> main
