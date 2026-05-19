# 🧠 Fahmak — AI Mental Health Chatbot

<div align="center">

![Fahmak Logo](public/logo.jpeg)

**An AI-powered mental health support chatbot that analyzes your text and classifies your emotional state.**

[![Python](https://img.shields.io/badge/Python-3.10-blue?style=flat-square&logo=python)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.x-black?style=flat-square&logo=flask)](https://flask.palletsprojects.com)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange?style=flat-square&logo=scikit-learn)](https://scikit-learn.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

</div>

---

## 📌 About

**Fahmak** (فاهمك — meaning *"Understanding You"* in Arabic) is an AI mental health chatbot designed for students and young adults. It analyzes the user's text input and classifies their emotional/mental health state using a machine learning model trained on 27,000+ real statements.

The chatbot then provides empathetic responses, personalized tips, and a confidence breakdown — all in a clean, privacy-focused interface.

---

## ✨ Features

- 🤖 **AI Mental Health Classification** — Detects Depression, Anxiety, Stress, Suicidal ideation, or Normal state
- 💬 **Conversational AI** — Empathetic responses powered by Google Gemini
- 📊 **Confidence Visualization** — Shows probability distribution across all classes
- 💡 **Actionable Tips** — Personalized suggestions based on detected state
- 🔐 **Privacy First** — All conversations are private; data stored only with user consent
- 📱 **Responsive Design** — Works on desktop and mobile
- 🌙 **Smooth Animations** — Polished UI with micro-interactions
- 💾 **Chat History** — Save and revisit past conversations

---

## 🧪 ML Model

| Property | Detail |
|----------|--------|
| **Dataset** | 27,640 labeled mental health statements |
| **Classes** | Depression, Suicidal, Normal, Anxiety, Stress |
| **Vectorization** | TF-IDF (unigrams + bigrams, 50k features) |
| **Feature Scaling** | MaxAbsScaler (preserves sparsity) |
| **Imbalance Handling** | SMOTE + `class_weight='balanced'` |
| **Models Trained** | Logistic Regression, LinearSVC, MLP Neural Network |
| **Best Accuracy** | ~89%+ |

---

## 🗂️ Project Structure

```
fahmak/
├── public/                  # Frontend (HTML, CSS, JS)
│   ├── index.html
│   ├── style.css
│   ├── animations.css
│   ├── script.js
│   └── logo.jpeg
├── src/
│   └── backend/
│       ├── app.py           # Flask backend
│       ├── predict.py       # ML inference
│       ├── best_model.pkl   # Trained model
│       ├── tfidf_vectorizer.pkl
│       ├── feature_scaler.pkl
│       └── label_encoder.pkl
├── data/                    # Dataset
├── Procfile                 # For deployment
├── runtime.txt              # Python version
└── requirements.txt
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- pip

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/adel-noufal/fahmak.git
cd fahmak

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python src/backend/app.py
```

Open your browser at **http://localhost:5000**

---

## ⚙️ Configuration

Create a `.env` file in the root (optional):

```env
GEMINI_API_KEY=your_google_gemini_api_key_here
JWT_SECRET_KEY=your_secret_key_here
```

> Without a Gemini API key, the chatbot uses a built-in rule-based fallback.

---

## 🌐 Deployment

This project is configured for deployment on **Render** or **PythonAnywhere**.

**Procfile:**
```
web: python src/backend/app.py
```

**runtime.txt:**
```
python-3.10.13
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| **Frontend** | HTML5, CSS3, Vanilla JS |
| **Backend** | Python, Flask |
| **ML** | scikit-learn, NLTK, imbalanced-learn |
| **AI Chat** | Google Gemini API |
| **Database** | SQLite (via SQLAlchemy) |
| **Auth** | JWT |

---

## 👤 Author

**Adel Mohamed Noufal**
- GitHub: [@adel-noufal](https://github.com/adel-noufal)
- linkedin: (https://www.linkedin.com/in/adel-noufal-3a9440348/)
- School: Mobica International Applied Technology School

---

## ⚠️ Disclaimer

Fahmak is **not a substitute for professional mental health care**. If you or someone you know is in crisis, please contact a licensed mental health professional or a crisis helpline immediately.
