package com.achievements.service;

import com.achievements.exception.AchievementAlreadyExistsException;
import com.achievements.exception.AchievementNotFoundException;
import com.achievements.model.Achievement;
import com.achievements.repository.AchievementRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;

import java.time.LocalDateTime;
import java.util.List;
import java.util.Optional;

/**
 * Service layer for achievement management
 */
@Service
@RequiredArgsConstructor
@Slf4j
public class AchievementService {
    
    private final AchievementRepository achievementRepository;
    
    /**
     * Get all achievements
     */
    public List<Achievement> getAllAchievements() {
        log.info("Fetching all achievements");
        return achievementRepository.findAll();
    }
    
    /**
     * Get achievement by ID
     */
    public Achievement getAchievementById(String id) {
        log.info("Fetching achievement with id: {}", id);
        return achievementRepository.findById(id)
            .orElseThrow(() -> new AchievementNotFoundException("Achievement not found with id: " + id));
    }
    
    /**
     * Create new achievement
     */
    public Achievement createAchievement(Achievement achievement) {
        log.info("Creating new achievement: {}", achievement.getName());
        
        // Check if achievement with same name already exists
        Optional<Achievement> existing = achievementRepository.findByName(achievement.getName());
        if (existing.isPresent()) {
            throw new AchievementAlreadyExistsException(
                "Achievement already exists with name: " + achievement.getName());
        }
        
        achievement.setCreatedAt(LocalDateTime.now());
        achievement.setUpdatedAt(LocalDateTime.now());
        
        Achievement saved = achievementRepository.save(achievement);
        log.info("Achievement created successfully with id: {}", saved.getId());
        return saved;
    }
    
    /**
     * Update achievement
     */
    public Achievement updateAchievement(String id, Achievement achievementDetails) {
        log.info("Updating achievement with id: {}", id);
        
        Achievement achievement = achievementRepository.findById(id)
            .orElseThrow(() -> new AchievementNotFoundException("Achievement not found with id: " + id));
        
        if (achievementDetails.getName() != null && !achievementDetails.getName().equals(achievement.getName())) {
            Optional<Achievement> existing = achievementRepository.findByName(achievementDetails.getName());
            if (existing.isPresent()) {
                throw new AchievementAlreadyExistsException(
                    "Achievement already exists with name: " + achievementDetails.getName());
            }
            achievement.setName(achievementDetails.getName());
        }
        
        if (achievementDetails.getDescription() != null) {
            achievement.setDescription(achievementDetails.getDescription());
        }
        
        if (achievementDetails.getPoints() != null) {
            achievement.setPoints(achievementDetails.getPoints());
        }
        
        if (achievementDetails.getIcon() != null) {
            achievement.setIcon(achievementDetails.getIcon());
        }
        
        achievement.setUpdatedAt(LocalDateTime.now());
        
        Achievement updated = achievementRepository.save(achievement);
        log.info("Achievement updated successfully with id: {}", id);
        return updated;
    }
    
    /**
     * Delete achievement
     */
    public void deleteAchievement(String id) {
        log.info("Deleting achievement with id: {}", id);
        
        Achievement achievement = achievementRepository.findById(id)
            .orElseThrow(() -> new AchievementNotFoundException("Achievement not found with id: " + id));
        
        achievementRepository.deleteById(id);
        log.info("Achievement deleted successfully with id: {}", id);
    }
    
    /**
     * Search achievements by name
     */
    public List<Achievement> searchByName(String name) {
        log.info("Searching for achievements with name pattern: {}", name);
        return achievementRepository.searchByName(name);
    }
    
    /**
     * Get achievements by points range
     */
    public List<Achievement> getAchievementsByPointsRange(Integer minPoints, Integer maxPoints) {
        log.info("Fetching achievements with points between {} and {}", minPoints, maxPoints);
        
        if (minPoints != null && maxPoints != null) {
            List<Achievement> minList = achievementRepository.findByPointsGreaterThanEqual(minPoints);
            return minList.stream()
                .filter(a -> a.getPoints() <= maxPoints)
                .toList();
        } else if (minPoints != null) {
            return achievementRepository.findByPointsGreaterThanEqual(minPoints);
        } else if (maxPoints != null) {
            return achievementRepository.findByPointsLessThanEqual(maxPoints);
        }
        
        return getAllAchievements();
    }
}
