# NeuroVision API Documentation

## Overview

The NeuroVision API provides REST endpoints and WebSocket connections for EEG data processing, intent classification, and user management.

**Base URL**: `http://localhost:8000`
**API Version**: v1
**Authentication**: JWT Bearer tokens

## Table of Contents

1. [Authentication](#authentication)
2. [Users](#users)
3. [EEG Data](#eeg-data)
4. [Intent Prediction](#intent-prediction)
5. [Calibration](#calibration)
6. [Analytics](#analytics)
7. [WebSocket](#websocket)

---

## Authentication

### Register

Create a new user account.

**Endpoint**: `POST /api/v1/auth/register`

**Request**:
```json
{
  "email": "user@example.com",
  "username": "neurovision_user",
  "password": "SecurePassword123!",
  "full_name": "John Doe"
}
```

**Response** (200 OK):
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": "uuid",
    "email": "user@example.com",
    "username": "neurovision_user",
    "full_name": "John Doe"
  }
}
```

### Login

Authenticate with existing credentials.

**Endpoint**: `POST /api/v1/auth/login`

**Request**:
```json
{
  "email": "user@example.com",
  "password": "SecurePassword123!"
}
```

**Response** (200 OK):
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": "uuid",
    "email": "user@example.com",
    "username": "neurovision_user",
    "full_name": "John Doe"
  }
}
```

---

## Users

### Get Current User

Retrieve authenticated user profile.

**Endpoint**: `GET /api/v1/users/me`

**Headers**:
```
Authorization: Bearer <access_token>
```

**Response** (200 OK):
```json
{
  "id": "uuid",
  "email": "user@example.com",
  "username": "neurovision_user",
  "full_name": "John Doe",
  "avatar_url": null,
  "is_verified": true,
  "role": "user"
}
```

---

## EEG Data

### Start EEG Session

Begin a new EEG recording session.

**Endpoint**: `POST /api/v1/eeg/sessions/start`

**Headers**:
```
Authorization: Bearer <access_token>
```

**Query Parameters**:
- `session_type` (optional): "calibration", "live", or "testing" (default: "live")

**Response** (200 OK):
```json
{
  "session_id": "uuid",
  "status": "started",
  "start_time": "2024-02-08T12:30:45Z"
}
```

### Get Session Details

Retrieve information about a specific session.

**Endpoint**: `GET /api/v1/eeg/sessions/{session_id}`

**Headers**:
```
Authorization: Bearer <access_token>
```

**Response** (200 OK):
```json
{
  "session_id": "uuid",
  "session_type": "live",
  "start_time": "2024-02-08T12:30:45Z",
  "duration_seconds": 300,
  "num_samples": 75000,
  "quality_score": 0.92
}
```

### Upload EEG Data

Submit EEG data chunk to a session.

**Endpoint**: `POST /api/v1/eeg/data`

**Headers**:
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Request**:
```json
{
  "session_id": "uuid",
  "eeg_chunk": [[ch1_data...], [ch2_data...], ..., [ch8_data...]],
  "timestamp": "2024-02-08T12:30:45Z"
}
```

**Response** (200 OK):
```json
{
  "status": "success",
  "samples_recorded": 250
}
```

---

## Intent Prediction

### Predict Intent

Get intent prediction from EEG data.

**Endpoint**: `POST /api/v1/intents/predict`

**Headers**:
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Request**:
```json
{
  "eeg_data": [[ch1_250_samples], [ch2_250_samples], ..., [ch8_250_samples]],
  "session_id": "uuid",
  "visual_context": {
    "detected_objects": [
      {
        "type": "person",
        "confidence": 0.95,
        "location": "center"
      }
    ]
  },
  "temporal_context": {
    "recent_intents": ["rest", "rest", "navigate"]
  }
}
```

**Response** (200 OK):
```json
{
  "predicted_intent": "navigate",
  "confidence": 0.92,
  "all_predictions": [
    {"intent": "navigate", "confidence": 0.92},
    {"intent": "call", "confidence": 0.05},
    {"intent": "rest", "confidence": 0.03}
  ],
  "action": "execute",
  "signal_quality": 0.95,
  "latency_ms": 87
}
```

### Get Intent History

Retrieve past intent predictions for user.

**Endpoint**: `GET /api/v1/intents/history`

**Headers**:
```
Authorization: Bearer <access_token>
```

**Query Parameters**:
- `limit` (optional, default: 100): Number of records to return

**Response** (200 OK):
```json
[
  {
    "id": "uuid",
    "predicted_intent": "navigate",
    "confidence": 0.92,
    "action_taken": "executed",
    "was_correct": true,
    "timestamp": "2024-02-08T12:30:45Z"
  },
  ...
]
```

### Submit Intent Feedback

Provide feedback on intent prediction accuracy.

**Endpoint**: `POST /api/v1/intents/feedback/{intent_log_id}`

**Headers**:
```
Authorization: Bearer <access_token>
```

**Query Parameters**:
- `was_correct` (required): Boolean
- `actual_intent` (optional): Correct intent if prediction was wrong

**Response** (200 OK):
```json
{
  "status": "success",
  "message": "Feedback recorded"
}
```

---

## Calibration

### Start Calibration

Begin a new calibration session.

**Endpoint**: `POST /api/v1/calibration/start`

**Headers**:
```
Authorization: Bearer <access_token>
```

**Response** (200 OK):
```json
{
  "calibration_id": "uuid",
  "status": "started",
  "message": "Please complete the calibration exercises"
}
```

### Submit Calibration Data

Submit training data for personalized model.

**Endpoint**: `POST /api/v1/calibration/{calibration_id}/submit`

**Headers**:
```
Authorization: Bearer <access_token>
```

**Request**:
```json
{
  "training_data": [
    {
      "eeg_data": [[ch1...], [ch2...], ..., [ch8...]],
      "intent": "rest",
      "timestamp": "2024-02-08T12:30:45Z"
    },
    ...
  ],
  "intents": ["rest", "call", "navigate", "translate", "search", "dismiss"]
}
```

**Response** (200 OK):
```json
{
  "status": "submitted",
  "message": "Calibration data saved successfully"
}
```

### Get Calibration Status

Check calibration progress and model readiness.

**Endpoint**: `GET /api/v1/calibration/status/{calibration_id}`

**Headers**:
```
Authorization: Bearer <access_token>
```

**Response** (200 OK):
```json
{
  "calibration_id": "uuid",
  "status": "ready",
  "accuracy": 0.87,
  "num_samples": 120,
  "model_ready": true
}
```

---

## Analytics

### Get Analytics Overview

Retrieve analytics summary for time range.

**Endpoint**: `GET /api/v1/analytics/overview`

**Headers**:
```
Authorization: Bearer <access_token>
```

**Query Parameters**:
- `range` (optional, default: "7d"): "7d", "30d", or "90d"

**Response** (200 OK):
```json
{
  "avg_accuracy": 0.87,
  "total_intents": 524,
  "calibration_count": 3,
  "accuracy_over_time": [
    {"date": "2024-02-01", "accuracy": 0.78},
    {"date": "2024-02-02", "accuracy": 0.82},
    ...
  ],
  "intent_distribution": [
    {"intent": "rest", "count": 125},
    {"intent": "call", "count": 98},
    ...
  ],
  "daily_sessions": [
    {"date": "2024-02-01", "sessions": 8},
    {"date": "2024-02-02", "sessions": 10},
    ...
  ]
}
```

### Get Recent Sessions

Retrieve recent EEG sessions.

**Endpoint**: `GET /api/v1/analytics/sessions/recent`

**Headers**:
```
Authorization: Bearer <access_token>
```

**Query Parameters**:
- `limit` (optional, default: 10): Number of sessions to return

**Response** (200 OK):
```json
[
  {
    "id": "uuid",
    "date": "2024-02-08T12:30:45Z",
    "duration": 45,
    "intent_count": 128,
    "quality": 0.95,
    "accuracy": 0.92
  },
  ...
]
```

---

## WebSocket

### EEG Real-time Streaming

Establish WebSocket connection for real-time EEG processing.

**Endpoint**: `WS /ws/eeg/{user_id}`

**Authentication**: Include access token in URL or headers

**Client → Server** (send every sample or chunk):
```json
{
  "type": "eeg_data",
  "user_id": "uuid",
  "session_id": "uuid",
  "timestamp": "2024-02-08T12:30:45.123Z",
  "data": [
    [s1, s2, s3, ..., s250],  // Channel 1 (250 samples @ 250Hz = 1s)
    [s1, s2, s3, ..., s250],  // Channel 2
    ...
    [s1, s2, s3, ..., s250]   // Channel 8
  ],
  "sample_rate": 250
}
```

**Server → Client** (response with prediction):
```json
{
  "type": "intent_prediction",
  "predicted_intent": "call",
  "confidence": 0.92,
  "all_predictions": [
    {"intent": "call", "confidence": 0.92},
    {"intent": "navigate", "confidence": 0.05},
    {"intent": "rest", "confidence": 0.03}
  ],
  "action": "execute",
  "signal_quality": 0.95,
  "latency_ms": 45,
  "timestamp": "2024-02-08T12:30:45.168Z"
}
```

**JavaScript Example**:
```javascript
// Connect
const ws = new WebSocket(`ws://localhost:8000/ws/eeg/${userId}?token=${accessToken}`);

ws.onmessage = (event) => {
  const prediction = JSON.parse(event.data);
  console.log(`Intent: ${prediction.predicted_intent} (${(prediction.confidence * 100).toFixed(1)}%)`);
};

// Send EEG data
const eegChunk = {
  type: "eeg_data",
  user_id: userId,
  session_id: sessionId,
  timestamp: new Date().toISOString(),
  data: eeg8x250,
  sample_rate: 250
};

ws.send(JSON.stringify(eegChunk));
```

---

## Error Responses

All error responses follow this format:

```json
{
  "detail": "Error message describing what went wrong"
}
```

**Common Status Codes**:
- `400 Bad Request`: Invalid request format
- `401 Unauthorized`: Missing or invalid authentication
- `403 Forbidden`: User not authorized for resource
- `404 Not Found`: Resource doesn't exist
- `429 Too Many Requests`: Rate limit exceeded
- `500 Internal Server Error`: Server error

---

## Rate Limiting

API endpoints are rate limited:
- **Auth endpoints**: 100 requests/minute per IP
- **Data endpoints**: 1000 requests/minute per IP
- **WebSocket**: Unlimited (connection-based)

Response includes rate limit headers:
```
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1707396645
```

---

## Pagination

Endpoints returning lists support pagination:

**Query Parameters**:
- `limit`: Number of items (default: 100, max: 1000)
- `offset`: Number of items to skip (default: 0)

```
GET /api/v1/intents/history?limit=50&offset=100
```

---

## Date/Time Format

All timestamps are in ISO 8601 format:
```
2024-02-08T12:30:45.123Z
```

---

## API Versioning

The API uses URL-based versioning: `/api/v1/...`

Future versions will be accessible at `/api/v2/...`, etc.

Backward compatibility is maintained within major versions.

---

## Webhook Events (Future)

Events will be sent to configured webhooks:
- `intent.predicted`
- `session.created`
- `session.completed`
- `calibration.completed`
- `user.feedback.submitted`

---

## Testing

### cURL Examples

```bash
# Register
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@test.com","username":"testuser","password":"Pass123!","full_name":"Test"}'

# Login
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@test.com","password":"Pass123!"}'

# Get user
curl -H "Authorization: Bearer TOKEN" \
  http://localhost:8000/api/v1/users/me

# Start session
curl -X POST \
  -H "Authorization: Bearer TOKEN" \
  http://localhost:8000/api/v1/eeg/sessions/start

# Predict intent
curl -X POST http://localhost:8000/api/v1/intents/predict \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d @eeg_data.json
```

### Postman Collection

Import the collection from: `docs/postman_collection.json`

---

## SDK Integration

Python SDK example:

```python
from neurovision_sdk import NeuroVisionClient

client = NeuroVisionClient('http://localhost:8000', api_key='your_token')

# Predict intent
result = client.predict_intent(eeg_data_8x250)
print(f"Intent: {result.predicted_intent} ({result.confidence:.2%})")

# Get analytics
analytics = client.get_analytics(range='7d')
print(f"Average accuracy: {analytics.avg_accuracy:.2%}")
```

---

For detailed examples and more information, refer to the interactive API documentation at `/api/docs`.
