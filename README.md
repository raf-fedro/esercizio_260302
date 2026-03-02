# Player Achievements REST API

A complete REST API for managing player achievements using Spring Boot and MongoDB.

## Features

- **CRUD Operations**: Create, Read, Update, Delete achievements
- **Search Functionality**: Search achievements by name pattern
- **Filtering**: Filter achievements by points range
- **MongoDB Integration**: Uses NoSQL database for data persistence
- **Exception Handling**: Comprehensive error handling with custom exceptions
- **Validation**: Input validation for API requests
- **Logging**: Detailed logging for debugging and monitoring

## Technology Stack

- **Java 17**: Programming language
- **Spring Boot 3.1.5**: Framework
- **MongoDB**: NoSQL Database
- **Lombok**: Reduces boilerplate code
- **Maven**: Build tool

## Project Structure

```
src/main/java/com/achievements/
├── AchievementsApplication.java      # Main Spring Boot application
├── config/
│   └── MongoConfig.java              # MongoDB configuration
├── controller/
│   └── AchievementController.java    # REST API endpoints
├── service/
│   └── AchievementService.java       # Business logic layer
├── repository/
│   └── AchievementRepository.java    # Data access layer
├── model/
│   └── Achievement.java              # Achievement entity
└── exception/
    ├── AchievementNotFoundException.java
    ├── AchievementAlreadyExistsException.java
    ├── GlobalExceptionHandler.java
    └── ErrorResponse.java
```

## Achievement Entity

The Achievement entity contains the following fields:

- **id**: Unique identifier (MongoDB ObjectId)
- **name**: Achievement name (String)
- **description**: Achievement description (String)
- **points**: Points awarded for achievement (Integer)
- **icon**: Icon identifier/URL (String)
- **createdAt**: Creation timestamp (LocalDateTime)
- **updatedAt**: Last update timestamp (LocalDateTime)

## API Endpoints

### Get All Achievements
```
GET /api/v1/achievements
```
Returns all achievements in the database.

### Get Achievement by ID
```
GET /api/v1/achievements/{id}
```
Returns a specific achievement by ID.

### Create Achievement
```
POST /api/v1/achievements
Content-Type: application/json

{
  "name": "First Victory",
  "description": "Win your first match",
  "points": 100,
  "icon": "trophy.png"
}
```
Returns the created achievement with status 201.

### Update Achievement
```
PUT /api/v1/achievements/{id}
Content-Type: application/json

{
  "name": "Updated Name",
  "description": "Updated description",
  "points": 150,
  "icon": "updated-icon.png"
}
```
Returns the updated achievement.

### Delete Achievement
```
DELETE /api/v1/achievements/{id}
```
Returns 204 No Content on successful deletion.

### Search Achievements by Name
```
GET /api/v1/achievements/search?name=victory
```
Returns achievements matching the name pattern (case-insensitive).

### Filter Achievements by Points
```
GET /api/v1/achievements/filter/points?minPoints=50&maxPoints=200
GET /api/v1/achievements/filter/points?minPoints=100
GET /api/v1/achievements/filter/points?maxPoints=150
```
Returns achievements within the specified points range.

## Setup and Installation

### Prerequisites
- Java 17 or higher
- Maven 3.6+
- MongoDB 4.0+ (running locally or remote connection)

### Installation Steps

1. **Clone the repository**
   ```bash
   cd c:\Users\raffaele.castello\corso_modernswarch\esercizio_260302
   ```

2. **Install MongoDB**
   - Download from https://www.mongodb.com/try/download/community
   - Install and start MongoDB service
   - Default connection: mongodb://localhost:27017

3. **Build the project**
   ```bash
   mvn clean install
   ```

4. **Run the application**
   ```bash
   mvn spring-boot:run
   ```
   
   Or run the JAR directly:
   ```bash
   java -jar target/player-achievements-api-1.0.0.jar
   ```

5. **Access the API**
   - Base URL: http://localhost:8080/api/v1/achievements

## Configuration

Edit `src/main/resources/application.properties` to customize:

- Server port
- MongoDB connection URI
- Logging levels
- Jackson serialization options

## Example Usage with cURL

### Create an achievement
```bash
curl -X POST http://localhost:8080/api/v1/achievements \
  -H "Content-Type: application/json" \
  -d '{
    "name": "First Victory",
    "description": "Win your first match",
    "points": 100,
    "icon": "trophy.png"
  }'
```

### Get all achievements
```bash
curl http://localhost:8080/api/v1/achievements
```

### Search achievements
```bash
curl "http://localhost:8080/api/v1/achievements/search?name=victory"
```

### Filter by points
```bash
curl "http://localhost:8080/api/v1/achievements/filter/points?minPoints=50&maxPoints=200"
```

## Error Handling

The API provides comprehensive error responses:

### 404 Not Found
```json
{
  "timestamp": "2026-03-02T10:30:00",
  "status": 404,
  "error": "Achievement Not Found",
  "message": "Achievement not found with id: xyz",
  "path": "/api/v1/achievements/xyz"
}
```

### 409 Conflict
```json
{
  "timestamp": "2026-03-02T10:30:00",
  "status": 409,
  "error": "Achievement Already Exists",
  "message": "Achievement already exists with name: First Victory",
  "path": "/api/v1/achievements"
}
```

### 400 Bad Request
```json
{
  "timestamp": "2026-03-02T10:30:00",
  "status": 400,
  "error": "Validation Error",
  "message": "Invalid input fields",
  "path": "/api/v1/achievements",
  "validationErrors": {
    "name": "must not be blank",
    "points": "must not be null"
  }
}
```

## Logging

The application provides detailed logging:
- **INFO level**: Important events and request information
- **DEBUG level**: Detailed information for debugging (com.achievements package)

Check logs during execution to track API operations.

## Future Enhancements

- Add pagination for large result sets
- Implement caching for frequently accessed achievements
- Add API documentation with Swagger/OpenAPI
- Add authentication and authorization
- Implement batch operations
- Add achievement categories/badges
- Add audit trail for changes

## License

This project is provided as-is for educational purposes.
