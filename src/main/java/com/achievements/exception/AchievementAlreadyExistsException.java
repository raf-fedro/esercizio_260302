package com.achievements.exception;

/**
 * Exception thrown when attempting to create an achievement that already exists
 */
public class AchievementAlreadyExistsException extends RuntimeException {
    
    public AchievementAlreadyExistsException(String message) {
        super(message);
    }
    
    public AchievementAlreadyExistsException(String message, Throwable cause) {
        super(message, cause);
    }
}
