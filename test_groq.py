#!/usr/bin/env python
import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('GROQ_API_KEY')
print(f'✓ API Key loaded: {api_key[:20]}...')

url = 'https://api.groq.com/openai/v1/chat/completions'

headers = {
    'Authorization': f'Bearer {api_key}',
    'Content-Type': 'application/json'
}


payloads = [
    {
        'model': 'llama-3.1-70b-versatile',
        'messages': [{'role': 'user', 'content': 'Hello'}],
        'max_tokens': 50
    },
    {
        'model': 'llama-3.1-405b-reasoning',
        'messages': [{'role': 'user', 'content': 'Hello'}],
        'max_tokens': 50
    },
    {
        'model': 'mixtral-8x7b-32768',
        'messages': [{'role': 'user', 'content': 'Hello'}],
        'max_tokens': 50
    },
    {
        'model': 'deepseek-r1-distill-llama-70b',
        'messages': [{'role': 'user', 'content': 'Hello'}],
        'max_tokens': 50
    }
]

for i, payload in enumerate(payloads, 1):
    try:
        print(f'\n[Test {i}] Model: {payload["model"]}')
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        print(f'Status: {response.status_code}')
        
        if response.status_code == 200:
            data = response.json()
            print(f'✓ SUCCESS: {data["choices"][0]["message"]["content"][:100]}')
            break
        else:
            error_data = response.json()
            error_msg = error_data.get('error', {}).get('message', 'Unknown error')
            print(f'Error: {error_msg[:150]}')
    except Exception as e:
        print(f'Exception: {str(e)}')
