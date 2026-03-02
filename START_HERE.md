START HERE 👇

# 🎯 Player Achievements REST API - Complete Project

This folder contains **THREE COMPLETE SOLUTIONS**:
1. ✅ **Spring Boot** REST API (Java)
2. ✅ **FastAPI** REST API (Python) with Automatic Documentation
3. ✅ **Docker & Docker Compose** for both

---

## 📖 Where to Start?

### For The Complete Overview
👉 Read [SETUP_COMPLETE.md](SETUP_COMPLETE.md) first!

### For Spring Boot (Java)
1. READ: [QUICKSTART.md](QUICKSTART.md) (5 minutes)
2. READ: [README.md](README.md) (full guide)
3. READ: [src/main/java/com/achievements/](src/main/java/com/achievements/)

### For FastAPI (Python) with Auto-Docs
1. cd `fastapi_achievements`
2. READ: [QUICKSTART.md](fastapi_achievements/QUICKSTART.md) (5 minutes)
3. READ: [README.md](fastapi_achievements/README.md) (full guide)
4. READ: [DOCUMENTATION.md](fastapi_achievements/DOCUMENTATION.md) (how auto-docs work)

### For Docker
1. READ: [DOCKER_GUIDE.md](DOCKER_GUIDE.md) (complete guide)
2. Run: `docker-compose up`
3. Open: `http://localhost:8000/api/v1/docs`

---

## 🚀 Quick Start (Pick One)

### Option 1: Run Spring Boot (Requires: Java 17+, MongoDB, Maven)
```bash
mvn clean install
mvn spring-boot:run

# Visit: http://localhost:8080/api/v1/achievements
```

### Option 2: Run FastAPI (Requires: Python 3.8+, MongoDB)
```bash
cd fastapi_achievements
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python init_data.py
python main.py

# Visit: http://localhost:8000/api/v1/docs (⭐ Auto-documentation!)
```

### Option 3: Run Docker (Requires: Docker Desktop) ⭐ EASIEST
```bash
docker-compose up

# Wait 30 seconds...
# Visit:
# - http://localhost:8080 (Spring Boot)
# - http://localhost:8000/api/v1/docs (FastAPI with docs)
# - http://localhost:8081 (Mongo Admin UI)
```

---

## 📂 Project Structure

```
esercizio_260302/
│
├── 📖 START_HERE.md (this file)
├── 📖 SETUP_COMPLETE.md (overview & features)
├── 📖 PROJECT_README.md (full project info)
├── 📖 DOCKER_GUIDE.md (Docker & Compose guide)
│
├── SPRING BOOT (Java)
│   ├── 📖 README.md
│   ├── 📖 QUICKSTART.md
│   ├── pom.xml
│   ├── Dockerfile
│   └── src/main/java/com/achievements/
│       ├── controller/ (REST endpoints)
│       ├── service/ (business logic)
│       ├── repository/ (MongoDB access)
│       ├── model/ (entities)
│       ├── exception/ (error handling)
│       └── config/ (setup)
│
├── FASTAPI (Python) ⭐ WITH AUTOMATIC DOCS!
│   ├── 📖 README.md
│   ├── 📖 QUICKSTART.md
│   ├── 📖 DOCUMENTATION.md
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── main.py (entry point)
│   ├── init_data.py (sample data)
│   └── app/
│       ├── main.py (FastAPI setup)
│       ├── config.py (settings)
│       ├── routes/ (endpoints → generates docs!)
│       ├── schemas/ (Pydantic → generates docs!)
│       ├── services/ (business logic)
│       ├── models/ (MongoDB)
│       └── database/ (connection)
│
└── DOCKER
    ├── docker-compose.yml (orchestration)
    └── Dockerfiles × 2 (Spring Boot + FastAPI)
```

---

## 🎯 What Each Implementation Has

### Spring Boot ✅
- Complete REST API
- Spring Boot framework
- Spring Data MongoDB
- Spring Validation
- Spring AOP exceptions
- Spring Actuator monitoring
- Maven build
- Multi-stage Dockerfile

