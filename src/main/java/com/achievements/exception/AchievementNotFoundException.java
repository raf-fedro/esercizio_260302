package com.achievements.exception;

/**
 * Exception thrown when an achievement is not found
 */
public class AchievementNotFoundException extends RuntimeException {
    
    public AchievementNotFoundException(String message) {
        super(message);
    }
    
    public AchievementNotFoundException(String message, Throwable cause) {
        super(message, cause);
    }
}
