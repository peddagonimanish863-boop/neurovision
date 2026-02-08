# NeuroVision Platform
## Full-Stack BCI-AR-AI Integration Platform

A production-ready brain-computer interface platform combining real-time EEG processing, AI-powered intent classification, and augmented reality visualization.

### 🎯 Core Features

- **Real-time EEG Processing**: 250Hz sampling rate with <50ms latency
- **AI Intent Classification**: 10 intents with >85% accuracy using deep learning
- **Multi-Modal Context Fusion**: Combines neural, visual, and temporal signals
- **Live Analytics Dashboard**: Real-time performance tracking and insights
- **User Calibration System**: Personalized model training (20-30 trials per intent)
- **Production Infrastructure**: Docker, NGINX, multi-database architecture

### 🏗️ Architecture

```
┌─────────────────────────────────────────────────┐
│         PRESENTATION LAYER (React)              │
│  Landing | Dashboard | Calibration | Analytics │
└──────────────────┬──────────────────────────────┘
                   ↕ REST/WebSocket
┌──────────────────────────────────────────────────┐
│      API GATEWAY (NGINX)                         │
│  Load Balancing | Rate Limiting | SSL            │
└──────────────────┬───────────────────────────────┘
                   ↕
┌──────────────────────────────────────────────────┐
│    APPLICATION LAYER (FastAPI)                   │
│  Auth | EEG | Intents | Calibration | Analytics  │
└──────────────────┬───────────────────────────────┘
                   ↕
┌──────────────────────────────────────────────────┐
│      DATA LAYER                                  │
│  PostgreSQL | TimescaleDB | Redis | MongoDB      │
└──────────────────────────────────────────────────┘
```

### 📊 Tech Stack

**Frontend**: React 18, TypeScript, Framer Motion, Chart.js, TailwindCSS
**Backend**: FastAPI, Python 3.10, SQLAlchemy, Celery
**ML**: TensorFlow/Keras, NumPy, SciPy, Scikit-learn
**Databases**: PostgreSQL 15, TimescaleDB, Redis 7, MongoDB 6
**Infrastructure**: Docker, Docker Compose, NGINX, Prometheus, Grafana

### 🚀 Quick Start

#### Prerequisites
- Docker & Docker Compose
- Node.js 18+ (for local frontend development)
- Python 3.10+ (for local backend development)

#### Local Development

1. **Clone and setup**
   ```bash
   cd neurovision
   cp .env.example .env
   # Edit .env with your configuration
   ```

2. **Start all services**
   ```bash
   cd infrastructure/docker
   docker-compose up -d
   ```

3. **Access the platform**
   - Frontend: http://localhost:3000
   - API Docs: http://localhost:8000/api/docs
   - MinIO Console: http://localhost:9001

#### Database Setup

The database tables are automatically created on first run. To manually initialize:

```bash
# Run from backend directory
python -m alembic upgrade head
```

### 📁 Project Structure

```
neurovision/
├── frontend/          # React web application
│   ├── src/
│   │   ├── components/
│   │   │   ├── ui/             # Reusable components
│   │   │   ├── dashboard/      # Dashboard widgets
│   │   │   ├── landing/        # Landing page
│   │   │   └── calibration/    # Calibration flow
│   │   ├── pages/              # Page components
│   │   ├── hooks/              # Custom React hooks
│   │   ├── lib/                # Utilities
│   │   └── store/              # State management
│   └── package.json
│
├── backend/           # FastAPI backend
│   ├── app/
│   │   ├── api/v1/             # API endpoints
│   │   ├── core/               # Configuration & security
│   │   ├── models/             # SQLAlchemy models
│   │   ├── schemas/            # Pydantic schemas
│   │   ├── services/           # Business logic
│   │   ├── tasks/              # Background jobs
│   │   └── ml/                 # ML models
│   ├── alembic/                # Database migrations
│   ├── requirements.txt
│   └── Dockerfile
│
├── ml-pipeline/       # ML training pipeline
│   ├── scripts/
│   │   ├── generate_synthetic_data.py
│   │   └── train.py
│   ├── notebooks/              # Jupyter notebooks
│   └── data/
│
└── infrastructure/    # DevOps & Infrastructure
    ├── docker/
    │   ├── docker-compose.yml
    │   └── nginx.conf
    ├── kubernetes/
    └── monitoring/
```

