# Readable Lines Length - Mixed Long and Short

## Description
Tests mixed content with some lines over 120 characters and others acceptable.

## Supported Languages
- python
- java
- typescript

## Old Code
```python
def process():
    return "ok"
```

## New Code
```python
class DatabaseConnectionManager:
    def __init__(self, host, port, database, username, password):
        # This line exceeds 120 characters - SHOULD TRIGGER
        self.connection_string = f"postgresql://{username}:{password}@{host}:{port}/{database}?sslmode=require&connect_timeout=30"
        self.pool_size = 10
        self.timeout = 30
    
    def create_connection_pool(self, min_connections=5, max_connections=20):
        """Creates a connection pool with specified parameters"""
        # This line is acceptable - under 120 chars
        pool_config = {
            'min_size': min_connections,
            'max_size': max_connections,
            'timeout': self.timeout
        }
        
        # Another long line that violates the rule - SHOULD TRIGGER  
        return create_pool(self.connection_string, min_size=min_connections, max_size=max_connections, timeout=self.timeout, retry_attempts=3)
    
    def execute_complex_query(self, table_name, conditions, joins, order_by):
        # Very long SQL query construction - SHOULD TRIGGER
        query = f"SELECT t1.*, t2.name, t2.description FROM {table_name} t1 LEFT JOIN related_table t2 ON t1.id = t2.foreign_id WHERE {conditions} ORDER BY {order_by} LIMIT 100"
        
        # Acceptable line length
        return self.execute(query)
    
    def execute(self, query):
        return []

def create_pool(connection_string, **kwargs):
    return None
```

## Notes
This example has 3 lines that exceed 120 characters mixed with acceptable lines. Each long line should trigger a separate finding.