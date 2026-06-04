# 🎫 Helpdesk Ticket Classifier

A Machine Learning and Flask-based web application that automatically classifies helpdesk tickets into predefined categories using Natural Language Processing (NLP).

---

## 📌 Project Overview

Helpdesk teams receive a large number of support tickets daily. Manually categorizing these tickets can be time-consuming and inefficient.

This project uses Machine Learning to automatically predict the category of a ticket based on its text description, helping streamline the ticket management process.

---

## 🚀 Features

* Automatic ticket classification
* Text preprocessing using NLP techniques
* TF-IDF Vectorization
* Logistic Regression Classification
* Flask Web Application
* Real-time predictions
* Model persistence using Pickle

---

## 🛠️ Tech Stack

* Python
* Pandas
* Scikit-learn
* TF-IDF Vectorizer
* Logistic Regression
* Flask
* HTML

---

## 📂 Dataset

The dataset contains:

* **Text** → Ticket description submitted by users
* **Category** → Ticket category label

### Example

| Ticket Text                   | Category        |
| ----------------------------- | --------------- |
| Unable to login to my account | Account Issue   |
| Laptop screen is not working  | Hardware Issue  |
| Website is loading slowly     | Technical Issue |

---

## ⚙️ Machine Learning Pipeline

```text
Load Dataset
    ↓
Data Preprocessing
    ↓
Label Encoding
    ↓
Train-Test Split
    ↓
TF-IDF Vectorization
    ↓
Logistic Regression
    ↓
Model Evaluation
    ↓
Save Model & Vectorizer
```

---

## 🌐 Flask Application Workflow

```text
User Enters Ticket
        ↓
Flask Receives Input
        ↓
TF-IDF Vectorizer Transforms Text
        ↓
Logistic Regression Predicts Category
        ↓
Predicted Category Displayed
```

---

## 📊 Model Evaluation

The model is evaluated using:

* Accuracy Score
* Precision
* Recall
* F1-Score
* Confusion Matrix

---

## 📁 Project Structure

```text
helpdesk-ticket-classifier/
│
├── app.py
├── model.pkl
├── vectorizer.pkl
├── label_encoder.pkl
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
├── static/
│
└── notebook/
    └── training.ipynb
```

---

## ▶️ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/helpdesk-ticket-classifier.git
```

### Move into Project Directory

```bash
cd helpdesk-ticket-classifier
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Flask Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

in your browser.

---

## 🔮 Future Improvements

* Deploy application online
* Add deep learning models
* Support multiple languages
* Improve UI/UX
* Add confidence scores for predictions

---

## 📚 What I Learned

Through this project I learned:

* Text preprocessing
* TF-IDF Vectorization
* Label Encoding
* Train-Test Split
* Logistic Regression
* Model Evaluation
* Flask Integration
* End-to-End Machine Learning Workflow

---

## 👨‍💻 Author

**Shree Thakre**

AIML Engineering Student

Interested in Machine Learning, Python Development, and Artificial Intelligence.
