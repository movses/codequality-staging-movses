# Intentful Names - Edge Cases

## Description
Tests edge cases and boundary conditions for the intentful names rule.

## Supported Languages
- python
- javascript
- java

## Old Code
```python
def ok():
    pass
```

## New Code
```python
# Edge case: exactly 3 characters - should NOT trigger
def add(x, y):
    return x + y

def sub(a, b):
    return a - b

def max(numbers):
    return max(numbers)

def min(values):
    return min(values)

# SHOULD TRIGGER - generic verbs despite being longer
def handle_user_data(data):
    return process_data(data)

def process_order_info(order):
    return get_order_details(order)

def get_customer_by_id(customer_id):
    return database.find(customer_id)

def set_user_preferences(user_id, prefs):
    database.save(user_id, prefs)

# Mixed scenarios
class OrderProcessor:  # Good name - should NOT trigger
    
    def do(self, order):  # SHOULD TRIGGER - too short AND generic
        return self.handle(order)
    
    def handle(self, data):  # SHOULD TRIGGER - generic verb
        return self.process(data)
        
    def process(self, item):  # SHOULD TRIGGER - generic verb
        return item.transform()
    
    def validateOrderData(self, order):  # Good name - should NOT trigger
        return order.isValid()
    
    # Tricky case: specific "get" that might be acceptable
    def get(self, id):  # SHOULD TRIGGER - too short AND generic
        return self.retrieve(id)
    
    def retrieve(self, identifier):  # Good name - should NOT trigger
        return database.findById(identifier)

# Mathematical context where short names might be acceptable
def calculateQuadratic(a, b, c):  # Good name - should NOT trigger
    # In math context, a, b, c are conventional - but function name is good
    discriminant = b * b - 4 * a * c
    if discriminant < 0:
        return None
    
    x1 = (-b + math.sqrt(discriminant)) / (2 * a)
    x2 = (-b - math.sqrt(discriminant)) / (2 * a)
    return (x1, x2)

# Borderline cases
def log(message):  # Exactly 3 chars - should NOT trigger
    print(f"LOG: {message}")

def run():  # Exactly 3 chars - should NOT trigger (specific enough)
    start_application()

def app():  # Exactly 3 chars - should NOT trigger
    return create_application()

# These should still trigger despite context
def do_calculation():  # SHOULD TRIGGER - starts with "do"
    return 42

def get_data():  # SHOULD TRIGGER - starts with "get"  
    return []

def set_config():  # SHOULD TRIGGER - starts with "set"
    pass

def handle_request():  # SHOULD TRIGGER - starts with "handle"
    pass
```

## Notes
Tests boundary conditions: exactly 3-character names (should NOT trigger) vs generic verbs (should trigger). The rule should catch generic verbs regardless of additional words.