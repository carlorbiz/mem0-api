# Mem0 API Server for Railway

This is a lightweight Mem0-compatible API server designed for deployment on Railway.app.

## Features

- ✅ Memory storage for AI agents
- ✅ User and agent-specific memory contexts
- ✅ Memory search functionality
- ✅ API key authentication
- ✅ Health check endpoint
- ✅ Statistics endpoint

## API Endpoints

### Health Check
```bash
GET /health
```

### Add Memory
```bash
POST /v1/memory/add
Authorization: Bearer YOUR_API_KEY
Content-Type: application/json

{
  "messages": [
    {"role": "user", "content": "Hello"},
    {"role": "assistant", "content": "Hi there!"}
  ],
  "agent_id": "fred",
  "user_id": "carla@carlorbiz.com.au",
  "metadata": {}
}
```

### Get All Memories
```bash
GET /v1/memory/get?agent_id=fred&user_id=carla@carlorbiz.com.au
Authorization: Bearer YOUR_API_KEY
```

### Search Memories
```bash
POST /v1/memory/search
Authorization: Bearer YOUR_API_KEY
Content-Type: application/json

{
  "query": "course generation",
  "agent_id": "fred",
  "user_id": "carla@carlorbiz.com.au"
}
```

### Delete Memory
```bash
DELETE /v1/memory/delete
Authorization: Bearer YOUR_API_KEY
Content-Type: application/json

{
  "memory_id": 1,
  "agent_id": "fred",
  "user_id": "carla@carlorbiz.com.au"
}
```

### Clear All Memories
```bash
DELETE /v1/memory/clear
Authorization: Bearer YOUR_API_KEY
Content-Type: application/json

{
  "agent_id": "fred",
  "user_id": "carla@carlorbiz.com.au"
}
```

### Get Statistics
```bash
GET /v1/stats
Authorization: Bearer YOUR_API_KEY
```

## Railway Deployment Instructions

### 1. Create a New Railway Project

1. Go to [Railway.app](https://railway.app)
2. Click "New Project"
3. Select "Deploy from GitHub repo"
4. Connect your GitHub account if not already connected
5. Select the repository containing these files

### 2. Configure Environment Variables

In the Railway dashboard, add these environment variables:

```
MEM0_API_KEY=carla_mem0_2025
```

Railway will automatically set the `PORT` variable.

### 3. Deploy

Railway will automatically:
- Detect the Python application
- Install dependencies from `requirements.txt`
- Start the server using the `Procfile`
- Provide a public HTTPS URL

### 4. Get Your Public URL

After deployment, Railway will provide a URL like:
```
https://mem0-api-production.up.railway.app
```

### 5. Test the Deployment

```bash
curl https://your-railway-url.railway.app/health
```

You should see:
```json
{
  "status": "healthy",
  "service": "mem0-api",
  "version": "1.0.0",
  "timestamp": "2025-11-06T..."
}
```

## Integration with VibeSDK

Once deployed, update your VibeSDK environment variables:

```bash
MEM0_BASE_URL=https://your-railway-url.railway.app
MEM0_API_KEY=carla_mem0_2025
```

## Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Run the server
python mem0_api_server.py
```

The server will be available at `http://localhost:5000`.

## Production Considerations

**Note:** This implementation uses in-memory storage, which means:
- ⚠️ Data is lost on server restart
- ⚠️ Not suitable for production without persistent storage

For production, you should:
1. Add a database (PostgreSQL, MongoDB, etc.)
2. Implement proper data persistence
3. Add rate limiting
4. Implement proper logging
5. Add monitoring and alerts

## Future Enhancements

- [ ] PostgreSQL database integration
- [ ] Vector search for semantic memory retrieval
- [ ] Memory summarization
- [ ] Automatic memory pruning
- [ ] Memory export/import
- [ ] WebSocket support for real-time updates

## Support

For issues or questions, contact: carla@carlorbiz.com.au
