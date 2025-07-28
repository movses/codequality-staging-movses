# No Comments - Missing Comments

## Description
Tests functions without explanatory comments that should trigger the rule.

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
    if principal <= 0 or rate < 0 or time < 0 or compounding_frequency <= 0:
        raise ValueError("Invalid input parameters")
    
    amount = principal * (1 + rate / compounding_frequency) ** (compounding_frequency * time)
    interest = amount - principal
    
    adjustment_factor = 1 + (rate * 0.1) if compounding_frequency > 12 else 1
    final_amount = amount * adjustment_factor
    
    return {
        'principal': principal,
        'final_amount': final_amount,
        'total_interest': interest,
        'effective_rate': (final_amount / principal - 1) / time
    }

def process_user_authentication(username, password, session_data):
    user_record = database.find_user(username)
    
    if not user_record:
        return False
        
    password_hash = hash_password(password, user_record.salt)
    
    if password_hash != user_record.password_hash:
        increment_failed_attempts(username)
        return False
        
    if user_record.failed_attempts >= 5:
        return False
        
    reset_failed_attempts(username)
    create_user_session(user_record.id, session_data)
    
    return True

class DataProcessor:
    def transform_dataset(self, raw_data, transformation_rules):
        processed_items = []
        
        for item in raw_data:
            if self.validate_item(item):
                transformed = self.apply_transformations(item, transformation_rules)
                processed_items.append(transformed)
        
        return self.finalize_dataset(processed_items)
    
    def validate_item(self, item):
        return item is not None and len(item) > 0
    
    def apply_transformations(self, item, rules):
        result = item.copy()
        for rule in rules:
            result = rule.apply(result)
        return result
    
    def finalize_dataset(self, items):
        return {'items': items, 'count': len(items), 'processed_at': datetime.now()}
```

## Notes
All these functions lack explanatory comments and should trigger the rule. Complex logic without documentation makes code hard to understand and maintain.