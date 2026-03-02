# Spring Boot Stage - Build
FROM maven:3.9-eclipse-temurin-17 as builder

WORKDIR /app

# Copy pom.xml and download dependencies
COPY pom.xml .
RUN mvn dependency:go-offline

# Copy source and build
COPY src src/
RUN mvn clean package -DskipTests

# Runtime Stage
FROM eclipse-temurin:17-jdk-jammy

WORKDIR /app

# Copy JAR from builder stage
COPY --from=builder /app/target/player-achievements-api-1.0.0.jar app.jar

# Expose port
EXPOSE 8080

# Environment variables
ENV SPRING_DATA_MONGODB_URI=mongodb://mongodb:27017
ENV SPRING_DATA_MONGODB_DATABASE=achievements_db

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:8080/actuator/health || exit 1

# Run application
ENTRYPOINT ["java", "-jar", "app.jar"]
