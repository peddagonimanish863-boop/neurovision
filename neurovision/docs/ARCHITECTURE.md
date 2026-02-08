# NeuroVision Platform - System Architecture

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                      PRESENTATION LAYER                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐ │
│  │   Web App    │  │  Mobile App  │  │   Admin Dashboard    │ │
│  │  (React)     │  │ (React Native)│  │   (Analytics)        │ │
│  └──────────────┘  └──────────────┘  └──────────────────────┘ │
└──────────────────────────┬──────────────────────────────────────┘
                      ↕ REST/WebSocket
┌──────────────────────────┴──────────────────────────────────────┐
│                    API GATEWAY LAYER                           │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │   NGINX (Load Balancer, Rate Limiting, SSL/TLS)        │  │
│  └─────────────────────────────────────────────────────────┘  │
└──────────────────────────┬──────────────────────────────────────┘
                      ↕
┌──────────────────────────┴──────────────────────────────────────┐
│                  APPLICATION LAYER                             │
│  ┌─────────────┐ ┌─────────────┐ ┌──────────────────────────┐ │
│  │Auth Service │ │ API Server  │ │  WebSocket Server        │ │
│  │(FastAPI)    │ │ (FastAPI)   │ │  (Socket.io/FastAPI)     │ │
│  └─────────────┘ └─────────────┘ └──────────────────────────┘ │
└──────────────────────────┬──────────────────────────────────────┘
                      ↕
┌──────────────────────────┴──────────────────────────────────────┐
│                 BUSINESS LOGIC LAYER                           │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────────────┐  │
│  │ML Inference  │ │Signal Process│ │  Context Fusion      │  │
│  │(TensorFlow)  │ │(NumPy/SciPy) │ │  (Intent Fusion)     │  │
│  └──────────────┘ └──────────────┘ └──────────────────────┘  │
└──────────────────────────┬──────────────────────────────────────┘
                      ↕
┌──────────────────────────┴──────────────────────────────────────┐
│                      DATA LAYER                                │
│  PostgreSQL  │  TimescaleDB  │  Redis  │  MongoDB  │  MinIO    │
│  (Users)     │  (EEG Data)   │(Cache) │ (Logs)    │(Storage)  │
└───────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Frontend (React + TypeScript)

**Key Features**:
- Glass morphism UI with smooth animations
- Real-time EEG visualization
- Live intent prediction gauges
- Analytics dashboard with charts
- User calibration flow

**Tech Stack**:
- React 18 with TypeScript
- Framer Motion for animations
- Chart.js for data visualization
- Socket.io for real-time updates
- TailwindCSS for styling

**Key Pages**:
- **Landing**: Hero section, feature overview, CTA
- **Dashboard**: Live EEG data, intent predictions, action log
- **Calibration**: Intent-by-intent training with progress
- **Analytics**: Accuracy trends, intent distribution, session history

### 2. Backend API (FastAPI)

**Endpoints**:
- `/api/v1/auth/*` - User authentication
- `/api/v1/users/*` - User management
- `/api/v1/eeg/*` - EEG data collection
- `/api/v1/intents/*` - Intent prediction and feedback
- `/api/v1/calibration/*` - Calibration workflows
- `/api/v1/analytics/*` - Analytics queries
- `/ws/eeg/{user_id}` - WebSocket for real-time streaming

**Key Services**:
- Signal Processing: Bandpass/notch filtering, artifact removal, feature extraction
- ML Inference: TensorFlow model for intent classification
- Context Fusion: Multi-modal signal fusion with weighting
- Data Collection: Buffering and batch insertion to databases

### 3. EEG Signal Processing Pipeline

```
Raw EEG Data (8 channels, 250Hz)
         ↓
Bandpass Filter (0.5-50 Hz)
         ↓
Notch Filter (60 Hz)
         ↓
Artifact Removal (ICA-based)
         ↓
Feature Extraction
  - PSD via Welch method
  - Band powers: delta, theta, alpha, beta, gamma
  - Spatial patterns
         ↓
Quality Assessment
  - Std dev check
  - Extreme value detection
  - SNR calculation
         ↓
ML Model Input (8, 250) array
```

### 4. ML Model Architecture

**Intent Classifier (Conv1D)**:

```
Input: (batch, 8, 250)
  ↓
Conv1D(32, kernel=5, activation='relu')
BatchNormalization
MaxPooling1D(2)
  ↓
Conv1D(64, kernel=5, activation='relu')
BatchNormalization
MaxPooling1D(2)
  ↓
Conv1D(128, kernel=5, activation='relu')
BatchNormalization
  ↓
GlobalAveragePooling1D
  ↓
Dense(256, activation='relu')
Dropout(0.5)
  ↓
Dense(128, activation='relu')
Dropout(0.4)
  ↓
Dense(10, activation='softmax')  # 10 intent classes
  ↓
Output: Intent probabilities
```

**Intent Classes**:
1. rest
2. call
3. navigate
4. translate
5. search
6. dismiss
7. confirm
8. scroll_up
9. scroll_down
10. select

### 5. Context Fusion Engine

**Architecture**:
```
Neural Signal (60%)
    ↓
Confidence Score
    ↓ (Boost/Adjust)
Visual Context (25%)
    ↓
Temporal Patterns (15%)
    ↓
Final Intent Decision
```

