# 🏏 CricketIQ — PSL Cricket Performance & Match Intelligence

CricketIQ is a data-driven web application designed to explore Pakistan Super League (PSL) cricket statistics, analyze team and player performances, predict match outcomes using Machine Learning, and answer cricket-related questions through an AI-powered RAG assistant.

## 📌 Project Overview

CricketIQ transforms historical PSL cricket data into meaningful insights through an interactive dashboard, predictive analytics, and an AI knowledge assistant.

The platform helps users explore team statistics, compare player performances, understand historical trends, and estimate potential match winners.

## 🎯 Project Objectives

- Analyze historical PSL match data.
- Explore team and player performances.
- Visualize important cricket statistics.
- Build an interactive cricket dashboard.
- Predict match outcomes using Random Forest.
- Develop a RAG-based cricket knowledge assistant.
- Provide a user-friendly web application.

## ✨ Key Features

### 1. Interactive Dashboard
- PSL tournament overview.
- Team performance statistics.
- Player performance analysis.
- Interactive charts and visualizations.
- Statistical comparisons.

### 2. Exploratory Data Analysis (EDA)
- Historical match analysis.
- Team performance trends.
- Batting and bowling statistics.
- Data visualizations.
- Statistical findings and insights.

### 3. Machine Learning Predictions
- Random Forest Classifier.
- Historical pre-match features.
- Match winner prediction.
- Prediction results and probabilities.
- Model evaluation and limitations.

### 4. AI Knowledge Assistant
- PSL-related question answering.
- TF-IDF-based document retrieval.
- Cosine similarity for relevant document retrieval.
- Groq API integration.
- Context-grounded responses.

### 5. Backend API
- FastAPI REST endpoints.
- Data and statistics integration.
- Machine Learning predictions.
- AI assistant functionality.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and backend |
| Pandas | Data cleaning and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Exploratory analysis |
| Scikit-learn | Machine Learning and retrieval |
| FastAPI | Backend API |
| React | Frontend application |
| Recharts | Interactive charts |
| Groq API | AI-powered responses |
| Docker | Application containerization |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
CricketIQ/
├── backend/
│   ├── main.py            App setup, CORS and router registration
│   ├── config.py          Paths and environment settings
│   ├── schemas.py         Request models
│   ├── routers/           HTTP endpoints
│   ├── services/          Data, statistics, prediction and chat logic
│   └── requirements.txt
├── frontend/src/
│   ├── api/               Backend calls
│   ├── hooks/             Dashboard data loading
│   ├── components/        Reusable UI parts
│   ├── sections/          Dashboard sections
│   └── App.jsx
├── rag/                   Retrieval logic, documents and vector store
├── tests/                 API tests
├── dataset/
├── models/
├── notebooks/             Analysis, cleaning and training scripts
├── docs/
├── Dockerfile
└── docker-compose.yml
```

## 🤖 Machine Learning

CricketIQ uses a Random Forest Classifier to estimate match winners based on historical pre-match information.

The model is trained using Scikit-learn.

Model evaluation includes:
- Accuracy
- Precision
- Recall
- F1-score
- Confusion matrix

**Model limitation:** Predictions are estimates based on historical information and should not be treated as guaranteed match outcomes.

## 🧠 RAG-Based AI Assistant

The CricketIQ AI assistant uses Retrieval-Augmented Generation (RAG) to answer cricket-related questions.

Workflow:

1. User submits a question.
2. Relevant documents are retrieved.
3. TF-IDF and cosine similarity identify relevant content.
4. Retrieved context is provided to the language model.
5. Groq generates a context-based response.

The assistant is designed to avoid unsupported answers when relevant information is unavailable.

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.12
- Node.js and npm
- Docker Desktop
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/muneebjaved192/CricketIQ.git
cd CricketIQ
```

### 2. Configure Environment Variables

Copy `.env.example` to `.env` in the project root and set your key:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own Groq API key. The dashboard and predictions work without it; only the AI assistant needs it.

Never upload your `.env` file or API key to GitHub.

### 3. Run Backend Locally

Install backend dependencies:

```bash
pip install -r backend/requirements.txt
```

Start the backend using:

```bash
python -m uvicorn backend.main:app --reload
```

Backend API:

`http://localhost:8000`

Swagger documentation:

`http://localhost:8000/docs`

### 4. Run Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local frontend URL displayed in your terminal. To use a different backend address, copy `frontend/.env.example` to `frontend/.env` and edit `VITE_API_URL`.

### 5. Run Tests

```bash
pip install -r requirements-dev.txt
pytest
```

`requirements-dev.txt` also covers the analysis scripts and knowledge base rebuild (`python rag/build_knowledge_base.py`).

## 🐳 Docker Setup

Make sure Docker Desktop is running.

Build and start the backend:

```bash
docker compose up -d --build
```

Check running containers:

```bash
docker compose ps
```

View backend logs:

```bash
docker compose logs -f backend
```

Stop the application:

```bash
docker compose down
```

## 📊 Project Results

The project includes:
- Historical PSL data analysis.
- Exploratory data visualizations.
- A trained Random Forest model.
- An interactive React dashboard.
- A FastAPI backend.
- An AI-powered RAG assistant.

Detailed evaluation metrics and findings are documented in the project notebooks.

## ⚠️ Limitations

- Historical data coverage affects analytical results.
- Missing or inconsistent records can affect statistics.
- Machine Learning predictions are not guaranteed outcomes.
- AI responses depend on retrieved information and available knowledge.
- The application requires appropriate API configuration for AI functionality.

## 🚀 Future Improvements

- Deploy the complete application online.
- Improve prediction performance with additional historical features.
- Expand the cricket knowledge base.
- Add more player comparison features.
- Improve dashboard filtering and analytics.

## 👨‍💻 Developer

**Muneeb Javed**

Project: CricketIQ — PSL Cricket Performance & Match Intelligence

GitHub Repository:  
https://github.com/muneebjaved192/CricketIQ

---

*Developed as an Introduction to Data Science semester project.*