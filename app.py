from flask import Flask, render_template, request, jsonify
import json
import os
from dotenv import load_dotenv
from llm_service import compare_products

load_dotenv()

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max request size


@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

@app.route('/')
def index():
    """Render the main comparison page"""
    return render_template('index.html')

@app.route('/api/compare', methods=['POST', 'OPTIONS'])
def compare():
    """
    API endpoint to compare two products
    Expected JSON:
    {
        "priority": "user priority",
        "product_a": "product A description",
        "product_b": "product B description"
    }
    """
    if request.method == 'OPTIONS':
        return '', 204
    
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No JSON data provided'}), 400
        
        
        required_fields = ['priority', 'product_a', 'product_b']
        missing_fields = [f for f in required_fields if f not in data or not data[f]]
        
        if missing_fields:
            return jsonify({'error': f'Missing required fields: {", ".join(missing_fields)}'}), 400
        
        
        result = compare_products(
            priority=data['priority'].strip(),
            product_a=data['product_a'].strip(),
            product_b=data['product_b'].strip()
        )
        
        return jsonify(result), 200 if result['status'] == 'success' else 500
    
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'OK', 'provider': os.getenv('LLM_PROVIDER', 'groq')}), 200

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    
    llm_provider = os.getenv('LLM_PROVIDER', 'groq')
    print(f"✓ LLM Provider: {llm_provider}")
    
    if llm_provider == 'groq' and not os.getenv('GROQ_API_KEY'):
        print("✗ ERROR: GROQ_API_KEY not set in .env file")
        exit(1)
    elif llm_provider == 'ollama':
        print("✓ Using local Ollama (make sure it's running on port 11434)")
    elif llm_provider == 'huggingface' and not os.getenv('HUGGINGFACE_API_KEY'):
        print("✗ ERROR: HUGGINGFACE_API_KEY not set in .env file")
        exit(1)
    
    print("✓ Starting Flask application...")
    app.run(debug=True, host='127.0.0.1', port=5000)
