# Intentful Names - Bad Names

## Description
Tests functions and classes with non-intentful names (too short or generic verbs).

## Supported Languages
- javascript
- python
- java
- csharp

## Old Code
```javascript
function ok() {
  return true;
}
```

## New Code
```javascript
// These should TRIGGER - too short (< 3 characters)
function a() {
  return "short name";
}

function do() {
  return "generic verb";
}

class X {
  constructor() {
    this.data = [];
  }
}

// These should TRIGGER - generic verbs
function handle(data) {
  return data.process();
}

function process(input) {
  return input.transform();
}

function get(id) {
  return database.find(id);
}

function set(key, value) {
  storage.save(key, value);
}

// Real-world example with bad naming
class UserManager {
  // SHOULD TRIGGER - generic "do"
  do(user) {
    return this.handle(user);
  }
  
  // SHOULD TRIGGER - generic "handle"  
  handle(userData) {
    const result = this.process(userData);
    return this.get(result.id);
  }
  
  // SHOULD TRIGGER - generic "process"
  process(data) {
    return {
      id: data.id,
      processed: true
    };
  }
  
  // SHOULD TRIGGER - too short "get"
  get(id) {
    return database.findById(id);
  }
  
  // SHOULD TRIGGER - too short "set"  
  set(user) {
    return database.save(user);
  }
}

// Bad class names
class A {  // SHOULD TRIGGER - too short
  constructor() {}
}

class DataHandler {  // SHOULD NOT TRIGGER - specific enough
  handleUserRegistration() {  // SHOULD TRIGGER - generic "handle"
    return true;
  }
}
```

## Notes
Functions and classes with names shorter than 3 characters or using generic verbs (handle, do, process, get, set) should trigger. The rule should catch both length and generic verb issues.