### 🔗 API Endpoints

**Authentication**
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login user

**EEG Data**
- `POST /api/v1/eeg/sessions/start` - Start recording session
- `POST /api/v1/eeg/data` - Upload EEG data
- `GET /api/v1/eeg/sessions/{id}` - Get session details
- `WS /ws/eeg/{user_id}` - WebSocket for real-time streaming

**Intent Classification**
- `POST /api/v1/intents/predict` - Predict intent from EEG
- `GET /api/v1/intents/history` - Get prediction history
- `POST /api/v1/intents/feedback/{id}` - Submit feedback

**Calibration**
- `POST /api/v1/calibration/start` - Start calibration
- `POST /api/v1/calibration/{id}/submit` - Submit calibration data
- `GET /api/v1/calibration/status/{id}` - Get calibration status

**Analytics**
- `GET /api/v1/analytics/overview?range=7d` - Get analytics overview
- `GET /api/v1/analytics/sessions/recent` - Get recent sessions

### 🧠 ML Model Details

**Architecture**: 3-layer Conv1D with BatchNorm and Dropout
```
Input (8, 250)
  ↓
Conv1D(32, 5) + BatchNorm → MaxPool
  ↓
Conv1D(64, 5) + BatchNorm → MaxPool
  ↓
Conv1D(128, 5) + BatchNorm
  ↓
GlobalAveragePooling
  ↓
Dense(256) + Dropout(0.5)
  ↓
Dense(128) + Dropout(0.4)
  ↓
Dense(10, softmax)  # 10 intent classes
```

**Performance**
- Training accuracy: >90%
- Test accuracy: >85%
- Inference latency: <100ms
- Model size: ~2.5MB

### 📈 Training & Deployment

1. **Generate synthetic data**
   ```bash
   cd ml-pipeline
   python scripts/generate_synthetic_data.py
   ```

2. **Train model**
   ```bash
   python scripts/train.py
   ```

3. **Deploy to production**
   ```bash
   docker build -t neurovision-backend:latest backend/
   docker-compose -f infrastructure/docker/docker-compose.prod.yml up -d
   ```

### 🔐 Security

- JWT-based authentication
- Password hashing with bcrypt
- CORS middleware for API access
- Rate limiting with NGINX
- Environment variable configuration
- SSL/TLS ready (NGINX)

### 📊 Database Schemas

**PostgreSQL**: Users, Devices, Calibration Profiles, Sessions, Intent Logs, Feedback
**TimescaleDB**: Time-series EEG data with 30-day retention
**Redis**: Caching, session management
**MongoDB**: Event logs, analytics data

### 🐛 Troubleshooting

**Port already in use**
```bash
# Find process using port
lsof -i :8000
kill -9 <PID>
```

**Database connection errors**
```bash
# Check database is running
docker-compose ps

# View logs
docker-compose logs postgres
```

**WebSocket connection failed**
```bash
# Ensure WebSocket URL is correct
# Check CORS settings in backend
# Verify NGINX WebSocket configuration
```

### 📝 Development

**Frontend development**
```bash
cd frontend
npm install
npm run dev
```

**Backend development**
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

**Run tests**
```bash
cd backend
pytest tests/

cd frontend
npm test
```

### 📚 Documentation

- **API Documentation**: http://localhost:8000/api/docs (Swagger UI)
- **Architecture Docs**: See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
- **Setup Guide**: See [docs/SETUP.md](docs/SETUP.md)

### 🤝 Contributing

1. Create feature branch: `git checkout -b feature/amazing-feature`
2. Commit changes: `git commit -m 'Add amazing feature'`
3. Push to branch: `git push origin feature/amazing-feature`
4. Open Pull Request

### 📄 License

MIT License - see LICENSE file for details

### 📞 Support

For issues or questions:
1. Check existing issues on GitHub
2. Create detailed issue report with steps to reproduce
3. Include system information and error logs

---

**Made with ❤️ for the future of human-computer interaction**
