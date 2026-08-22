# use python 3.9 as base image
FROM python:3.9

#set working directory
WORKDIR /app

# copy requirements.txt to working directory
COPY requirements.txt .

# install dependencies
RUN pip install -r requirements.txt

# copy the rest of the application code to working directory
COPY . .

# expose port 5000 for the application
EXPOSE 5000

# set environment variable for FastAPI to run in production mode
ENV FASTAPI_ENV=production

# run the application using uvicorn
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "5000"]


