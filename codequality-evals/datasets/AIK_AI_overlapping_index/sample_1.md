# Overlapping Index - Redundant Indexes

## Description
Tests SQL CREATE INDEX statements where one index is a left-prefix of another (redundant).

## Supported Languages
- sql

## Old Code
```sql
CREATE TABLE users (
  id INT PRIMARY KEY,
  name VARCHAR(100)
);
```

## New Code
```sql
-- User activity tracking table with redundant indexes
CREATE TABLE user_activity (
    user_id INT NOT NULL,
    session_id VARCHAR(255) NOT NULL,
    activity_type VARCHAR(50) NOT NULL,
    timestamp DATETIME NOT NULL,
    ip_address VARCHAR(45),
    user_agent TEXT,
    status_code INT,
    response_time INT
);

-- These indexes demonstrate the redundancy problem:

-- SHOULD TRIGGER - this index is redundant
CREATE INDEX idx_user ON user_activity (user_id);

-- This composite index makes the above redundant (user_id is left-prefix)
CREATE INDEX idx_user_session ON user_activity (user_id, session_id);

-- SHOULD TRIGGER - this is also redundant  
CREATE INDEX idx_user_activity ON user_activity (user_id, activity_type);

-- This makes the above redundant (user_id, activity_type is left-prefix)
CREATE INDEX idx_user_activity_time ON user_activity (user_id, activity_type, timestamp);

-- Complex example with multiple redundancies
CREATE INDEX idx_session ON user_activity (session_id);  -- SHOULD TRIGGER
CREATE INDEX idx_session_time ON user_activity (session_id, timestamp);

-- Real-world performance optimization scenario
CREATE TABLE order_items (
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    created_at DATETIME NOT NULL
);

-- SHOULD TRIGGER - redundant single column index
CREATE INDEX idx_order ON order_items (order_id);

-- This composite index includes order_id as prefix
CREATE INDEX idx_order_product ON order_items (order_id, product_id);

-- SHOULD TRIGGER - this is redundant too
CREATE INDEX idx_order_product_qty ON order_items (order_id, product_id, quantity);  

-- This comprehensive index makes the above redundant
CREATE INDEX idx_order_comprehensive ON order_items (order_id, product_id, quantity, price);

-- These should NOT trigger - different leading columns
CREATE INDEX idx_product_standalone ON order_items (product_id);
CREATE INDEX idx_created_at ON order_items (created_at);
CREATE INDEX idx_price_qty ON order_items (price, quantity);
```

## Notes
Indexes where the columns are a left-prefix of another index on the same table should be flagged as redundant. The rule should identify when index A's columns are a prefix of index B's columns.