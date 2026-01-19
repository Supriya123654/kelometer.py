FROM python:3.13-slim 
WORKDIR /kelometer.py
COPY . . 
CMD ["python", "kelometer.py"] 