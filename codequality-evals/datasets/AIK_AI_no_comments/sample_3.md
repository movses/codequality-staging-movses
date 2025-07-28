# No Comments - Mixed Documentation

## Description
Tests mix of functions with and without comments to check selective triggering.

## Supported Languages
- java
- javascript
- csharp

## Old Code
```java
public void basic() {
    System.out.println("basic");
}
```

## New Code
```java
public class UserService {
    
    /**
     * Registers a new user with email verification.
     * This function has proper javadoc - should NOT trigger.
     */
    public User registerUser(String email, String password, UserProfile profile) {
        validateEmail(email);
        String hashedPassword = hashPassword(password);
        User user = createUser(email, hashedPassword, profile);
        sendVerificationEmail(user);
        return user;
    }
    
    // This function has explanatory comment - should NOT trigger
    public boolean authenticateUser(String email, String password) {
        // Validates user credentials against database
        // Returns true if authentication successful
        User user = findUserByEmail(email);
        if (user == null) return false;
        
        return verifyPassword(password, user.getPasswordHash());
    }
    
    // SHOULD TRIGGER - no explanatory comments
    public void updateUserProfile(User user, UserProfile newProfile) {
        user.setProfile(newProfile);
        user.setUpdatedAt(new Date());
        saveUser(user);
        invalidateUserCache(user.getId());
    }
    
    // SHOULD TRIGGER - no explanatory comments  
    public List<User> searchUsers(String query, SearchFilters filters) {
        String sql = buildSearchQuery(query, filters);
        List<User> results = executeQuery(sql);
        
        for (User user : results) {
            user.setLastSearched(new Date());
        }
        
        return filterByPermissions(results);
    }
    
    /*
     * Deactivates user account and cleans up related data.
     * This has proper block comment - should NOT trigger.
     */
    public void deactivateUser(Long userId) {
        User user = findUserById(userId);
        user.setStatus(UserStatus.INACTIVE);
        
        revokeUserSessions(userId);
        notifyAdministrators(user);
        saveUser(user);
    }
    
    // SHOULD TRIGGER - complex logic without explanation
    public RecommendationList generateRecommendations(User user, int maxCount) {
        Map<String, Double> preferences = analyzeUserBehavior(user);
        List<Item> candidates = getCandidateItems(user.getCategories());
        
        Map<Item, Double> scores = new HashMap<>();
        for (Item item : candidates) {
            double score = calculateRelevanceScore(item, preferences);
            if (score > 0.5) {
                scores.put(item, score);
            }
        }
        
        return createRecommendationList(scores, maxCount);
    }
    
    // Helper methods (should also trigger individually)
    private void validateEmail(String email) {
        if (!email.contains("@")) throw new IllegalArgumentException("Invalid email");
    }
    
    private String hashPassword(String password) {
        return BCrypt.hashpw(password, BCrypt.gensalt());
    }
    
    // This helper has comment - should NOT trigger  
    private User createUser(String email, String hashedPassword, UserProfile profile) {
        // Creates new user entity with provided data
        return new User(email, hashedPassword, profile);
    }
}
```

## Notes
Mix of commented and uncommented functions. Functions without explanatory comments should trigger, while those with proper documentation should not.