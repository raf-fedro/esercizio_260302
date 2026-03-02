package com.achievements.repository;

import com.achievements.model.Achievement;
import org.springframework.data.mongodb.repository.MongoRepository;
import org.springframework.data.mongodb.repository.Query;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

/**
 * Repository interface for Achievement entity
 * Provides database access methods for achievements
 */
@Repository
public interface AchievementRepository extends MongoRepository<Achievement, String> {
    
    /**
     * Find achievement by name
     */
    Optional<Achievement> findByName(String name);
    
    /**
     * Find all achievements with points greater than or equal to specified value
     */
    List<Achievement> findByPointsGreaterThanEqual(Integer points);
    
    /**
     * Find all achievements with points less than or equal to specified value
     */
    List<Achievement> findByPointsLessThanEqual(Integer points);
    
    /**
     * Custom query to find achievements by name pattern (case-insensitive)
     */
    @Query("{ 'name': { $regex: ?0, $options: 'i' } }")
    List<Achievement> searchByName(String namePattern);
}
