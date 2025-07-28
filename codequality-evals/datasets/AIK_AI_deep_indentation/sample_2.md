# Deep Indentation - Acceptable Depth

## Description
Tests code that stays within acceptable nesting depth (≤4 levels) and should NOT trigger.

## Supported Languages
- python
- javascript
- java

## Old Code
```python
def simple():
    pass
```

## New Code
```python
def handle_user_registration(user_data, config):
    """Real-world user registration with acceptable nesting depth"""
    
    # Level 1: Main validation
    if user_data and user_data.get('email'):
        
        # Level 2: Email validation  
        if '@' in user_data['email']:
            
            # Level 3: Password requirements
            if len(user_data.get('password', '')) >= 8:
                
                # Level 4: Final checks - this is still acceptable
                if not self.user_exists(user_data['email']):
                    return self.create_user(user_data)
                else:
                    return {'error': 'User already exists'}
            else:
                return {'error': 'Password too short'}
        else:
            return {'error': 'Invalid email'}
    else:
        return {'error': 'Missing required data'}
    
    # Alternative flow with acceptable nesting
    try:                                    # Level 1
        with open(config.user_file) as f:   # Level 2  
            for line in f:                  # Level 3
                if line.startswith('#'):    # Level 4 - still acceptable
                    continue
                return process_line(line)
    except FileNotFoundError:
        return {'error': 'Config file not found'}
```

## Notes
This example maintains exactly 4 levels of nesting depth, which should be acceptable and NOT trigger the rule.