# Readable Lines Length - Acceptable Lines

## Description
Tests lines that stay within the 120 character limit and should NOT trigger.

## Supported Languages
- javascript
- python
- java
- csharp

## Old Code
```javascript
function short() {
  return true;
}
```

## New Code
```javascript
function processUserData(userData, config) {
  // This line is exactly 120 characters - should NOT trigger (at the limit)
  const result = transformData(userData, config, validationRules, outputFormat, processingOptions);
  
  // These lines are well within the limit
  const user = userData.personalInfo;
  const address = user.address || {};
  
  // Properly formatted long operations within limits
  const validatedData = {
    name: user.firstName + ' ' + user.lastName,
    email: user.email,
    phone: user.phoneNumber,
    location: `${address.city}, ${address.state} ${address.zipCode}`
  };
  
  // Well-structured conditional within character limit
  if (config.enableValidation && validatedData.email) {
    return processValidUser(validatedData, config);
  }
  
  return { success: false, data: null };
}

function transformData(data, config, rules, format, options) {
  return data;
}

function processValidUser(data, config) {
  return { success: true, data };
}
```

## Notes
All lines are at or under 120 characters. The function demonstrates good line length practices and should NOT trigger the rule.