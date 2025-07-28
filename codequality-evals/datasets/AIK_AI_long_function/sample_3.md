# Long Function - Acceptable Function

## Description
Tests function that stays within both limits (≤60 lines and ≤10 variables) and should NOT trigger.

## Supported Languages
- python
- javascript
- java

## Old Code
```python
def basic():
    return True
```

## New Code
```python
def process_user_signup(email, password, profile_data):
    """
    Handles user signup with proper validation and processing.
    This function stays within acceptable limits.
    """
    # Only 8 unique local variables - within limit
    validation_result = validate_email(email)
    if not validation_result.is_valid:
        return {'error': 'Invalid email format'}
    
    password_strength = check_password_strength(password)
    if password_strength < 3:
        return {'error': 'Password too weak'}
    
    existing_user = find_user_by_email(email)
    if existing_user:
        return {'error': 'User already exists'}
    
    hashed_password = hash_password(password)
    user_data = {
        'email': email,
        'password_hash': hashed_password,
        'profile': profile_data,
        'created_at': datetime.now(),
        'status': 'active'
    }
    
    new_user = create_user(user_data)
    welcome_email = send_welcome_email(email, new_user.name)
    
    # Function is about 35 lines with 8 variables - should NOT trigger
    return {
        'success': True,
        'user_id': new_user.id,
        'message': 'User created successfully'
    }

# Helper functions
def validate_email(email): pass
def check_password_strength(password): pass
def find_user_by_email(email): pass
def hash_password(password): pass
def create_user(data): pass
def send_welcome_email(email, name): pass
```

## Notes
This function has approximately 35 lines and 8 unique local variables, staying within both limits (≤60 lines and ≤10 variables).