### FastAPI ✅
- Complete REST API
- **⭐ Automatic Swagger UI** (http://localhost:8000/api/v1/docs)
- **⭐ Automatic ReDoc** (http://localhost:8000/api/v1/redoc)
- **⭐ Auto-generated OpenAPI schema**
- Pydantic validation
- Motor async MongoDB
- Async/await performance
- Uvicorn server
- Single-stage Dockerfile

### Docker Compose ✅
- Both APIs (Spring Boot + FastAPI)
- MongoDB database
- Mongo Express admin UI
- Health checks
- Auto-restart
- Data persistence
- Network isolation

---

## 🎓 API Features (Same on Both)

### CRUD Operations
```bash
GET    /api/v1/achievements              # Get all
GET    /api/v1/achievements/{id}         # Get one
POST   /api/v1/achievements              # Create
PUT    /api/v1/achievements/{id}         # Update
DELETE /api/v1/achievements/{id}         # Delete
```

### Search & Filter
```bash
GET /api/v1/achievements/search/by-name?name=Victory
GET /api/v1/achievements/filter/by-points?minPoints=50&maxPoints=200
```

### Health Check
```bash
GET /health (FastAPI)
GET /actuator/health (Spring Boot)
```

---

## 💻 Example Data

```json
{
  "name": "First Victory",
  "description": "Win your first match against any opponent",
  "points": 100,
  "icon": "trophy-gold.png"
}
```

**Validation**:
- name: 2-100 chars
- description: 10-500 chars
- points: 0-1000
- icon: 2-255 chars

---

## 🐳 Docker Quick Reference

```bash
# Start all services
docker-compose up

# Stop all services
docker-compose down

# View logs
docker-compose logs -f

# Check status
docker-compose ps

# Stop specific service
docker-compose stop springboot_api
```

---

## 📝 Quick Test Examples

### Using curl

```bash
# Create achievement
curl -X POST http://localhost:8080/api/v1/achievements \
  -H "Content-Type: application/json" \
  -d '{
    "name": "First Victory",
    "description": "Win your first match",
    "points": 100,
    "icon": "trophy.png"
  }'

# Get all
curl http://localhost:8080/api/v1/achievements

# Search
curl "http://localhost:8080/api/v1/achievements/search?name=Victory"
```

### Using FastAPI Swagger UI

1. Go to: `http://localhost:8000/api/v1/docs`
2. Click endpoint
3. Click "Try it out"
4. Enter data
5. Click "Execute"
6. See response!

---

## ⚡ Performance Features

### Spring Boot
- Connection pooling
- Hibernate caching
- Async request handling
- JVM optimization

### FastAPI
- **Async/await by default**
- Motor async MongoDB driver
- Super fast (FastAPI = 2nd fastest framework)
- Uvicorn ASGI server

---

## 🔧 Prerequisites

### All Options Need:
- Git (optional)
- Text editor (VS Code, IntelliJ, etc.)

### Spring Boot Needs:
- Java 17+
- Maven 3.6+
- MongoDB

### FastAPI Needs:
- Python 3.8+
- MongoDB

### Docker Needs:
- Docker Desktop

---

## 📚 Documentation Map

```
┌─────────────────────────────────────────────┐
│ SETUP_COMPLETE.md (Read This First!)        │
│ - What's included                            │
│ - Feature comparison                        │
│ - When to use which                         │
└─────────────────────────────────────────────┘
              ↓
    ┌─────────┴──────────┐
    ↓                    ↓
┌─────────────┐   ┌──────────────┐
│ Spring Boot │   │   FastAPI    │
├─────────────┤   ├──────────────┤
│ README.md   │   │ README.md    │
│ QUICKSTART  │   │ QUICKSTART   │
└─────────────┘   │ DOCUMENTATION│
                  └──────────────┘
                      ↓
                  ⭐ AUTO-DOCS!
┌─────────────────────────────────────────────┐
│ DOCKER_GUIDE.md (Docker & Compose Guide)    │
└─────────────────────────────────────────────┘
```

---

## ✅ Checklist

- [ ] Read SETUP_COMPLETE.md
- [ ] Choose implementation (Spring Boot or FastAPI)
- [ ] Install prerequisites
- [ ] Run the API
- [ ] Test endpoints
- [ ] Try Docker Compose
- [ ] Explore automatic documentation (FastAPI)
- [ ] Read source code
- [ ] Customize for your needs

---

## 🎯 Next Steps

### Learning
1. Read implementation code
2. Compare Spring Boot vs FastAPI
3. Understand MongoDB integration
4. Learn Docker concepts

### Development
1. Add authentication
2. Implement user profiles
3. Add achievement categories
4. Implement progress tracking
5. Add notifications

### Deployment
1. Push to GitHub
2. Upload image to Docker Hub
3. Deploy to Kubernetes
4. Set up CI/CD pipeline
5. Monitor in production

---

## 🆘 Stuck?

### Check These First
1. [SETUP_COMPLETE.md](SETUP_COMPLETE.md) - Overview
2. Implementation README (Spring Boot or FastAPI)
3. [DOCKER_GUIDE.md](DOCKER_GUIDE.md) - Docker help
4. Source code comments

### Common Issues
- MongoDB not running → Start MongoDB service
- Port in use → Change port or kill process
- Dependencies missing → Run `pip install` or `mvn install`
- Docker error → Run `docker system prune` and rebuild

---

## 🎉 Ready?

Pick your journey:

### 🔵 Spring Boot Journey
```bash
mvn clean install
mvn spring-boot:run
```

### 🐍 FastAPI Journey
```bash
cd fastapi_achievements
python -m venv venv
pip install -r requirements.txt
python main.py
```

### 🐳 Docker Journey
```bash
docker-compose up
```

---

**Happy Coding! 🚀**

Questions? Check the docs or explore the code!
