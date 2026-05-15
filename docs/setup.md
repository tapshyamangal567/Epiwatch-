# 🚀 Setup Guide

## Prerequisites
- Python 3.10+
- Node.js 18+
- Git

## Step 1 — Clone the Repository
git clone https://github.com/tapshyamangal567/Epiwatch-.git
cd Epiwatch-

## Step 2 — Download AI Models
The trained .pkl models are hosted on Google Drive due to GitHub size limits.

1. Download from [Google Drive](https://drive.google.com/drive/folders/18BCBVmVKF5AusJdt-er1oD8fhAJLAQZG)
2. Create a models/ directory inside backend/
   mkdir backend/models
3. Place these files inside backend/models/
   - lstm_model.pkl
   - xgb_model.pkl
   - gb_model.pkl

## Step 3 — Backend Setup
cd backend
python -m venv venv

# Mac/Linux
source venv/bin/activate

# Windows
venv\Scripts\activate

pip install -r requirements.txt
cp .env.example .env
# Edit .env and fill in your values

python -m uvicorn main:app --reload

Backend runs at: http://127.0.0.1:8000
Swagger docs at: http://127.0.0.1:8000/docs

## Step 4 — Frontend Setup
Open a new terminal:

cd Epiwatch-/epiwatch
npm install
npm run dev

Frontend runs at: http://localhost:5173

## Troubleshooting

| Problem | Fix |
|---|---|
| Model file not found | Make sure .pkl files are inside backend/models/ |
| Port already in use | Kill the process using that port and retry |
| npm install fails | Make sure Node.js 18+ is installed |
| Python version error | Use Python 3.10 or above |
| venv not activating on Windows | Run as Administrator |