# Player Achievements REST API - Quick Start Guide

## Prerequisites
- Java 17+
- Maven 3.6+
- MongoDB (local or remote)

## Quick Setup

### 1. Start MongoDB
**Windows:**
```powershell
# If installed as service
Start-Service MongoDB

# Or run manually
"C:\Program Files\MongoDB\Server\7.0\bin\mongod.exe"
```

**Linux/Mac:**
```bash
brew services start mongodb-community
# or
mongod
```

### 2. Build & Run
```bash
# Navigate to project directory
cd esercizio_260302

# Build the project
mvn clean install

# Run the application
mvn spring-boot:run
```

The application will start on `http://localhost:8080`

## Testing the API

### Using cURL

**1. Get all achievements:**
```bash
curl http://localhost:8080/api/v1/achievements
```

**2. Create an achievement:**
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

**3. Get specific achievement (replace ID):**
```bash
curl http://localhost:8080/api/v1/achievements/660c8a3f4c5d8e9f7g1h2i3j
```

**4. Update achievement:**
```bash
curl -X PUT http://localhost:8080/api/v1/achievements/660c8a3f4c5d8e9f7g1h2i3j \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Updated Name",
    "description": "Updated description",
    "points": 150,
    "icon": "updated-icon.png"
  }'
```

**5. Delete achievement:**
```bash
curl -X DELETE http://localhost:8080/api/v1/achievements/660c8a3f4c5d8e9f7g1h2i3j
```

**6. Search achievements:**
```bash
curl "http://localhost:8080/api/v1/achievements/search?name=Victory"
```

**7. Filter by points:**
```bash
curl "http://localhost:8080/api/v1/achievements/filter/points?minPoints=50&maxPoints=200"
```

### Using Postman

1. Import the `Postman-Collection.json` file into Postman
2. Set the variable `{{achievementId}}` with an actual achievement ID
3. Execute the requests

## Project Structure

```
esercizio_260302/
├── pom.xml                          # Maven configuration
├── README.md                        # Full project documentation
├── QUICKSTART.md                    # This file
├── Postman-Collection.json          # Postman API collection
└── src/
    └── main/
        ├── java/com/achievements/
        │   ├── AchievementsApplication.java
        │   ├── config/
        │   │   ├── MongoConfig.java
        │   │   └── DataInitializer.java
        │   ├── controller/
        │   │   └── AchievementController.java
        │   ├── service/
        │   │   └── AchievementService.java
        │   ├── repository/
        │   │   └── AchievementRepository.java
        │   ├── model/
        │   │   └── Achievement.java
        │   └── exception/
        │       ├── GlobalExceptionHandler.java
        │       ├── AchievementNotFoundException.java
        │       ├── AchievementAlreadyExistsException.java
        │       └── ErrorResponse.java
        └── resources/
            └── application.properties
```

## API Endpoints Summary

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/achievements` | Get all achievements |
| GET | `/api/v1/achievements/{id}` | Get achievement by ID |
| POST | `/api/v1/achievements` | Create new achievement |
| PUT | `/api/v1/achievements/{id}` | Update achievement |
| DELETE | `/api/v1/achievements/{id}` | Delete achievement |
| GET | `/api/v1/achievements/search?name=` | Search by name |
| GET | `/api/v1/achievements/filter/points?minPoints=&maxPoints=` | Filter by points |

## Sample Achievement JSON

```json
{
  "name": "First Victory",
  "description": "Win your first match against any opponent",
  "points": 100,
  "icon": "trophy-gold.png"
}
```

## Validation Rules

- **name**: Required, 2-100 characters
- **description**: Required, 10-500 characters
- **points**: Required, 0-1000 (non-negative)
- **icon**: Required, 2-255 characters

## Troubleshooting

### MongoDB Connection Error
- Verify MongoDB is running: `mongo --version`
- Check connection string in `application.properties`
- Default: `mongodb://localhost:27017/achievements_db`

### Port Already in Use
- Change port in `application.properties`: `server.port=8081`

### Build Issues
- Clear Maven cache: `mvn clean`
- Ensure Java 17+: `java -version`

## Features

✅ RESTful API with full CRUD operations
✅ NoSQL MongoDB integration
✅ Input validation with error messages
✅ Exception handling with meaningful responses
✅ Search and filter capabilities
✅ Sample data initialization
✅ Comprehensive logging
✅ Timestamps for creation/update tracking

## Next Steps

1. Customize MongoDB connection in `application.properties`
2. Modify sample data in `DataInitializer.java`
3. Add more validation rules as needed
4. Implement authentication/authorization
5. Add API documentation (Swagger)
6. Deploy to production
