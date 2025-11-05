"""
Mem0 API Server for Railway Deployment
Provides memory layer for AAE ecosystem
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from datetime import datetime
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Configuration
API_KEY = os.getenv('MEM0_API_KEY', 'carla_mem0_2025')
PORT = int(os.getenv('PORT', 5000))

# In-memory storage (will be replaced with proper database in production)
memory_store = {}

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'mem0-api',
        'version': '1.0.0',
        'timestamp': datetime.now().isoformat()
    })

@app.route('/v1/memory/add', methods=['POST'])
def add_memory():
    """Add memory for an agent and user"""
    # Verify API key
    auth_header = request.headers.get('Authorization', '')
    if not auth_header.startswith('Bearer ') or auth_header.split(' ')[1] != API_KEY:
        return jsonify({'error': 'Unauthorized'}), 401
    
    data = request.get_json()
    
    # Extract parameters
    messages = data.get('messages', [])
    agent_id = data.get('agent_id', 'default')
    user_id = data.get('user_id', 'default')
    metadata = data.get('metadata', {})
    
    # Create memory key
    memory_key = f"{user_id}:{agent_id}"
    
    # Initialize memory for this key if it doesn't exist
    if memory_key not in memory_store:
        memory_store[memory_key] = []
    
    # Add memory entry
    memory_entry = {
        'id': len(memory_store[memory_key]) + 1,
        'messages': messages,
        'metadata': metadata,
        'timestamp': datetime.now().isoformat()
    }
    
    memory_store[memory_key].append(memory_entry)
    
    return jsonify({
        'status': 'success',
        'memory_id': memory_entry['id'],
        'agent_id': agent_id,
        'user_id': user_id,
        'timestamp': memory_entry['timestamp']
    })

@app.route('/v1/memory/get', methods=['GET'])
def get_memory():
    """Get all memories for an agent and user"""
    # Verify API key
    auth_header = request.headers.get('Authorization', '')
    if not auth_header.startswith('Bearer ') or auth_header.split(' ')[1] != API_KEY:
        return jsonify({'error': 'Unauthorized'}), 401
    
    agent_id = request.args.get('agent_id', 'default')
    user_id = request.args.get('user_id', 'default')
    
    memory_key = f"{user_id}:{agent_id}"
    
    memories = memory_store.get(memory_key, [])
    
    return jsonify({
        'memories': memories,
        'count': len(memories),
        'agent_id': agent_id,
        'user_id': user_id,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/v1/memory/search', methods=['POST'])
def search_memory():
    """Search memories for an agent and user"""
    # Verify API key
    auth_header = request.headers.get('Authorization', '')
    if not auth_header.startswith('Bearer ') or auth_header.split(' ')[1] != API_KEY:
        return jsonify({'error': 'Unauthorized'}), 401
    
    data = request.get_json()
    
    query = data.get('query', '')
    agent_id = data.get('agent_id', 'default')
    user_id = data.get('user_id', 'default')
    
    memory_key = f"{user_id}:{agent_id}"
    
    memories = memory_store.get(memory_key, [])
    
    # Simple search - look for query in message content
    results = []
    for memory in memories:
        for message in memory.get('messages', []):
            content = message.get('content', '')
            if query.lower() in content.lower():
                results.append(memory)
                break
    
    return jsonify({
        'results': results,
        'count': len(results),
        'query': query,
        'agent_id': agent_id,
        'user_id': user_id,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/v1/memory/delete', methods=['DELETE'])
def delete_memory():
    """Delete a specific memory"""
    # Verify API key
    auth_header = request.headers.get('Authorization', '')
    if not auth_header.startswith('Bearer ') or auth_header.split(' ')[1] != API_KEY:
        return jsonify({'error': 'Unauthorized'}), 401
    
    data = request.get_json()
    
    memory_id = data.get('memory_id')
    agent_id = data.get('agent_id', 'default')
    user_id = data.get('user_id', 'default')
    
    memory_key = f"{user_id}:{agent_id}"
    
    if memory_key in memory_store:
        memory_store[memory_key] = [
            m for m in memory_store[memory_key] 
            if m['id'] != memory_id
        ]
    
    return jsonify({
        'status': 'success',
        'memory_id': memory_id,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/v1/memory/clear', methods=['DELETE'])
def clear_memory():
    """Clear all memories for an agent and user"""
    # Verify API key
    auth_header = request.headers.get('Authorization', '')
    if not auth_header.startswith('Bearer ') or auth_header.split(' ')[1] != API_KEY:
        return jsonify({'error': 'Unauthorized'}), 401
    
    data = request.get_json()
    
    agent_id = data.get('agent_id', 'default')
    user_id = data.get('user_id', 'default')
    
    memory_key = f"{user_id}:{agent_id}"
    
    if memory_key in memory_store:
        del memory_store[memory_key]
    
    return jsonify({
        'status': 'success',
        'agent_id': agent_id,
        'user_id': user_id,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/v1/stats', methods=['GET'])
def get_stats():
    """Get memory statistics"""
    # Verify API key
    auth_header = request.headers.get('Authorization', '')
    if not auth_header.startswith('Bearer ') or auth_header.split(' ')[1] != API_KEY:
        return jsonify({'error': 'Unauthorized'}), 401
    
    total_memories = sum(len(memories) for memories in memory_store.values())
    total_keys = len(memory_store)
    
    return jsonify({
        'total_memory_keys': total_keys,
        'total_memories': total_memories,
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    print(f"🚀 Starting Mem0 API Server...")
    print(f"📍 Server will be available at: http://0.0.0.0:{PORT}")
    print(f"🔑 API Key authentication enabled")
    app.run(host='0.0.0.0', port=PORT, debug=False)
