# No Comments - Functions With Proper Comments

## Description
Tests functions that have proper explanatory comments and should NOT trigger.

## Supported Languages
- python
- javascript
- java
- csharp

## Old Code
```python
def simple():
    pass
```

## New Code
```python
def calculate_compound_interest(principal, rate, time, compounding_frequency):
    """
    Calculates compound interest using the standard formula.
    
    Args:
        principal: Initial investment amount
        rate: Annual interest rate (as decimal)
        time: Time period in years
        compounding_frequency: Number of times interest compounds per year
    
    Returns:
        Dict containing final amount, interest earned, and effective rate
    """
    if principal <= 0 or rate < 0 or time < 0 or compounding_frequency <= 0:
        raise ValueError("Invalid input parameters")
    
    amount = principal * (1 + rate / compounding_frequency) ** (compounding_frequency * time)
    interest = amount - principal
    
    return {
        'final_amount': amount,
        'interest_earned': interest,
        'effective_rate': (amount / principal - 1) / time
    }

# This function has comments immediately before - should NOT trigger
def process_user_login(username, password):
    # Validates user credentials and creates session
    # Returns authentication result with session info
    user = authenticate_user(username, password)
    
    if user:
        session = create_session(user.id)
        return {'success': True, 'session_id': session.id}
    
    return {'success': False, 'error': 'Invalid credentials'}

class PaymentProcessor:
    def charge_credit_card(self, card_number, amount, currency='USD'):
        """
        Processes credit card payment through payment gateway.
        Handles validation, fraud detection, and transaction recording.
        """
        # Validate card number format
        if not self.validate_card_number(card_number):
            return {'error': 'Invalid card number'}
        
        # Check for fraud indicators
        fraud_score = self.calculate_fraud_score(card_number, amount)
        if fraud_score > 0.8:
            return {'error': 'Transaction flagged for review'}
        
        # Process the payment
        result = self.gateway.charge(card_number, amount, currency)
        return result
    
    def validate_card_number(self, card_number):
        # Luhn algorithm validation for card numbers
        return len(card_number) >= 13
    
    def calculate_fraud_score(self, card_number, amount):
        # Risk assessment based on transaction patterns
        return 0.1

# Helper functions
def authenticate_user(username, password): pass
def create_session(user_id): pass
```

## Notes
All functions have proper explanatory comments (docstrings, inline comments, or comments immediately before). Should NOT trigger the rule.