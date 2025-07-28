# Overlapping Index - No Redundancy

## Description
Tests SQL indexes that do NOT overlap and should NOT trigger the rule.

## Supported Languages
- sql

## Old Code
```sql
CREATE TABLE simple (
  id INT,
  name VARCHAR(100)
);
```

## New Code
```sql
-- E-commerce database with properly designed indexes
CREATE TABLE product_reviews (
    review_id INT PRIMARY KEY,
    product_id INT NOT NULL,
    user_id INT NOT NULL,
    rating INT NOT NULL,
    review_text TEXT,
    helpful_votes INT DEFAULT 0,
    created_at DATETIME NOT NULL,
    updated_at DATETIME,
    is_verified BOOLEAN DEFAULT FALSE
);

-- These indexes do NOT overlap - should NOT trigger

-- Each index starts with different columns
CREATE INDEX idx_product_reviews ON product_reviews (product_id, rating, created_at);
CREATE INDEX idx_user_reviews ON product_reviews (user_id, created_at);
CREATE INDEX idx_rating_date ON product_reviews (rating, created_at);
CREATE INDEX idx_verified_helpful ON product_reviews (is_verified, helpful_votes);

-- Time-based indexes for different queries
CREATE INDEX idx_created_date ON product_reviews (created_at);
CREATE INDEX idx_updated_date ON product_reviews (updated_at);

-- Single column indexes that don't overlap with composites
CREATE INDEX idx_helpful_votes ON product_reviews (helpful_votes);
CREATE INDEX idx_verification_status ON product_reviews (is_verified);

-- Complex analytics table
CREATE TABLE sales_analytics (
    sale_id INT NOT NULL,
    customer_id INT NOT NULL,
    product_category VARCHAR(50) NOT NULL,
    sale_amount DECIMAL(10,2) NOT NULL,
    sale_date DATE NOT NULL,
    region VARCHAR(50) NOT NULL,
    sales_rep_id INT,
    quarter VARCHAR(10) NOT NULL
);

-- Non-overlapping indexes for different query patterns
CREATE INDEX idx_customer_analytics ON sales_analytics (customer_id, sale_date, sale_amount);
CREATE INDEX idx_category_performance ON sales_analytics (product_category, quarter, region);
CREATE INDEX idx_regional_sales ON sales_analytics (region, sales_rep_id, sale_date);
CREATE INDEX idx_quarterly_summary ON sales_analytics (quarter, product_category, sale_amount);
CREATE INDEX idx_rep_performance ON sales_analytics (sales_rep_id, sale_amount, sale_date);

-- Date-based indexes for time series queries
CREATE INDEX idx_daily_sales ON sales_analytics (sale_date, sale_amount);
CREATE INDEX idx_amount_range ON sales_analytics (sale_amount, customer_id);

-- Specialized indexes that don't conflict
CREATE INDEX idx_high_value_sales ON sales_analytics (sale_amount) WHERE sale_amount > 1000;
CREATE INDEX idx_recent_sales ON sales_analytics (sale_date) WHERE sale_date >= '2024-01-01';

-- Different table - no conflicts possible
CREATE TABLE inventory_tracking (
    item_id INT NOT NULL,
    warehouse_id INT NOT NULL,
    quantity INT NOT NULL,
    last_updated DATETIME NOT NULL
);

CREATE INDEX idx_item_warehouse ON inventory_tracking (item_id, warehouse_id);
CREATE INDEX idx_warehouse_update ON inventory_tracking (warehouse_id, last_updated);
CREATE INDEX idx_low_stock ON inventory_tracking (quantity, item_id) WHERE quantity < 10;
```

## Notes
All indexes have different leading columns or are on different tables, so none should be flagged as redundant. This demonstrates proper index design without overlaps.