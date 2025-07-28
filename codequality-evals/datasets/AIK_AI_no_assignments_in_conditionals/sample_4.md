# Assignment in conditional - Real World Bug

## Description
Complex real-world authentication scenario where assignment in conditional causes a security bug.

## Supported Languages
- javascript
- typescript
- java

## Old Code
```javascript
function authenticateUser(username, password) {
  return { authenticated: false };
}
```

## New Code
```javascript
class UserAuthenticationService {
  constructor() {
    this.sessionStore = new Map();
    this.maxAttempts = 3;
  }

  authenticateUser(username, password, rememberMe = false) {
    const user = this.findUserByUsername(username);
    
    // BUG: Assignment instead of comparison - SHOULD TRIGGER
    if (user.isActive = this.checkUserStatus(user)) {
      // This will always set user.isActive to the return value
      // and then evaluate as truthy, bypassing security checks
      
      const attempts = this.getFailedAttempts(username);
      
      // Another potential bug - SHOULD TRIGGER  
      if (attempts = this.resetAttempts(username)) {
        // This assigns and then evaluates, not what we intended
        return this.createSession(user, rememberMe);
      }
      
      // Nested loops with assignment bugs
      for (let permission of user.permissions) {
        // SHOULD TRIGGER - assignment in while condition
        while (permission.level = this.calculateLevel(permission)) {
          if (permission.level > 5) {
            return this.grantAdminAccess(user);
          }
          break; // Prevent infinite loop in this example
        }
      }
    }
    
    return { authenticated: false, reason: 'Invalid credentials' };
  }

  findUserByUsername(username) {
    return { 
      username, 
      isActive: true, 
      permissions: [{ level: 3 }] 
    };
  }

  checkUserStatus(user) {
    return user.username !== 'banned_user';
  }

  getFailedAttempts(username) {
    return 0;
  }

  resetAttempts(username) {
    return 0; // This should return void, causing the assignment bug
  }

  calculateLevel(permission) {
    return permission.level + 1;
  }

  createSession(user, rememberMe) {
    return { authenticated: true, sessionId: 'abc123' };
  }

  grantAdminAccess(user) {
    return { authenticated: true, admin: true };
  }
}
```

## Notes
Real-world security bug where assignment in conditionals can bypass authentication checks. The rule should catch multiple assignment operators (=) used instead of comparison operators (==, ===) in complex authentication flow.