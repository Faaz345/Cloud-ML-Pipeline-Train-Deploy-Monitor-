# 🚀 ML Ops Studio | Production AI Pipeline

ML Ops Studio is a professional-grade machine learning pipeline designed to handle the end-to-end lifecycle of an AI model—from data ingestion and training to real-time inference and system monitoring.

## 🌟 Overview

This system provides a streamlined interface for data scientists and engineers to deploy and monitor ML models without managing complex infrastructure manually. It features a modern AI SaaS dashboard for a seamless production experience.

### Key Features
- **📦 Data Ingestion**: Simple drag-and-drop CSV upload system to feed data into the pipeline.
- **🧠 Model Training**: Automated training pipeline using a Random Forest Regressor with real-time progress tracking and accuracy reporting.
- **⚡ Live Inference**: High-performance prediction endpoint with an intuitive interface for real-time results.
- **📈 Monitoring & Logs**: Complete audit trail of all inference requests, inputs, and outputs for model drift analysis and debugging.

---

## 🛠️ Tech Stack

### Backend
- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) (High performance, easy to use)
- **Server**: [Uvicorn](https://www.uvicorn.org/)
- **Data Processing**: [Pandas](https://pandas.pydata.org/)
- **Machine Learning**: [Scikit-Learn](https://scikit-learn.org/)
- **Model Persistence**: [Joblib](https://joblib.readthedocs.io/)

### Frontend
- **Styling**: [Tailwind CSS](https://tailwindcss.com/) (Modern, responsive utility-first CSS)
- **Icons**: [FontAwesome 6](https://fontawesome.com/)
- **UI Pattern**: Single Page Application (SPA) with dynamic view switching.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Faaz345/Cloud-ML-Pipeline-Train-Deploy-Monitor-.git
   cd "Cloud ML Pipeline (Train → Deploy → Monitor)"
   ```

2. **Create a virtual environment (Optional but Recommended)**
   ```bash
   python -m venv venv
   # Windows:
   .\\venv\\Scripts\\activate
   # macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

1. **Start the FastAPI server**
   ```bash
   uvicorn app.main:app --reload
   ```

2. **Access the Dashboard**
   Open your browser and navigate to:
   `http://localhost:8000` (or the port specified in your config)

---

## 📂 Project Structure

```text
├── app/
│   ├── routes/          # API endpoints (upload, train, predict, monitoring)
│   ├── services/        # Core business logic (ML training, data handling)
│   ├── utils/           # Helper functions
│   ├── config.py        # System configurations
│   └── main.py          # Application entry point
├── data/                # Stored uploaded datasets
├── saved_models/        # Serialized model files (.joblib)
├── logs/                # System and prediction logs
├── static/              # Frontend assets (CSS, JS)
├── templates/           # HTML templates
└── requirements.txt     # Python dependencies
```

---

## ⚙️ API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/upload-dataset` | `POST` | Uploads a CSV file for training |
| `/train-model` | `POST` | Triggers model training and deployment |
| `/predict` | `POST` | Returns prediction for a given feature vector |
| `/logs` | `GET` | Retrieves history of all predictions |
| `/models` | `GET` | Checks status of deployed models |

---

## 📝 License
This project is for educational and production prototyping purposes.
