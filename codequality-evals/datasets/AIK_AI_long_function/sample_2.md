# Long Function - Too Many Variables

## Description
Tests function that exceeds the rule limit due to too many unique local variables (>10).

## Supported Languages
- javascript
- python
- java
- csharp

## Old Code
```javascript
function simpleCalc() {
  return 5;
}
```

## New Code
```javascript
function calculateTaxBreakdown(income, deductions, state) {
  // 15+ unique local variables - SHOULD TRIGGER
  const federalRate = 0.22;
  const stateRate = getStateRate(state);
  const socialSecurityRate = 0.062;
  const medicareRate = 0.0145;
  const standardDeduction = 12950;
  const itemizedDeductions = deductions.total || 0;
  const actualDeduction = Math.max(standardDeduction, itemizedDeductions);
  const taxableIncome = Math.max(0, income - actualDeduction);
  const federalTax = taxableIncome * federalRate;
  const stateTax = taxableIncome * stateRate;
  const socialSecurityTax = Math.min(income * socialSecurityRate, 9932.40);
  const medicareTax = income * medicareRate;
  const totalTax = federalTax + stateTax + socialSecurityTax + medicareTax;
  const effectiveRate = totalTax / income;
  const takeHome = income - totalTax;
  const marginalRate = federalRate + stateRate;
  
  return {
    income,
    federalTax,
    stateTax,
    socialSecurityTax,
    medicareTax,
    totalTax,
    effectiveRate,
    takeHome,
    marginalRate
  };
}
```

## Notes
This function has 16 unique local variables, exceeding the 10-variable limit even though it's only about 25 lines.