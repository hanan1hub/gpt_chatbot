# GPT Chatbot Project

A full-stack AI chatbot application with multiple AI model support (Groq, Ollama) and a modern web interface.

## 🚀 Features

- **Multiple AI Backends**: Support for Groq Cloud API and local Ollama models
- **Real-time Chat**: Interactive chat interface with streaming responses
- **Model Switching**: Switch between different AI models on the fly
- **Modern UI**: Clean, responsive React-based frontend
- **FastAPI Backend**: High-performance Python backend with CORS support
- **Easy Deployment**: Simple setup and configuration

## 🛠 Tech Stack

### Frontend
- React 18
- TypeScript
- Vite
- Tailwind CSS
- Lucide React Icons

### Backend
- FastAPI
- Python 3.8+
- Groq Python SDK
- Ollama Python Client
- Uvicorn ASGI server

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- Node.js (v16 or higher)
- Python (v3.8 or higher)
- Ollama (optional, for local models)

## 🔧 Installation

### 1. Clone the Repository
```bash
git clone <https://github.com/hanan1hub/gpt_chatbot.git>
cd gpt_chatbot
```

### 2. Backend Setup
```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Frontend Setup
```bash
cd frontend

# Install dependencies
npm install
```

## ⚙️ Configuration

### Groq API Setup
1. Get your Groq API key from [Groq Console](https://console.groq.com)
2. Create a `.env` file in the backend directory:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### Supported Groq Models
Currently supported models (as of latest update):
- `llama-3.1-8b-instant`
- `llama-3.1-70b-versatile`
- `mixtral-8x7b-32768`
- `gemma2-9b-it`

### Ollama Setup (Optional)
1. Install Ollama from [ollama.ai](https://ollama.ai)
2. Start Ollama service:
```bash
ollama serve
```
3. Pull desired models:
```bash
ollama pull llama3.1:8b
ollama pull mistral:7b
```

## 🚀 Running the Application

### Start the Backend
```bash
cd backend

# Activate virtual environment (if not already activated)
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Start the FastAPI server
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```
The backend will be available at: **http://127.0.0.1:8000**

### Start the Frontend
```bash
cd frontend

# Start the development server
npm run dev
```
The frontend will be available at: **http://localhost:5173**

## 📁 Project Structure

```
gpt_chatbot/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── requirements.txt     # Python dependencies
│   ├── .env                # Environment variables
│   └── venv/               # Python virtual environment
└── frontend/
    ├── src/
    │   ├── components/     # React components
    │   ├── App.tsx        # Main App component
    │   └── main.tsx       # React entry point
    ├── package.json       # Node.js dependencies
    ├── vite.config.ts     # Vite configuration
    └── tailwind.config.js # Tailwind CSS configuration
```

## 🔌 API Endpoints

### POST /chat
Send a message to the chatbot.

**Request Body:**
```json
{
  "message": "Your message here",
  "model": "groq-llama-3.1-8b-instant",
  "stream": true
}
```

**Response:** Streaming response with chatbot replies.

### GET /models
Get available AI models.

**Response:**
```json
{
  "groq_models": [
    "llama-3.1-8b-instant",
    "llama-3.1-70b-versatile",
    "mixtral-8x7b-32768",
    "gemma2-9b-it"
  ],
  "ollama_models": [
    "llama3.1:8b",
    "mistral:7b"
  ]
}
```

## 🎯 Usage

1. Open your browser and navigate to **http://localhost:5173**
2. Select your preferred AI model from the dropdown
3. Start chatting with the AI assistant
4. Switch between different models to compare responses

## 🔄 Model Configuration

To add new models, update the `available_models` in your backend code:

```python
available_models = {
    "groq": [
        "llama-3.1-8b-instant",
        "llama-3.1-70b-versatile",
        "mixtral-8x7b-32768", 
        "gemma2-9b-it"
    ],
    "ollama": [
        "llama3.1:8b",
        "mistral:7b",
        "codellama:7b"
    ]
}
```

## 🐛 Troubleshooting

### Common Issues

**Groq API Errors:**
- Ensure your API key is valid and properly set in the `.env` file
- Check that you're using supported models (see list above)

**Ollama Connection Issues:**
- Verify Ollama is running: `ollama serve`
- Check if models are downloaded: `ollama list`
- Ensure Ollama is accessible at http://localhost:11434

**CORS Errors:**
- Backend is configured to allow requests from http://localhost:5173
- Verify frontend is running on the correct port

**Module Not Found Errors:**
- Ensure virtual environment is activated
- Reinstall requirements: `pip install -r requirements.txt`

## 📝 License

This project is licensed under the MIT License.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

---