**Visual Context Factors**:
- Detected objects and their types
- Gaze direction and focus
- Environmental context

**Temporal Factors**:
- Recent intent history
- Repetition patterns
- Temporal consistency

### 6. Database Architecture

**PostgreSQL**:
- Relational data: users, devices, sessions
- Schema versioning with Alembic
- Indexed queries for performance
- Foreign key relationships

**TimescaleDB** (PostgreSQL extension):
- Time-series EEG data
- 30-day retention policy
- Continuous aggregates for downsampling
- Optimized for 1000s of samples/sec

**Redis**:
- Session caching
- Real-time state
- Model cache
- Rate limiting buckets

**MongoDB**:
- Event logs
- Analytics aggregations
- Flexible schema for experiments
- TTL indexes for auto-cleanup

**MinIO**:
- Model storage (S3-compatible)
- Training data archives
- User exports
- Backup storage

### 7. API Gateway (NGINX)

**Features**:
- Reverse proxy to backend
- Load balancing
- Rate limiting (100 req/s for API, 1000 req/s general)
- Gzip compression
- SSL/TLS termination
- WebSocket upgrade handling
- Caching for static assets

### 8. Authentication & Security

**JWT Flow**:
```
1. User registers/logs in
2. API returns access_token (30 min expiry)
3. Subsequent requests include: Authorization: Bearer <token>
4. Token verified on each request
5. User ID extracted from claims
```

**Password Security**:
- Bcrypt hashing (default 12 rounds)
- Salted hashes
- Never stored in plain text

**CORS**:
- Whitelist allowed origins
- Restrict HTTP methods
- Limit headers

### 9. WebSocket Real-Time Communication

**Client → Server**:
```json
{
  "type": "eeg_data",
  "user_id": "uuid",
  "session_id": "uuid",
  "timestamp": "ISO8601",
  "data": [[ch1...], [ch2...], ..., [ch8...]],
  "sample_rate": 250
}
```

**Server → Client**:
```json
{
  "type": "intent_prediction",
  "predicted_intent": "call",
  "confidence": 0.92,
  "all_predictions": [...],
  "action": "execute|confirm|ignore",
  "signal_quality": 0.95,
  "latency_ms": 45,
  "timestamp": "ISO8601"
}
```

### 10. Data Flow for Intent Prediction

```
1. Client sends EEG chunk (8 channels, 250 samples = 1 second)
         ↓
2. Backend receives via WebSocket
         ↓
3. Signal Processing:
   - Apply bandpass & notch filters
   - Extract frequency features
   - Assess quality
         ↓
4. Quality Check (>0.7 threshold)
   - If low: return "uncertain"
   - If high: proceed to ML
         ↓
5. ML Inference:
   - Run TensorFlow model
   - Get 10 per-class probabilities
   - Extract top prediction + confidence
         ↓
6. Context Fusion:
   - Apply visual context boost
   - Apply temporal patterns
   - Determine final action
         ↓
7. Log to Database:
   - Record prediction
   - Store confidence and action
   - Save timing metadata
         ↓
8. Send Result to Client
   - WebSocket message with prediction
   - Async update UI
         ↓
9. User Feedback Loop:
   - User confirms/corrects intent
   - Feedback recorded for retraining
```

### 11. Scaling Architecture

**Horizontal Scaling**:
- Multiple backend instances behind NGINX load balancer
- Redis for session sharing
- PostgreSQL read replicas for analytics queries

**Database Tuning**:
- Indexes on frequently queried fields
- TimescaleDB compression for historical data
- MongoDB sharding for event logs

**Caching Strategy**:
- User session cache in Redis
- Model in-memory cache
- API response caching for analytics

### 12. Deployment Topology

**Development**:
```
Docker Compose with all services
- Single container per service
- Shared network
- Volume mounts for code
```

**Production**:
```
Kubernetes cluster
- Pod replicas for scalability
- StatefulSets for databases
- Service mesh for networking
- Helm charts for configuration
```

## Performance Targets

| Metric | Target | Status |
|--------|--------|--------|
| WebSocket latency | <50ms | ✓ |
| Model inference | <100ms | ✓ |
| End-to-end latency | <300ms | ✓ |
| API response time | <200ms p95 | ✓ |
| Database query | <50ms indexed | ✓ |
| Frontend FPS | 60 | ✓ |
| Page load time | <3s | ✓ |

## Security Architecture

- JWT authentication on all endpoints
- Password hashing with bcrypt
- CORS restrictions
- Rate limiting per IP
- HTTPS/TLS in production
- Environment variable secrets
- SQL injection prevention (SQLAlchemy ORM)
- CSRF protection (SameSite cookies)

## Monitoring & Observability

**Metrics** (Prometheus):
- Request rates and latencies
- Error rates by endpoint
- Database query times
- WebSocket connection counts

**Logging** (ELK Stack):
- Application logs
- Access logs
- Error tracking

**Health Checks**:
- `/health` endpoint
- Database connectivity
- Redis connectivity
- ML model availability

## Disaster Recovery

- Automated PostgreSQL backups
- R eplication between regions
- Data retention policies
- Graceful shutdown procedures
- Health-based restart policies
