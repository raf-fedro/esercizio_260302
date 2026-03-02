package com.achievements.model;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;
import org.springframework.data.annotation.Id;
import org.springframework.data.mongodb.core.mapping.Document;

import jakarta.validation.constraints.*;
import java.time.LocalDateTime;

/**
 * Achievement entity representing player achievements
 */
@Document(collection = "achievements")
@Data
@NoArgsConstructor
@AllArgsConstructor
public class Achievement {
    
    @Id
    private String id;
    
    @NotBlank(message = "Achievement name is required")
    @Size(min = 2, max = 100, message = "Name must be between 2 and 100 characters")
    private String name;
    
    @NotBlank(message = "Achievement description is required")
    @Size(min = 10, max = 500, message = "Description must be between 10 and 500 characters")
    private String description;
    
    @NotNull(message = "Points is required")
    @PositiveOrZero(message = "Points must be zero or positive")
    @Max(value = 1000, message = "Points must not exceed 1000")
    private Integer points;
    
    @NotBlank(message = "Icon is required")
    @Size(min = 2, max = 255, message = "Icon must be between 2 and 255 characters")
    private String icon;
    
    private LocalDateTime createdAt;
    
    private LocalDateTime updatedAt;
    
    /**
     * Constructor for creating achievement with basic fields
     */
    public Achievement(String name, String description, Integer points, String icon) {
        this.name = name;
        this.description = description;
        this.points = points;
        this.icon = icon;
        this.createdAt = LocalDateTime.now();
        this.updatedAt = LocalDateTime.now();
    }
}
