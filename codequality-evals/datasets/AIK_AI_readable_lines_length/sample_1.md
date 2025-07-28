# Readable Lines Length - Long Lines

## Description
Tests lines that exceed 120 characters and should trigger the rule.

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
function processComplexUserData(userData, configurationOptions, validationRules, transformationPipeline, outputFormat) {
  // This line is exactly 121 characters long and should trigger the rule because it exceeds the 120 character limit set by the coding standards
  const transformedData = transformationPipeline.transform(userData, configurationOptions, validationRules, outputFormat);
  
  // Another long line that violates the rule - complex object destructuring and method chaining that makes code hard to read
  const { firstName, lastName, email, phoneNumber, address: { street, city, state, zipCode } } = userData.personalInfo || {};
  
  // This line with a complex ternary operator and multiple conditions exceeds 120 characters and reduces readability significantly
  const result = isValidUser(userData) ? processValidUser(userData, configurationOptions) : handleInvalidUser(userData, getDefaultConfig());
  
  return {
    success: true,
    data: transformedData,
    userInfo: { firstName, lastName, email, phoneNumber, address: { street, city, state, zipCode } },
    result: result
  };
}
```

## Notes
Multiple lines exceed 120 characters. Each long line should trigger a separate finding.