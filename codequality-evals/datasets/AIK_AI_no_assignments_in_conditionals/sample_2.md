# Assignment in conditional - False Positive Trap

## Description
Tests edge cases where assignment-like operators should NOT trigger the rule (legitimate comparisons and walrus operator).

## Supported Languages
- javascript
- python
- typescript

## Old Code
```javascript
function checkUser() {
  return true;
}
```

## New Code
```javascript
function validateUserAccess(user, permissions) {
  // These should NOT trigger - legitimate comparisons
  if (user.role == "admin" || user.level >= 5) {
    return true;
  }
  
  // This should NOT trigger - comparison operators
  if (permissions.read === true && permissions.write !== false) {
    return checkAccess(user);
  }
  
  // This should NOT trigger - compound comparison
  if (user.lastLogin <= new Date() && user.status != "suspended") {
    return grantAccess();
  }
  
  return false;
}
```

## Notes
Common false positive trap: assignment operators (=, :=) vs comparison operators (==, ===, !=, <=, >=). The rule should only flag actual assignments, not comparisons.