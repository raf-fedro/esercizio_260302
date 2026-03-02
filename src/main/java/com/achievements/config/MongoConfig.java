package com.achievements.config;

import org.springframework.context.annotation.Configuration;
import org.springframework.data.mongodb.repository.config.EnableMongoRepositories;

/**
 * MongoDB configuration class
 */
@Configuration
@EnableMongoRepositories(basePackages = "com.achievements.repository")
public class MongoConfig {
    // Configuration can be extended here if needed
}
