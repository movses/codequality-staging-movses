# Intentful Names - Good Names

## Description
Tests functions and classes with good, intentful names that should NOT trigger.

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
// These should NOT trigger - good, descriptive names
function authenticateUser(credentials) {
  return validateCredentials(credentials);
}

function calculateMonthlyPayment(principal, interestRate, termInYears) {
  const monthlyRate = interestRate / 12;
  const numberOfPayments = termInYears * 12;
  return (principal * monthlyRate) / (1 - Math.pow(1 + monthlyRate, -numberOfPayments));
}

function validateEmailAddress(email) {
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return emailRegex.test(email);
}

function generatePasswordHash(plainTextPassword, saltRounds = 10) {
  return bcrypt.hashSync(plainTextPassword, saltRounds);
}

function transformDataToFormat(rawData, targetFormat) {
  return rawData.map(item => formatItem(item, targetFormat));
}

// Good class names - should NOT trigger
class UserAuthenticationService {
  constructor() {
    this.maxAttempts = 3;
  }
  
  validateUserCredentials(username, password) {
    return this.findUser(username) && this.verifyPassword(password);
  }
  
  findUser(username) {
    return database.users.find(user => user.username === username);
  }
  
  verifyPassword(password) {
    return password.length >= 8;
  }
}

class PaymentCalculator {
  computeLoanPayment(loanAmount, annualRate, years) {
    return calculateMonthlyPayment(loanAmount, annualRate, years);
  }
  
  estimateTaxAmount(income, taxRate) {
    return income * taxRate;
  }
}

class DatabaseConnectionManager {
  constructor(connectionString) {
    this.connectionString = connectionString;
  }
  
  establishConnection() {
    return new Connection(this.connectionString);
  }
  
  closeAllConnections() {
    return this.pool.closeAll();
  }
}

// Specific enough names - should NOT trigger
function retrieveUserPreferences(userId) {
  return database.preferences.findByUserId(userId);
}

function updateAccountBalance(accountId, newBalance) {
  return accounts.update(accountId, { balance: newBalance });
}

// Helper functions
function formatItem(item, format) { return item; }
function validateCredentials(creds) { return true; }
```

## Notes
All function and class names are descriptive and intentful. None should trigger the rule since they're either long enough (≥3 chars) or avoid generic verbs.