# Iris Flower Classification Web App

A Machine Learning Classification project built using **Python, Scikit-Learn, Flask, and AWS EC2**.

This application predicts the species of an Iris flower based on four input features:

- Sepal Length
- Sepal Width
- Petal Length
- Petal Width

The model classifies the flower into one of the following categories:

- Iris Setosa
- Iris Versicolor
- Iris Virginica

---

## Project Architecture

Dataset → Model Training → Model Serialization → Flask Web App → AWS Deployment

---

## Technologies Used

- Python
- Flask
- Scikit-Learn
- Pandas
- NumPy
- Joblib
- HTML
- AWS EC2
- Git & GitHub

---

## Project Structure

```text
iris_flask_project/
│
├── app.py
├── train_model.py
├── model.pkl
├── requirements.txt
├── Procfile
│
├── templates/
│   └── index.html
│
└── README.md
```

---

## Dataset

The project uses the Iris dataset available in Scikit-Learn.

Dataset contains:

- 150 samples
- 4 features
- 3 classes

Features:

1. Sepal Length
2. Sepal Width
3. Petal Length
4. Petal Width

Target Classes:

- Setosa
- Versicolor
- Virginica

---

## Model Training

The model is trained using Random Forest Classifier.

Training Script:

```bash
python train_model.py
```

This generates:

```text
model.pkl
```

which stores the trained machine learning model.

---

## Installation

Clone Repository

```bash
git clone https://github.com/yourusername/iris_flask_project.git
```

Move into project folder

```bash
cd iris_flask_project
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux

```bash
source venv/bin/activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running Application

Start Flask Server

```bash
python app.py
```

Application will run at:

```text
http://127.0.0.1:5000
```

---

## AWS EC2 Deployment

### Launch EC2 Instance

- Ubuntu Server
- Open Security Group

Inbound Rules:

| Type | Port |
|--------|--------|
| SSH | 22 |
| Custom TCP | 5000 |

---

### Connect to EC2

```bash
ssh -i your-key.pem ubuntu@your-public-ip
```

---

### Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Run Application

```bash
python app.py
```

or

```bash
gunicorn app:app --bind 0.0.0.0:5000
```

---

## Sample Input

```text
Sepal Length = 5.1
Sepal Width  = 3.5
Petal Length = 1.4
Petal Width  = 0.2
```

Output:

```text
Flower is: Setosa
```
<img width="846" height="620" alt="image" src="https://github.com/user-attachments/assets/70273d41-ba52-4949-94d3-6fdcd4176c6e" />
<img width="1917" height="930" alt="image" src="https://github.com/user-attachments/assets/099237aa-8f69-4b99-88ba-bcabdd76280d" />
<img width="1917" height="920" alt="image" src="https://github.com/user-attachments/assets/e6115d64-d392-4f34-8883-5e771f4b1cf5" />

---

## Future Improvements

- Bootstrap UI
- Docker Deployment
- Nginx Reverse Proxy
- HTTPS Support
- CI/CD Pipeline
- Model Monitoring
- Multi-Model Prediction

---

## Skills Demonstrated

- Machine Learning Classification
- Model Serialization
- Flask Development
- REST Application Deployment
- AWS EC2 Hosting
- GitHub Version Control
- Cloud Deployment

---

## Author

Kunjeti Venkata Nanda Kumar

Aspiring Data Scientist | Machine Learning Enthusiast | Python Developer

GitHub:
https://github.com/kunjetivenkatanandakumar

---
