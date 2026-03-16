# AI Advisor API (Microservice)

A high-performance FastAPI microservice that provides an AI Advisor interface powered by Google Gemini.

## Features
- **FastAPI**: Modern, fast web framework.
- **Gemini Integration**: Seamless connection to Google's latest LLMs.
- **Dockerized**: Ready to run anywhere.
- **Render Ready**: `render.yaml` included for one-click deployment.
- **Generic Design**: Can be used in any project (EdTech, Fintech, etc.).

## Setup

### 1. Clone & Install
```bash
pip install -r requirements.txt
```

### 2. Environment Variables
Create a `.env` file:
```env
GOOGLE_GEMINI_API_KEY=your_key
```

### 3. Run Locally
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

## API Usage

### Health Check
`GET /health`

### Chat
`POST /api/v1/chat`

**Payload:**
```json
{
  "message": "What career should I choose if I like math?",
  "history": [
    {"role": "user", "content": "Hi"},
    {"role": "model", "content": "Hello! I am your AI Advisor."}
  ],
  "user_context": {
    "interests": ["math", "coding"],
    "level": "High School"
  }
}
```

## Docker
```bash
docker build -t ai-advisor-api .
docker run -p 8000:8000 --env-file .env ai-advisor-api
```

## Deploy to Render
1. Push this code to a GitHub repo.
2. Connect the repo to Render.
3. Use the `render.yaml` or create a new Web Service.
