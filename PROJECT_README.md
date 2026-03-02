# Player Achievements REST API - Complete Project

## 📚 Overview

This project provides **complete implementations** of a Player Achievements Management API using both:
- ✅ **Spring Boot** with MongoDB
- ✅ **FastAPI** with MongoDB
- ✅ **Automatic Interactive Documentation**
- ✅ **Docker & Docker Compose** support
- ✅ **Full CRUD Operations**
- ✅ **Search & Filtering**

## 🎯 Features

### Core API Features
- ✅ Complete CRUD operations (Create, Read, Update, Delete)
- ✅ Search achievements by name (case-insensitive)
- ✅ Filter achievements by points range
- ✅ Input validation with constraints
- ✅ Comprehensive error handling
- ✅ Timestamps for creation/update tracking
- ✅ Sample data initialization

### Documentation
- ✅ **Swagger UI** (FastAPI) - Interactive testing
- ✅ **ReDoc** (FastAPI) - Beautiful documentation
- ✅ **OpenAPI Schema** - Standard format
- ✅ Auto-generated from code
- ✅ Try-it-out functionality

### Infrastructure
- ✅ **Docker** support
- ✅ **Docker Compose** with all services
- ✅ **MongoDB** NoSQL database
- ✅ **Mongo Express** admin UI
- ✅ Health checks
- ✅ Persistent volumes
- ✅ Network isolation

## 📁 Project Structure

```
esercizio_260302/
│
├── Spring Boot Implementation (Java)
│   ├── src/main/java/com/achievements/
│   │   ├── AchievementsApplication.java
│   │   ├── controller/     # REST endpoints
│   │   ├── service/        # Business logic
│   │   ├── repository/     # Data access
│   │   ├── model/          # Entity classes
│   │   ├── exception/      # Error handling
│   │   └── config/         # Configuration
│   ├── src/main/resources/
│   │   └── application.properties
│   ├── pom.xml             # Maven dependencies
│   └── Dockerfile
│
├── FastAPI Implementation (Python)
│   ├── fastapi_achievements/
│   │   ├── app/
│   │   │   ├── main.py              # FastAPI app
│   │   │   ├── config.py            # Settings
│   │   │   ├── models/              # MongoDB models
│   │   │   ├── schemas/             # Pydantic schemas
│   │   │   ├── database/            # DB connection
│   │   │   ├── services/            # Business logic
│   │   │   └── routes/              # Endpoints
│   │   ├── main.py          # Entry point
│   │   ├── init_data.py     # Sample data
│   │   ├── requirements.txt # Dependencies
│   │   ├── .env             # Configuration
│   │   ├── Dockerfile
│   │   ├── README.md
│   │   ├── QUICKSTART.md
│   │   └── DOCUMENTATION.md
│
├── Docker & Compose
│   ├── Dockerfile           # Spring Boot image
│   ├── docker-compose.yml   # All services
│   └── DOCKER_GUIDE.md
│
└── Documentation
    ├── README.md            # This file
    ├── QUICKSTART.md        # 5-minute setup
    └── docs/                # Additional docs
```

## 🚀 Quick Start Options

### Option 1: Spring Boot (Local)

```bash
# Prerequisites: Java 17+, Maven 3.6+, MongoDB running

# Build
mvn clean install

# Run
mvn spring-boot:run

# Access API
curl http://localhost:8080/api/v1/achievements
```

### Option 2: FastAPI (Local)

```bash
# Prerequisites: Python 3.8+, MongoDB running

cd fastapi_achievements
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python init_data.py
python main.py

# Access documentation
# Swagger: http://localhost:8000/api/v1/docs
# ReDoc: http://localhost:8000/api/v1/redoc
```

### Option 3: Docker (Everything)

```bash
# Prerequisites: Docker Desktop

# Run all services (Spring Boot + FastAPI + MongoDB)
docker-compose up

# Access services
# Spring Boot: http://localhost:8080
# FastAPI: http://localhost:8000/api/v1/docs
# MongoDB Admin: http://localhost:8081
```

## 🌐 API Endpoints

