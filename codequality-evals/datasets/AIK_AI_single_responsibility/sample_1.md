# Single Responsibility - Violation

## Description
Tests class that violates single responsibility by mixing database, HTTP, and UI/logging concerns.

## Supported Languages
- java
- csharp
- javascript
- python

## Old Code
```java
public class SimpleService {
    public void doWork() {
        System.out.println("Working");
    }
}
```

## New Code
```java
// SHOULD TRIGGER - This class mixes DB, HTTP, and logging concerns
public class UserManagementService {
    
    // DATABASE concern methods
    public User findUserById(Long id) {
        // Database query logic
        return database.query("SELECT * FROM users WHERE id = ?", id);
    }
    
    public void saveUser(User user) {
        // Database save logic
        database.execute("INSERT INTO users (name, email) VALUES (?, ?)", 
                        user.getName(), user.getEmail());
    }
    
    public List<User> queryActiveUsers() {
        // Database query logic
        return database.queryList("SELECT * FROM users WHERE active = 1");
    }
    
    // HTTP concern methods
    public ResponseEntity<User> handleGetUser(HttpServletRequest request) {
        // HTTP request handling
        Long id = Long.parseLong(request.getParameter("id"));
        User user = findUserById(id);
        return ResponseEntity.ok(user);
    }
    
    public ResponseEntity<String> handlePostUser(HttpServletRequest request) {
        // HTTP request handling
        String name = request.getParameter("name");
        String email = request.getParameter("email");
        User user = new User(name, email);
        saveUser(user);
        return ResponseEntity.ok("User created");
    }
    
    public void handleUserRegistration(HttpServletRequest request, HttpServletResponse response) {
        // HTTP handling with response manipulation
        try {
            String userData = request.getParameter("data");
            User user = parseUserData(userData);
            saveUser(user);
            response.setStatus(200);
            response.getWriter().write("Success");
        } catch (Exception e) {
            response.setStatus(500);
            logError("Registration failed", e);
        }
    }
    
    // LOGGING/UI concern methods
    public void logUserActivity(String activity, User user) {
        // Logging logic
        logger.info("User {} performed: {}", user.getName(), activity);
    }
    
    public void logError(String message, Exception e) {
        // Error logging
        logger.error("Error: {} - {}", message, e.getMessage());
    }
    
    // EMAIL concern methods (4th concern area)
    public void sendWelcomeEmail(User user) {
        // Email sending logic
        emailService.send(user.getEmail(), "Welcome", "Welcome message");
    }
    
    public void sendPasswordResetEmail(String email) {
        // Email logic
        emailService.send(email, "Password Reset", "Reset your password");
    }
    
    // Helper methods
    private User parseUserData(String data) {
        // Parsing logic
        return new User();
    }
}

// Supporting classes
class User {
    private String name;
    private String email;
    
    public User() {}
    public User(String name, String email) {
        this.name = name;
        this.email = email;
    }
    
    public String getName() { return name; }
    public String getEmail() { return email; }
}

class ResponseEntity<T> {
    public static <T> ResponseEntity<T> ok(T body) {
        return new ResponseEntity<>();
    }
}

interface HttpServletRequest {
    String getParameter(String name);
}

interface HttpServletResponse {
    void setStatus(int status);
    java.io.PrintWriter getWriter() throws java.io.IOException;
}
```

## Notes
This class violates single responsibility by containing methods from multiple concern areas:
- DB: findUserById, saveUser, queryActiveUsers
- HTTP: handleGetUser, handlePostUser, handleUserRegistration  
- Logging: logUserActivity, logError
- Email: sendWelcomeEmail, sendPasswordResetEmail

The rule should trigger because it has methods from ≥3 distinct concern areas.