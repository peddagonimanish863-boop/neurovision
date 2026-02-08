# Setup Guide - NeuroVision Platform

## Prerequisites

- Docker & Docker Compose (>= 20.10)
- Git
- 8GB RAM minimum (16GB recommended)
- 10GB disk space

## Step 1: Clone Repository

```bash
git clone https://github.com/yourusername/neurovision.git
cd neurovision
```

## Step 2: Configure Environment

```bash
cp .env.example .env
```

Edit `.env` file with secure passwords:
```env
POSTGRES_PASSWORD=your_secure_postgres_password
TIMESCALE_PASSWORD=your_secure_timescale_password
MONGO_PASSWORD=your_secure_mongo_password
MINIO_PASSWORD=your_secure_minio_password
SECRET_KEY=your_secret_key_generate_with_openssl
```

Generate secure keys:
```bash
openssl rand -hex 32  # For passwords
python -c "import secrets; print(secrets.token_urlsafe(32))"  # For SECRET_KEY
```

## Step 3: Start Services

```bash
cd infrastructure/docker
docker-compose up -d
```

Monitor startup:
```bash
docker-compose logs -f
```

## Step 4: Initialize Database

Wait for PostgreSQL to be ready (check logs), then:

```bash
docker-compose exec backend python -m alembic upgrade head
```

## Step 5: Access Platform

- **Frontend**: http://localhost:3000
- **API Documentation**: http://localhost:8000/api/docs
- **MinIO Console**: http://localhost:9001 (neurovision/password)
- **Monitoring**: http://localhost:3000/analytics

## Step 6: Create First User

Option 1: Via API
```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@neurovision.app",
    "username": "testuser",
    "password": "SecurePassword123!",
    "full_name": "Test User"
  }'
```

Option 2: Via Frontend
Navigate to registration page and complete signup

## Step 7: Generate Training Data

```bash
docker-compose exec backend python ml-pipeline/scripts/generate_synthetic_data.py
```

## Step 8: Train Initial Model

```bash
docker-compose exec backend python ml-pipeline/scripts/train.py
```

## Verification

Check all services are healthy:
```bash
docker-compose ps
```

All services should show `healthy` status.

Test API:
```bash
curl http://localhost:8000/health
```

Response should be:
```json
{
  "status": "healthy",
  "database": "connected",
  "ml_service": "ready"
}
```

## Troubleshooting

### Services won't start
```bash
# Check logs
docker-compose logs service_name

# Clean up and restart
docker-compose down -v
docker-compose up -d
```

### Database connection errors
```bash
# Ensure database is running
docker-compose logs postgres

# Check network connectivity
docker-compose exec backend ping postgres
```

### Port conflicts
```bash
# Check what's using the port
lsof -i :8000

# Either kill the process or change docker-compose port mappings
```

### WebSocket connection issues
```bash
# Verify CORS settings in backend/app/core/config.py
# Check frontend WebSocket URL matches your setup
# Ensure NGINX WebSocket configuration is loaded
```

## Development Workflow

### Local Backend Development
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

### Local Frontend Development
```bash
cd frontend
npm install
npm run dev
```

### Run Tests
```bash
cd backend
pytest

cd frontend
npm test
```

## Production Deployment

### Pre-deployment Checklist
- [ ] Set secure SECRET_KEY
- [ ] Update ALLOWED_ORIGINS in config
- [ ] Enable SSL/TLS certificates
- [ ] Configure production database backups
- [ ] Set up monitoring and alerting
- [ ] Configure logging aggregation
- [ ] Set resource limits on containers

### Deploy to Production
```bash
# Build images
docker build -t neurovision-backend:1.0.0 backend/
docker build -t neurovision-frontend:1.0.0 frontend/

# Push to registry
docker push your-registry/neurovision-backend:1.0.0
docker push your-registry/neurovision-frontend:1.0.0

# Deploy with production compose file
docker-compose -f infrastructure/docker/docker-compose.prod.yml up -d
```

### Kubernetes Deployment
See `infrastructure/kubernetes/` for manifests

```bash
kubectl apply -f infrastructure/kubernetes/
kubectl get pods
```

## Database Backups

### PostgreSQL Backup
```bash
docker-compose exec postgres pg_dump -U neurovision neurovision > backup.sql
```

### Restore
```bash
docker-compose exec -T postgres psql -U neurovision neurovision < backup.sql
```

### Set up Automated Backups
```bash
# Create backup script
#!/bin/bash
BACKUP_DIR="/backups"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
docker-compose exec postgres pg_dump -U neurovision neurovision > $BACKUP_DIR/backup_$TIMESTAMP.sql
```

## Monitoring

Access Grafana dashboards:
- http://localhost:3000/grafana
- Default credentials: admin/admin (change in production)

View Prometheus metrics:
- http://localhost:9090

## Next Steps

1. **Personalize**: Adjust colors, branding in frontend
2. **Integrate**: Connect real EEG hardware
3. **Train**: With real user data
4. **Scale**: Deploy to Kubernetes cluster
5. **Monitor**: Set up alerting and dashboards

## Support

For detailed help:
- Check [docs/ARCHITECTURE.md](../docs/ARCHITECTURE.md)
- Review API docs at http://localhost:8000/api/docs
- Check logs: `docker-compose logs -f service_name`
- Create GitHub issue with clear description