### Available on Both Implementations

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/achievements` | Get all achievements |
| GET | `/api/v1/achievements/{id}` | Get by ID |
| POST | `/api/v1/achievements` | Create new |
| PUT | `/api/v1/achievements/{id}` | Update |
| DELETE | `/api/v1/achievements/{id}` | Delete |
| GET | `/api/v1/achievements/search?name=` | Search by name |
| GET | `/api/v1/achievements/filter/points?min=&max=` | Filter by points |

## 📊 Achievement Schema

```json
{
  "id": "achievement_001",
  "name": "First Victory",
  "description": "Win your first match against any opponent",
  "points": 100,
  "icon": "trophy-gold.png",
  "created_at": "2026-03-02T10:30:00",
  "updated_at": "2026-03-02T10:30:00"
}
```

### Field Validation
- **name**: Required, 2-100 characters
- **description**: Required, 10-500 characters
- **points**: Required, 0-1000 (non-negative)
- **icon**: Required, 2-255 characters

## 🐳 Docker Usage

### Start Everything
```bash
docker-compose up -d
```

### Access Services
- **Spring Boot API**: http://localhost:8080/api/v1/achievements
- **FastAPI Docs**: http://localhost:8000/api/v1/docs
- **MongoDB Admin**: http://localhost:8081

### Check Status
```bash
docker-compose ps
docker-compose logs -f
```

### Stop Everything
```bash
docker-compose down
```

See [DOCKER_GUIDE.md](DOCKER_GUIDE.md) for complete Docker documentation.

## 📖 Documentation

- [Spring Boot README](README.md)
- [Spring Boot Quick Start](QUICKSTART.md)
- [FastAPI README](fastapi_achievements/README.md)
- [FastAPI Quick Start](fastapi_achievements/QUICKSTART.md)
- [FastAPI Auto-Documentation](fastapi_achievements/DOCUMENTATION.md)
- [Docker & Docker Compose Guide](DOCKER_GUIDE.md)

## 🔧 Technology Stack

### Spring Boot Implementation
- **Framework**: Spring Boot 3.1.5
- **Language**: Java 17
- **Database**: MongoDB
- **Build**: Maven
- **API Documentation**: Springdoc OpenAPI

### FastAPI Implementation
- **Framework**: FastAPI 0.104.1
- **Language**: Python 3.11
- **Database**: MongoDB (Motor async driver)
- **Documentation**: Swagger UI + ReDoc
- **Server**: Uvicorn

### Infrastructure
- **Containerization**: Docker
- **Orchestration**: Docker Compose
- **Database**: MongoDB 7.0
- **Admin UI**: Mongo Express

## 🎓 Examples

### Create Achievement (cURL)
```bash
curl -X POST http://localhost:8080/api/v1/achievements \
  -H "Content-Type: application/json" \
  -d '{
    "name": "First Victory",
    "description": "Win your first match against any opponent",
    "points": 100,
    "icon": "trophy-gold.png"
  }'
```

### Search Achievements
```bash
curl http://localhost:8080/api/v1/achievements/search?name=victory
```

### Filter by Points
```bash
curl "http://localhost:8080/api/v1/achievements/filter/points?minPoints=50&maxPoints=200"
```

## 🔐 Security Considerations

### Development
- Default MongoDB credentials enabled
- All ports exposed
- Debug mode on

### Production
- Use strong credentials
- Restrict port access
- Enable authentication
- Use SSL/TLS
- Run behind reverse proxy
- Enable security headers
- Use environment variables for secrets

## 📝 Environment Configuration

### Spring Boot (.env or application.properties)
```properties
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=achievements_db
```

### FastAPI (.env)
```env
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=achievements_db
APP_DEBUG=False
```

## 🧪 Testing

### Manual Testing
```bash
# Spring Boot
mvn test

# FastAPI
pytest
```

### Using Swagger UI (FastAPI)
1. Go to http://localhost:8000/api/v1/docs
2. Click endpoint
3. Click "Try it out"
4. Enter data and execute

## 🎯 Next Steps

1. **Explore Documentation**
   - Visit automatic docs endpoints
   - Test API endpoints
   - Review code examples

2. **Customize**
   - Add authentication
   - Modify validation rules
   - Add new fields/endpoints

3. **Deploy**
   - Use Docker Compose for local
   - Push to Docker Hub
   - Deploy to Kubernetes/Cloud

4. **Extend**
   - Add user management
   - Implement player profiles
   - Add achievement categories
   - Implement progress tracking

## 📞 Support

### Common Issues

**MongoDB Connection Error**
- Verify MongoDB is running
- Check connection string
- Check credentials

**Port Already in Use**
- Change port in configuration
- Kill existing process
- Use different container

**Docker Build Fails**
- Clear Docker cache: `docker system prune`
- Rebuild: `docker-compose build --no-cache`

## 📄 License

This project is provided as-is for educational purposes.

## 🤝 Contributing

Feel free to extend this project:
- Add new features
- Improve documentation
- Report issues
- Submit improvements

## 📚 Resources

- [Spring Boot Documentation](https://spring.io/projects/spring-boot)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [MongoDB Documentation](https://docs.mongodb.com/)
- [Docker Documentation](https://docs.docker.com/)
- [OpenAPI Specification](https://spec.openapis.org/)

---

**Ready to start?** Choose your path:
- 🔵 [Spring Boot Quick Start](QUICKSTART.md)
- 🐍 [FastAPI Quick Start](fastapi_achievements/QUICKSTART.md)
- 🐳 [Docker Quick Start](DOCKER_GUIDE.md)

Happy coding! 🚀
