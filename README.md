# Employee Attrition Prediction API

A Machine Learning REST API built with **FastAPI** that predicts whether an employee is likely to leave the organization based on employee information.

## Project Overview

Employee attrition prediction helps organizations identify employees who are at risk of leaving. This API uses a trained Machine Learning model to make predictions based on employee-related features.

## Features

- Employee attrition prediction
- REST API using FastAPI
- Machine Learning model integration
- JSON request and response
- Interactive API documentation
- Easy deployment

## Technologies Used

- Python
- FastAPI
- Scikit-learn
- Pandas
- NumPy
- Joblib
- Uvicorn

## Project Structure

```
employee-attrition-api/
│
├── app.py                 # FastAPI application
├── model.pkl              # Trained machine learning model
├── requirements.txt       # Required Python packages
├── README.md
└── dataset.csv            # Dataset (optional)
```

## Installation

### Clone the repository

```bash
git clone https://github.com/husnamea-it/employee-attrition-api.git
```

### Go to project folder

```bash
cd employee-attrition-api
```

### Install dependencies

```bash
pip install -r requirements.txt
```

## Run the API

```bash
uvicorn app:app --reload
```

The API will run at:

```
http://127.0.0.1:8000
```

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

## Example Request

```json
{
  "Age": 35,
  "MonthlyIncome": 6500,
  "YearsAtCompany": 5,
  "JobLevel": 2,
  "OverTime": "Yes"
}
```

## Example Response

```json
{
  "prediction": "Employee is likely to leave"
}
```

## Machine Learning Workflow

- Data Collection
- Data Preprocessing
- Feature Engineering
- Model Training
- Model Evaluation
- Model Serialization
- API Development using FastAPI
- Prediction through REST API

## Requirements

- Python 3.10+
- FastAPI
- Uvicorn
- Scikit-learn
- Pandas
- NumPy
- Joblib

Install all packages using:

```bash
pip install -r requirements.txt
```

## Future Improvements

- Docker support
- Cloud deployment
- Authentication
- Batch predictions
- Model monitoring

## Author

**Husna**

GitHub:
https://github.com/husnamea-it

## License

This project is developed for educational and portfolio purposes.
