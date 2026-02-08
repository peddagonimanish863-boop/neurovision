# NeuroVision Quick Start Checklist

## ✅ Deployment Verification

Use this checklist to verify all components are working correctly.

### Infrastructure Setup
- [ ] Docker and Docker Compose installed
- [ ] `.env` file created with secure passwords
- [ ] Sufficient disk space (10GB+)
- [ ] Network connectivity available

### Services Running
- [ ] PostgreSQL (port 5432) - `docker-compose ps postgres`
- [ ] TimescaleDB (port 5433) - `docker-compose ps timescaledb`
- [ ] Redis (port 6379) - `docker-compose ps redis`
- [ ] MongoDB (port 27017) - `docker-compose ps mongodb`
- [ ] MinIO (port 9000/9001) - `docker-compose ps minio`
- [ ] Backend API (port 8000) - `docker-compose ps backend`
- [ ] Frontend (port 3000) - `docker-compose ps frontend`
- [ ] NGINX (port 80) - `docker-compose ps nginx`

### Database Initialization
- [ ] Database tables created
- [ ] Alembic migrations run
- [ ] Sample user created

### Application Access
- [ ] Frontend loads: http://localhost:3000
- [ ] API docs accessible: http://localhost:8000/api/docs
- [ ] Health check passes: http://localhost:8000/health

### Authentication
- [ ] User registration works
- [ ] User login works
- [ ] JWT token generation works
- [ ] Protected endpoints require token

### EEG Processing
- [ ] WebSocket connection established
- [ ] EEG data processing works
- [ ] Signal filtering applied
- [ ] Feature extraction working
- [ ] Quality assessment calculated

### ML Model
- [ ] Model loads successfully
- [ ] Inference <100ms
- [ ] Confidence scores reasonable
- [ ] All 10 intents supported

### Data Storage
- [ ] User data saved to PostgreSQL
- [ ] EEG data stored efficiently
- [ ] Redis caching working
- [ ] MongoDB events logged
- [ ] MinIO object storage accessible

### Analytics
- [ ] Dashboard loads data
- [ ] Charts render correctly
- [ ] Metrics calculate properly
- [ ] Export functionality works

### Performance
- [ ] API response time <200ms
- [ ] WebSocket latency <50ms
- [ ] Frontend animations smooth (60 FPS)
- [ ] Database queries <50ms
- [ ] Load testing passed (100 concurrent users)

### Security
- [ ] HTTPS enabled (production)
- [ ] Passwords hashed securely
- [ ] CORS properly configured
- [ ] Rate limiting working
- [ ] SQL injection prevention verified

### Error Handling
- [ ] 404 errors return proper messages
- [ ] 500 errors logged
- [ ] Validation errors descriptive
- [ ] WebSocket disconnect handled
- [ ] Database connection errors handled

### Monitoring
- [ ] Prometheus metrics collected
- [ ] Grafana dashboards display data
- [ ] Alert rules configured
- [ ] Health checks automated
- [ ] Logs aggregated

### Backup & Recovery
- [ ] Database backups scheduled
- [ ] Backup restoration tested
- [ ] Model checkpoints saved
- [ ] Configuration backed up

## First-Time Setup

1. **Clone Repository** (if needed)
   ```bash
   git clone https://github.com/yourusername/neurovision.git
   cd neurovision
   ```

2. **Configure Environment**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

3. **Start Services**
   ```bash
   cd infrastructure/docker
   docker-compose up -d
   ```

4. **Wait for Startup**
   ```bash
   docker-compose logs -f
   # Look for "Application startup complete"
   ```

5. **Initialize Database**
   ```bash
   # Open new terminal
   docker-compose exec backend python -m alembic upgrade head
   ```

6. **Access Platform**
   - Open browser: http://localhost:3000
   - Sign up with test account
   - Complete calibration
   - View analytics

## Development Setup

### Backend Development
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

### Frontend Development
```bash
cd frontend
npm install
npm run dev
```

### Testing
```bash
# Backend tests
cd backend
pytest tests/

# Frontend tests
cd frontend
npm test
```

## Production Deployment

### Pre-launch Checklist
- [ ] All tests passing
- [ ] Security review completed
- [ ] Performance benchmarks met
- [ ] Backup strategy implemented
- [ ] Monitoring configured
- [ ] Documentation updated
- [ ] Team training completed

### Deployment Steps
1. Build production images
2. Push to container registry
3. Update Kubernetes manifests
4. Deploy to production cluster
5. Run smoke tests
6. Monitor for errors
7. Gradual traffic shift

## Common Issues & Solutions

### Port Already in Use
```bash
lsof -i :8000
kill -9 <PID>
```

### Database Connection Failed
```bash
docker-compose exec postgres pg_isready
docker-compose logs postgres
```

### WebSocket Not Connecting
```bash
# Check CORS settings
# Verify WebSocket URL matches setup
# Check NGINX configuration
```

### Model Not Found
```bash
# Train new model
python ml-pipeline/scripts/train.py

# Or download pre-trained model
# Place in backend/models/
```

### Out of Memory
```bash
# Increase Docker memory limit
# Use database connection pooling
# Enable model quantization
```

## Performance Optimization

### Database
- Add indexes on frequently queried columns
- Use TimescaleDB compression for old data
- Configure connection pooling

### Application
- Enable model caching
- Use async/await throughout
- Batch database inserts

### Frontend
- Code splitting
- Image optimization
- Lazy loading components

### Infrastructure
- Use CDN for static assets
- Enable gzip compression
- Configure caching headers

## Monitoring & Debugging

### View Logs
```bash
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs postgres
```

### Database Query Analysis
```bash
docker-compose exec postgres psql -U neurovision neurovision
\dt  # List tables
\di  # List indexes
```

### Performance Profiling
```bash
# Backend profiling
python -m cProfile -o output.prof app/main.py

# Frontend profiling
npm run dev -- --open
# Use Chrome DevTools
```

## Scale Testing

### Load Testing
```bash
# Using locust
pip install locust
locust -f locustfile.py --host=http://localhost:8000
```

### Concurrent Users
Test with gradually increasing concurrent WebSocket connections

### Data Volume
Simulate 1M+ EEG samples per user per month

## Maintenance

### Regular Tasks
- [ ] Monitor disk usage
- [ ] Check log file sizes
- [ ] Verify backup completion
- [ ] Monitor error rates
- [ ] Review performance metrics
- [ ] Update dependencies
- [ ] Security patches applied

### Monthly
- [ ] Full system backup
- [ ] Disaster recovery drill
- [ ] Capacity planning review
- [ ] Security audit

### Quarterly
- [ ] Major version updates
- [ ] Architecture review
- [ ] Performance optimization
- [ ] User feedback analysis

## Success Metrics

1. **Availability**: 99.9% uptime
2. **Performance**: <300ms end-to-end latency
3. **Accuracy**: >85% intent classification
4. **User Satisfaction**: >4.5/5 rating
5. **System Health**: <1% error rate

---

**Last Updated**: February 8, 2024
**Status**: Complete & Production-Ready ✓
