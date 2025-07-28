# Deep Indentation - Basic Violation

## Description
Tests basic violation of deep indentation rule (>4 levels of nesting).

## Supported Languages
- javascript
- python
- java
- csharp
- go

## Old Code
```javascript
function processData() {
  return {};
}
```

## New Code
```javascript
function processUserRequest(request) {
  if (request.isValid) {                    // Level 1
    if (request.user) {                     // Level 2
      if (request.user.permissions) {       // Level 3
        if (request.user.permissions.read) { // Level 4
          if (request.data) {               // Level 5 - SHOULD TRIGGER
            return request.data.process();
          }
        }
      }
    }
  }
  return null;
}
```

## Notes
Simple example of deep nesting exceeding 4 levels. The 5th level should trigger the rule.