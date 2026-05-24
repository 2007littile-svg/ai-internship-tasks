# ML API Deployment Project

## Technologies Used

- Python
- Flask
- Scikit-learn
- Docker

## Project Description

This project deploys a machine learning classification model using Flask API and Docker.

## Install Requirements

```bash
pip install -r requirements.txt
```

## Run Application

```bash
python app.py
```

## Docker Build Command

```bash
docker build -t ml-api .
```

## Docker Run Command

```bash
docker run -p 5000:5000 ml-api
```

## API Endpoint

POST:

```text
/predict
```

## Example Request

```json
{
  "features": [5.1, 3.5, 1.4, 0.2]
}
```

## Example Response

```json
{
  "prediction": 0
}
```
