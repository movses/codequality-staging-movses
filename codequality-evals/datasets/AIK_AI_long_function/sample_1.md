# Long Function - Too Many Lines

## Description
Tests function that exceeds 60 lines of code (body lines > 60).

## Supported Languages
- python
- javascript
- java

## Old Code
```python
def simple():
    return True
```

## New Code
```python
def process_user_order(order_data):
    """Complex order processing function - SHOULD TRIGGER due to >60 lines"""
    
    # Line 1: Initialize variables
    total_price = 0.0
    tax_rate = 0.08
    shipping_cost = 0.0
    discount_amount = 0.0
    
    # Line 5: Validate order data
    if not order_data or 'items' not in order_data:
        raise ValueError("Invalid order data")
    
    # Line 8: Extract order information
    customer_id = order_data.get('customer_id')
    items = order_data.get('items', [])
    shipping_address = order_data.get('shipping_address')
    payment_method = order_data.get('payment_method')
    
    # Line 13: Validate customer
    customer = get_customer_by_id(customer_id)
    if not customer:
        raise ValueError("Customer not found")
    
    # Line 17: Process each item
    for item in items:
        item_id = item.get('id')
        quantity = item.get('quantity', 1)
        
        # Line 21: Get item details
        product = get_product_by_id(item_id)
        if not product:
            continue
            
        # Line 25: Check inventory
        available_stock = get_inventory_count(item_id)
        if available_stock < quantity:
            raise ValueError(f"Insufficient stock for item {item_id}")
            
        # Line 29: Calculate item price
        item_price = product.price * quantity
        
        # Line 31: Apply item-specific discounts
        if product.category == 'electronics':
            if quantity >= 5:
                item_price *= 0.9  # 10% bulk discount
        elif product.category == 'books':
            if customer.membership_type == 'premium':
                item_price *= 0.95  # 5% member discount
                
        # Line 39: Add to total
        total_price += item_price
        
        # Line 41: Update inventory
        update_inventory(item_id, available_stock - quantity)
    
    # Line 44: Calculate shipping
    if shipping_address:
        state = shipping_address.get('state')
        zip_code = shipping_address.get('zip_code')
        
        # Line 48: Determine shipping cost
        if state in ['CA', 'NY', 'TX']:
            shipping_cost = 15.0 if total_price < 100 else 0.0
        else:
            shipping_cost = 25.0 if total_price < 150 else 10.0
            
        # Line 53: Express shipping
        if order_data.get('express_shipping'):
            shipping_cost += 20.0
    
    # Line 56: Apply customer-level discounts
    if customer.membership_type == 'premium':
        discount_amount = total_price * 0.05
    elif customer.total_orders > 10:
        discount_amount = total_price * 0.02
        
    # Line 61: Calculate final totals
    subtotal = total_price - discount_amount
    tax_amount = subtotal * tax_rate
    final_total = subtotal + tax_amount + shipping_cost
    
    # Line 65: Process payment
    payment_result = process_payment(payment_method, final_total)
    if not payment_result.success:
        raise ValueError("Payment processing failed")
        
    # Line 69: Create order record
    order_id = generate_order_id()
    order_record = {
        'order_id': order_id,
        'customer_id': customer_id,
        'items': items,
        'subtotal': subtotal,
        'tax_amount': tax_amount,
        'shipping_cost': shipping_cost,
        'discount_amount': discount_amount,
        'final_total': final_total,
        'payment_id': payment_result.payment_id,
        'status': 'confirmed',
        'created_at': get_current_timestamp()
    }
    
    # Line 83: Save to database
    save_order(order_record)
    
    # Line 85: Send confirmation email
    send_order_confirmation_email(customer.email, order_record)
    
    # Line 87: Update customer statistics
    update_customer_stats(customer_id, final_total)
    
    # Line 89: Return order summary
    return {
        'success': True,
        'order_id': order_id,
        'total': final_total,
        'estimated_delivery': calculate_delivery_date(shipping_address)
    }

# Helper functions (not counted in main function lines)
def get_customer_by_id(customer_id): pass
def get_product_by_id(item_id): pass  
def get_inventory_count(item_id): pass
def update_inventory(item_id, new_count): pass
def process_payment(method, amount): pass
def generate_order_id(): pass
def get_current_timestamp(): pass
def save_order(order): pass
def send_order_confirmation_email(email, order): pass
def update_customer_stats(customer_id, amount): pass
def calculate_delivery_date(address): pass
```

## Notes
This function has approximately 93 lines in the body, well exceeding the 60-line limit. Should trigger the "Function too long/complex" rule.