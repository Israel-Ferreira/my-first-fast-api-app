FROM python:3.12-alpine

WORKDIR /usr/app

COPY requirements.txt /usr/app/

RUN pip install --no-cache-dir -r /usr/app/requirements.txt

COPY . /usr/app/

EXPOSE 8000

CMD [ "uvicorn", "main:app", "--host","0.0.0.0", "--port","8000", "--reload" ]
