# Docker & Docker Compose Guide

## 🐳 Complete Docker Setup

This project includes Docker configurations for both **Spring Boot** and **FastAPI** implementations with MongoDB.

## 📋 Prerequisites

- Docker Desktop installed ([Download here](https://www.docker.com/products/docker-desktop))
- Docker Compose (included with Docker Desktop)
- Git (optional, for cloning)

## 🚀 Quick Start with Docker

### Option 1: Run Everything (Spring Boot + FastAPI + MongoDB)

```bash
# Navigate to project root
cd esercizio_260302

# Start all services
docker-compose up

# Wait for all services to be healthy
```

All services are now running:
- **Spring Boot API**: http://localhost:8080/api/v1/achievements
- **FastAPI API**: http://localhost:8000/api/v1/docs
- **MongoDB**: localhost:27017
- **Mongo Express UI**: http://localhost:8081

### Option 2: Run Only Spring Boot

```bash
# Stop existing services (if any)
docker-compose down

# Run specific service only
docker-compose up springboot_api mongodb
```

### Option 3: Run Only FastAPI

```bash
docker-compose up fastapi_api mongodb
```

## 🏗️ Docker Architecture

```
┌─────────────────────────────────────────┐
│     Docker Compose Network              │
├─────────────────────┬───────────────────┤
│   Spring Boot       │   FastAPI         │
│   Port 8080         │   Port 8000       │
│   (8080:8080)       │   (8000:8000)     │
└──────────┬──────────┴────────┬──────────┘
           │                   │
           └───────┬───────────┘
                   │
            ┌──────▼──────┐
            │  MongoDB    │
            │  Port 27017 │
            │  Discovery: │
            │  mongodb:   │
            │  27017      │
            └─────────────┘
```

## 📊 Service Details

### MongoDB Service
```yaml
- Image: mongo:7.0-latest
- Username: admin
- Password: password
- Port: 27017
- Database: achievements_db
- Data Persistence: mongodb_data volume
```

### Spring Boot Service
```yaml
- Port: 8080
- Depends on: MongoDB
- Health Check: /actuator/health
- Environment: Docker network DNS resolution
- Build: Multi-stage for smaller images
```

### FastAPI Service
```yaml
- Port: 8000
- Depends on: MongoDB
- Documentation: /api/v1/docs
- Health Check: /health endpoint
```

### Mongo Express (Optional Admin UI)
```yaml
- Port: 8081
- Access: http://localhost:8081
- No authentication enabled
- View/manage MongoDB data visually
```

## 🔧 Common Docker Commands

### Start Services
```bash
# Start in foreground (see logs)
docker-compose up

# Start in background
docker-compose up -d

# Start specific service
docker-compose up springboot_api
```

### Stop Services
```bash
# Stop all services (keep volumes)
docker-compose stop

# Remove all services and networks
docker-compose down

# Remove everything including volumes
docker-compose down -v
```

### View Logs
```bash
# All services
docker-compose logs

# Follow logs (live)
docker-compose logs -f

# Specific service
docker-compose logs springboot_api
docker-compose logs fastapi_api
docker-compose logs mongodb

# Last 100 lines
docker-compose logs --tail=100
```

### Check Status
```bash
# View running containers
docker-compose ps

# View logs with live updates
docker-compose logs -f

# Inspect service
docker-compose exec springboot_api curl http://localhost:8080/health
```

## 🛠️ Build Images

### Build Specific Service
```bash
# Build Spring Boot image
docker-compose build springboot_api

# Build FastAPI image
docker-compose build fastapi_api

# Build all images
docker-compose build
```

### Manual Docker Build
```bash
# Build Spring Boot image directly
docker build -t achievements-springboot:1.0 .

# Build FastAPI image directly
docker build -t achievements-fastapi:1.0 ./fastapi_achievements

# Run container manually
docker run -p 8080:8080 \
  -e SPRING_DATA_MONGODB_URI=mongodb://admin:password@mongodb:27017/achievements_db \
  achievements-springboot:1.0
```

## 📝 Environment Variables

### Spring Boot
```env
SPRING_DATA_MONGODB_URI=mongodb://admin:password@mongodb:27017/achievements_db
SPRING_DATA_MONGODB_DATABASE=achievements_db
JAVA_OPTS=-Xmx512m -Xms256m
```

### FastAPI
```env
MONGODB_URL=mongodb://admin:password@mongodb:27017
DATABASE_NAME=achievements_db
```

### MongoDB
```env
MONGO_INITDB_DATABASE=achievements_db
MONGO_INITDB_ROOT_USERNAME=admin
MONGO_INITDB_ROOT_PASSWORD=password
```

## 🔐 Security Notes

### Current Setup (Development)
- Weak credentials for development only
- All ports exposed
- No SSL/TLS

### For Production
1. Use strong credentials
- Store secrets in environment variables
- Use `.env` file (add to `.gitignore`)
- Implement SSL/TLS
- Use private networks
- Use Docker secrets management
- Implement API authentication

Example `.env` file:
```env
MONGO_ROOT_USERNAME=root
MONGO_ROOT_PASSWORD=your_secure_password_here
SPRING_MONGODB_URI=your_connection_string
```

## 📦 Volume Management

### Persistent Data
```bash
# View volumes
docker volume ls

# View volume details
docker volume inspect esercizio_260302_mongodb_data

# Backup MongoDB data
docker run --rm -v esercizio_260302_mongodb_data:/data \
  -v $(pwd):/backup \
  mongo:7.0 \
  mongodump --out /backup/dump

# Restore MongoDB data
docker run --rm -v esercizio_260302_mongodb_data:/data \
  -v $(pwd)/dump:/backup \
  mongo:7.0 \
  mongorestore /backup
```

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Find process using port
netstat -ano | findstr :8080  # Windows
lsof -i :8080                  # Mac/Linux

# Change ports in docker-compose.yml
# Example: 8080:8080 → 8090:8080
ports:
  - "8090:8080"
```

### MongoDB Connection Error
```bash
# Check MongoDB logs
docker-compose logs mongodb

# Verify MongoDB is running
docker-compose exec mongodb mongosh

# Test connection from Spring Boot
docker-compose exec springboot_api curl mongodb:27017
```

### Service Won't Start
```bash
# Check service logs
docker-compose logs springboot_api

# Rebuild image
docker-compose build --no-cache springboot_api

# Restart service
docker-compose restart springboot_api
```

### Health Check Failing
```bash
# Check health manually
docker-compose exec springboot_api curl http://localhost:8080/actuator/health

# View health check in docker events
docker-compose events

# Increase health check timeout in docker-compose.yml
healthcheck:
  timeout: 15s
  retries: 5
```

## 📊 Monitoring

### View Container Stats
```bash
# Real-time stats
docker stats

# Specific container
docker stats achievements_springboot_api
```

### View Events
```bash
docker-compose events
```

## 🚀 Production Deployment

### Scale Services
```bash
# Scale Java services to 3 replicas
docker-compose up --scale springboot_api=3

# Use load balancer like Nginx in front
```

### Docker Swarm
```bash
docker swarm init
docker stack deploy -c docker-compose.yml achievements
```

### Kubernetes
```bash
# Convert docker-compose to Kubernetes
kompose convert

# Deploy to Kubernetes
kubectl apply -f .
```

## 📚 Docker Best Practices Used

1. **Multi-Stage Builds** - Smaller Spring Boot image
2. **Health Checks** - Automatic service verification
3. **Named Volumes** - Persistent data storage
4. **Networks** - Isolated communication
5. **Dependency Ordering** - service startup order
6. **Environment Variables** - Configuration management
7. **Resource Limits** - JVM memory constraints
8. **Restart Policies** - Auto-recovery

## 🎯 Useful Scripts

### Check All Services Health
```bash
# Create script: check_health.sh
#!/bin/bash
echo "Spring Boot: $(docker-compose exec springboot_api curl -s http://localhost:8080/actuator/health)"
echo "FastAPI: $(docker-compose exec fastapi_api curl -s http://localhost:8000/health)"
```

### Reset Everything
```bash
# Create script: reset.sh
#!/bin/bash
docker-compose down -v
docker-compose up -d
docker-compose logs -f
```

## 📖 Further Reading

- [Docker Documentation](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)
- [Spring Boot Docker Guide](https://spring.io/guides/gs/spring-boot-docker/)
- [FastAPI Deployment](https://fastapi.tiangolo.com/deployment/)

## ✅ Quick Reference

| Command | Purpose |
|---------|---------|
| `docker-compose up` | Start all services |
| `docker-compose up -d` | Start in background |
| `docker-compose down` | Stop & remove services |
| `docker-compose logs -f` | View live logs |
| `docker-compose ps` | Show running containers |
| `docker-compose build` | Build images |
| `docker-compose exec SERVICE COMMAND` | Run command in service |

That's it! You now have a complete, containerized application ready for development, testing, or deployment! 🐳
