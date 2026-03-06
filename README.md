# Product Comparison Assistant

A web-based product comparison tool powered by Flask and FREE LLM APIs. Compare two products intelligently using Groq (free API), Ollama (local), or HuggingFace (free tier).

## Overview

This application provides an intelligent product comparison system that leverages AI to analyze and compare products side-by-side. Get structured insights including pros, cons, and AI-generated recommendations with confidence scores.

## Architecture

```
Frontend (HTML/CSS/JS)
        ↓
Flask Backend
        ↓
LLM API (Groq/Ollama/HuggingFace)
        ↓
Structured Output
```

## Features

- **Smart Comparison**: Uses AI to analyze and compare products intelligently
- **Structured Output**: Gets organized comparison tables, pros/cons, and recommendations
- **Modern UI**: Clean, responsive and user-friendly interface
- **Real-time Analysis**: Fast comparison processing with multiple LLM options
- **Confidence Scoring**: AI-generated confidence scores for recommendations
- **Easy Setup**: Minimal dependencies and simple configuration

## Prerequisites

- **Python** 3.8 or higher
- **pip** (Python package manager)
- **API Key** for one of these FREE LLM providers:
  - **Groq** (Recommended) - [Get free API key](https://console.groq.com) - Fastest, most generous rate limits
  - **Ollama** - Completely local, no internet/API key needed
  - **HuggingFace** - Free tier available

## Installation & Setup

### 1. Clone/Setup the Project

```bash
cd e:\Jhanani_projects\llm
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the example environment file and add your API credentials:

```bash
cp .env.example .env
```

Edit `.env` and add your API key:

```
GROQ_API_KEY=your_groq_api_key_here
# or for other providers:
# OLLAMA_URL=http://localhost:11434
# HUGGINGFACE_API_KEY=your_huggingface_key
```

### 5. Run the Application

```bash
python app.py
```

The app will be available at `http://localhost:5000`

## Project Structure

```
llm/
├── app.py                 # Flask application & main entry point
├── llm_service.py         # LLM service wrapper for different providers
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── README.md             # This file
├── static/
│   ├── script.js         # Frontend JavaScript
│   └── style.css         # Frontend styling
├── templates/
│   └── index.html        # Main HTML template
├── test_api.py           # API testing utilities
├── test_groq.py          # Groq-specific tests
└── debug_groq.py         # Debug tools for Groq
```

## Usage

### Web Interface

1. Open http://localhost:5000 in your browser
2. Enter two product names/descriptions
3. Click "Compare"
4. View detailed comparison results

### API Endpoint

**POST** `/api/compare`

Request body:
```json
{
  "product1": "Product A description",
  "product2": "Product B description"
}
```

Response:
```json
{
  "comparison": "Detailed comparison analysis",
  "pros_cons": {
    "product1": {"pros": [...], "cons": [...]},
    "product2": {"pros": [...], "cons": [...]}
  },
  "recommendation": "AI recommendation",
  "confidence_score": 0.85
}
```

## Available LLM Providers

### Groq (Recommended)
```
1. Sign up at https://console.groq.com
2. Create an API key
3. Add to .env: GROQ_API_KEY=your_key
4. Set LLM_PROVIDER=groq
```

### Ollama (Local)
```
1. Install Ollama: https://ollama.ai
2. Run: ollama run llama2
3. Leave GROQ_API_KEY empty in .env
4. App automatically uses local Ollama
```

### HuggingFace
```
1. Sign up at https://huggingface.co
2. Create an API token
3. Add to .env: HUGGINGFACE_API_KEY=your_token
4. Set LLM_PROVIDER=huggingface
```

## Troubleshooting

### Port Already in Use
```bash
# Change port in app.py or run on different port:
python app.py --port 5001
```

### API Key Not Working
- Verify your API key is correct in `.env`
- Check rate limits on your LLM provider
- Ensure internet connection is active

### Slow Responses
- Increase timeout values in `llm_service.py`
- Switch to Groq for faster processing
- Check your internet connection

## Testing

Run test files to verify setup:

```bash
python test_api.py        # Test API endpoints
python test_groq.py       # Test Groq integration
python debug_groq.py      # Debug Groq issues
```


### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure LLM Provider

Choose ONE of the following options:

#### Option A: Groq (Recommended - Free API)
1. Sign up at https://console.groq.com
2. Get your API key from https://console.groq.com/keys
3. Create `.env` file:
   ```
   LLM_PROVIDER=groq
   GROQ_API_KEY=gsk_your-actual-key-here
   ```

#### Option B: Ollama (Local - Completely Free)
1. Install Ollama from https://ollama.ai/
2. Pull a model:
   ```bash
   ollama pull mistral
   # or
   ollama pull neural-chat
   ```
3. Create `.env` file:
   ```
   LLM_PROVIDER=ollama
   ```
4. Keep Ollama running in background:
   ```bash
   ollama serve
   ```

#### Option C: HuggingFace (Free Tier)
1. Sign up at https://huggingface.co
2. Get your API token from https://huggingface.co/settings/tokens
3. Create `.env` file:
   ```
   LLM_PROVIDER=huggingface
   HUGGINGFACE_API_KEY=hf_your-actual-token-here
   ```

### 5. Run the Application

```bash
python app.py
```

The app will be available at: `http://127.0.0.1:5000`

## Usage

1. Open the web application in your browser
2. Enter your priority (e.g., "cost", "performance", "reliability")
3. Describe Product A and Product B
4. Click "Compare Products"
5. View the structured analysis with:
   - Summary
   - Comparison table
   - Pros and cons for each product
   - Priority-based analysis
   - Final recommendation with confidence score

## Project Structure

```
llm/
├── app.py                  # Flask application
├── llm_service.py          # LLM integration and comparison logic
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
├── templates/
│   └── index.html         # Main UI template
└── static/
    ├── style.css          # Styling
    └── script.js          # Frontend logic
```

## API Endpoints

### POST `/api/compare`
Compares two products based on priorities.

**Request:**
```json
{
    "priority": "cost",
    "product_a": "Product A description...",
    "product_b": "Product B description..."
}
```

**Response:**
```json
{
    "status": "success",
    "data": {
        "summary": "...",
        "comparison_table": [...],
        "product_a_pros": [...],
        "product_a_cons": [...],
        "product_b_pros": [...],
        "product_b_cons": [...],
        "priority_analysis": "...",
        "final_verdict": "...",
        "confidence_score": 85
    }
}
```

## Free LLM Providers Comparison

| Provider | Cost | Speed | Accuracy | Setup |
|----------|------|-------|----------|-------|
| **Groq** | Free | Fastest | High | Easy (API key) |
| **Ollama** | Free | Fast | High | Medium (Install) |
| **HuggingFace** | Free | Slower | Medium | Easy (API token) |

## Future Enhancements

- User authentication and saved comparisons
- Database for comparison history
- CSV/PDF export functionality
- Batch comparison of multiple products
- Custom comparison criteria
- Support for more models

