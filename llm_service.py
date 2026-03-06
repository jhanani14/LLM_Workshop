import os
import json
import requests
import re
from typing import Dict, Any


LLM_PROVIDER = os.getenv('LLM_PROVIDER', 'openrouter')



def estimate_tokens(text: str) -> int:
    
    return len(text) // 4


def extract_json_from_text(text: str) -> dict:
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    json_match = re.search(r'```(?:json)?\s*({.*?})\s*```', text, re.DOTALL)
    if json_match:
        return json.loads(json_match.group(1))

    start = text.find('{')
    end = text.rfind('}')
    if start != -1 and end != -1:
        return json.loads(text[start:end+1])

    raise json.JSONDecodeError("Could not extract valid JSON", text, 0)


def get_openrouter_response(prompt: str) -> str:
    api_key = os.getenv('OPENROUTER_API_KEY')

    if not api_key:
        raise ValueError("OPENROUTER_API_KEY not set in .env file")

    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openrouter/free",
        "messages": [
            {
                "role": "system",
                "content": "You are a product comparison expert. Always respond with valid JSON only."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.5,
        "max_tokens": 2000
    }

    response = requests.post(url, headers=headers, json=payload, timeout=30)

    if response.status_code != 200:
        raise ValueError(f"OpenRouter API Error {response.status_code}: {response.text}")

    data = response.json()

    return data["choices"][0]["message"]["content"].strip()



def get_llm_response(prompt: str) -> str:
    if LLM_PROVIDER == "openrouter":
        return get_openrouter_response(prompt)
    else:
        raise ValueError(f"Unsupported LLM provider: {LLM_PROVIDER}")



def compare_products(priority: str, product_a: str, product_b: str) -> Dict[str, Any]:

    prompt = f"""
You are an intelligent product comparison assistant.

Compare the following two options.

User Priority: {priority}

Product A:
{product_a}

Product B:
{product_b}

Provide the analysis in the following JSON format ONLY:

{{
    "summary": "Brief overview of both products",
    "comparison_table": [
        {{"criteria": "criterion name", "product_a": "value", "product_b": "value"}}
    ],
    "product_a_pros": ["pro1", "pro2"],
    "product_a_cons": ["con1", "con2"],
    "product_b_pros": ["pro1", "pro2"],
    "product_b_cons": ["con1", "con2"],
    "priority_analysis": "Analysis based on user priority",
    "final_verdict": "Clear recommendation",
    "confidence_score": 85
}}

IMPORTANT:
Return ONLY the JSON object.
No markdown.
No code blocks.
No extra explanation.
"""

    try:
        response_text = get_llm_response(prompt)

        if not response_text.strip():
            return {
                "status": "error",
                "message": "Empty response from LLM"
            }

        
        prompt_tokens = estimate_tokens(prompt)
        response_tokens = estimate_tokens(response_text)
        total_tokens = prompt_tokens + response_tokens

        comparison_data = extract_json_from_text(response_text)

        return {
            "status": "success",
            "data": comparison_data,
            "token_usage": {
                "prompt_tokens_estimated": prompt_tokens,
                "response_tokens_estimated": response_tokens,
                "total_tokens_estimated": total_tokens
            }
        }

    except json.JSONDecodeError as e:
        return {
            "status": "error",
            "message": f"Failed to parse LLM JSON: {str(e)}",
            "raw_response": response_text[:500] if "response_text" in locals() else "No response"
        }

    except Exception as e:
        return {
            "status": "error",
            "message": f"Error comparing products: {str(e)}"
        }