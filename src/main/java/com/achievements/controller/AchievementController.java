package com.achievements.controller;

import com.achievements.model.Achievement;
import com.achievements.service.AchievementService;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/**
 * REST Controller for managing achievements
 */
@RestController
@RequestMapping("/api/v1/achievements")
@RequiredArgsConstructor
@Slf4j
public class AchievementController {
    
    private final AchievementService achievementService;
    
    /**
     * GET all achievements
     * @return List of all achievements
     */
    @GetMapping
    public ResponseEntity<List<Achievement>> getAllAchievements() {
        log.info("GET /api/v1/achievements - Retrieve all achievements");
        List<Achievement> achievements = achievementService.getAllAchievements();
        return ResponseEntity.ok(achievements);
    }
    
    /**
     * GET achievement by ID
     * @param id Achievement ID
     * @return Achievement with specified ID
     */
    @GetMapping("/{id}")
    public ResponseEntity<Achievement> getAchievementById(@PathVariable String id) {
        log.info("GET /api/v1/achievements/{} - Retrieve achievement by ID", id);
        Achievement achievement = achievementService.getAchievementById(id);
        return ResponseEntity.ok(achievement);
    }
    
    /**
     * POST - Create new achievement
     * @param achievement Achievement object to create
     * @return Created achievement with status 201
     */
    @PostMapping
    public ResponseEntity<Achievement> createAchievement(@Valid @RequestBody Achievement achievement) {
        log.info("POST /api/v1/achievements - Create new achievement: {}", achievement.getName());
        Achievement created = achievementService.createAchievement(achievement);
        return ResponseEntity.status(HttpStatus.CREATED).body(created);
    }
    
    /**
     * PUT - Update existing achievement
     * @param id Achievement ID
     * @param achievementDetails Achievement details to update
     * @return Updated achievement
     */
    @PutMapping("/{id}")
    public ResponseEntity<Achievement> updateAchievement(
            @PathVariable String id,
            @Valid @RequestBody Achievement achievementDetails) {
        log.info("PUT /api/v1/achievements/{} - Update achievement", id);
        Achievement updated = achievementService.updateAchievement(id, achievementDetails);
        return ResponseEntity.ok(updated);
    }
    
    /**
     * DELETE - Delete achievement
     * @param id Achievement ID
     * @return No content response
     */
    @DeleteMapping("/{id}")
    public ResponseEntity<Void> deleteAchievement(@PathVariable String id) {
        log.info("DELETE /api/v1/achievements/{} - Delete achievement", id);
        achievementService.deleteAchievement(id);
        return ResponseEntity.noContent().build();
    }
    
    /**
     * GET - Search achievements by name
     * @param name Name pattern to search
     * @return List of matching achievements
     */
    @GetMapping("/search")
    public ResponseEntity<List<Achievement>> searchByName(@RequestParam String name) {
        log.info("GET /api/v1/achievements/search - Search by name: {}", name);
        List<Achievement> achievements = achievementService.searchByName(name);
        return ResponseEntity.ok(achievements);
    }
    
    /**
     * GET - Filter achievements by points range
     * @param minPoints Minimum points (optional)
     * @param maxPoints Maximum points (optional)
     * @return List of achievements within the specified range
     */
    @GetMapping("/filter/points")
    public ResponseEntity<List<Achievement>> getByPointsRange(
            @RequestParam(required = false) Integer minPoints,
            @RequestParam(required = false) Integer maxPoints) {
        log.info("GET /api/v1/achievements/filter/points - Filter by points: min={}, max={}", minPoints, maxPoints);
        List<Achievement> achievements = achievementService.getAchievementsByPointsRange(minPoints, maxPoints);
        return ResponseEntity.ok(achievements);
    }
}
