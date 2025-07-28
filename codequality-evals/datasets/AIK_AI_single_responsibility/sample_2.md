# Single Responsibility - Acceptable Class

## Description
Tests class that maintains single responsibility and should NOT trigger.

## Supported Languages
- java
- csharp
- python

## Old Code
```java
public class SimpleService {
    public void work() {}
}
```

## New Code
```java
// This class focuses only on USER MANAGEMENT - should NOT trigger
public class UserAccountManager {
    
    // All methods are related to user account operations
    public User createUserAccount(String email, String password) {
        validateUserData(email, password);
        User user = new User(email, hashPassword(password));
        return saveNewUser(user);
    }
    
    public User updateUserProfile(Long userId, UserProfile profile) {
        User user = findUserById(userId);
        user.updateProfile(profile);
        return saveUserChanges(user);
    }
    
    public boolean deactivateUserAccount(Long userId) {
        User user = findUserById(userId);
        user.setStatus(UserStatus.INACTIVE);
        user.setDeactivatedAt(new Date());
        return saveUserChanges(user) != null;
    }
    
    public User findUserById(Long id) {
        return userRepository.findById(id);
    }
    
    public List<User> findUsersByStatus(UserStatus status) {
        return userRepository.findByStatus(status);
    }
    
    public boolean validateUserCredentials(String email, String password) {
        User user = findUserByEmail(email);
        return user != null && verifyPassword(password, user.getPasswordHash());
    }
    
    public User findUserByEmail(String email) {
        return userRepository.findByEmail(email);
    }
    
    // Helper methods - still user-focused
    private void validateUserData(String email, String password) {
        if (email == null || !email.contains("@")) {
            throw new IllegalArgumentException("Invalid email");
        }
        if (password == null || password.length() < 8) {
            throw new IllegalArgumentException("Password too short");
        }
    }
    
    private String hashPassword(String password) {
        return BCrypt.hashpw(password, BCrypt.gensalt());
    }
    
    private boolean verifyPassword(String password, String hash) {
        return BCrypt.checkpw(password, hash);
    }
    
    private User saveNewUser(User user) {
        return userRepository.save(user);
    }
    
    private User saveUserChanges(User user) {
        return userRepository.update(user);
    }
}

// Another good example - focused on ORDER PROCESSING only
class OrderProcessor {
    
    public Order createOrder(OrderData orderData) {
        validateOrderData(orderData);
        Order order = buildOrderFromData(orderData);
        return saveOrder(order);
    }
    
    public Order updateOrderStatus(Long orderId, OrderStatus status) {
        Order order = findOrderById(orderId);
        order.setStatus(status);
        return saveOrder(order);
    }
    
    public List<Order> findOrdersByCustomer(Long customerId) {
        return orderRepository.findByCustomerId(customerId);
    }
    
    public boolean cancelOrder(Long orderId) {
        Order order = findOrderById(orderId);
        order.setStatus(OrderStatus.CANCELLED);
        return saveOrder(order) != null;
    }
    
    private Order findOrderById(Long id) {
        return orderRepository.findById(id);
    }
    
    private void validateOrderData(OrderData data) {
        if (data.getItems().isEmpty()) {
            throw new IllegalArgumentException("Order must have items");
        }
    }
    
    private Order buildOrderFromData(OrderData data) {
        return new Order(data.getCustomerId(), data.getItems());
    }
    
    private Order saveOrder(Order order) {
        return orderRepository.save(order);
    }
}
```

## Notes
Both classes maintain single responsibility - UserAccountManager focuses only on user operations, OrderProcessor only on order operations. Neither mixes concerns like database + HTTP + logging.