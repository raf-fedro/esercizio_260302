package com.achievements.config;

import com.achievements.model.Achievement;
import com.achievements.repository.AchievementRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

import java.time.LocalDateTime;
import java.util.Arrays;

/**
 * Initial data loader for MongoDB
 * This bean loads sample achievements when the application starts
 */
@Configuration
@RequiredArgsConstructor
@Slf4j
public class DataInitializer {
    
    @Bean
    CommandLineRunner init(AchievementRepository achievementRepository) {
        return args -> {
            // Check if data already exists
            if (achievementRepository.count() > 0) {
                log.info("Database already contains data. Skipping initialization.");
                return;
            }
            
            log.info("Initializing database with sample achievements...");
            
            // Create sample achievements
            Achievement achievement1 = new Achievement(
                "First Victory",
                "Win your first match against any opponent",
                100,
                "trophy-gold.png"
            );
            
            Achievement achievement2 = new Achievement(
                "Speed Demon",
                "Complete a match in under 2 minutes",
                150,
                "lightning-bolt.png"
            );
            
            Achievement achievement3 = new Achievement(
                "Perfectionist",
                "Achieve a perfect score in any match",
                250,
                "star-perfect.png"
            );
            
            Achievement achievement4 = new Achievement(
                "Streak Master",
                "Win 5 consecutive matches",
                200,
                "fire-streak.png"
            );
            
            Achievement achievement5 = new Achievement(
                "Collection Enthusiast",
                "Unlock 10 different achievements",
                300,
                "medal-multiple.png"
            );
            
            // Save all achievements
            achievementRepository.saveAll(Arrays.asList(
                achievement1, achievement2, achievement3, achievement4, achievement5
            ));
            
            log.info("Sample data initialization completed. {} achievements created.",
                achievementRepository.count());
        };
    }
}
