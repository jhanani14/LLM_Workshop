#!/usr/bin/env python
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('GROQ_API_KEY')

if not api_key:
    print("ERROR: GROQ_API_KEY not found in .env")
    exit(1)

print(f"✓ API Key: {api_key[:20]}...")


try:
    from groq import Groq
    print("✓ Groq SDK imported successfully")
    
    client = Groq(api_key=api_key)
    
    
    print("\nTesting with llama-3.1-70b-versatile...")
    
    message = client.chat.completions.create(
        messages=[
            {"role": "user", "content": '{"test": "json"}'}
        ],
        model="llama-3.1-70b-versatile",
        temperature=0.7,
        max_tokens=100,
    )
    
    print(f"✓ Response: {message.choices[0].message.content}")
    
except ImportError:
    print("ERROR: Groq SDK not installed")
except Exception as e:
    print(f"ERROR: {type(e).__name__}: {str(e)}")
