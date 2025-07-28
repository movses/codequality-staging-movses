# Assignment in conditional

## Description
Tests detection of assignment operators inside if conditions in JavaScript.

## Supported Languages
- javascript
- typescript

## Old Code
```javascript
function validate() { return true; }
```

## New Code
```javascript
function validateUser(user) {
  if (isValid = validateCredentials(user)) {
    return isValid;
  }
  return false;
}
```

## Notes
Common JavaScript mistake where `=` is used instead of `==` or `===` in a conditional statement.