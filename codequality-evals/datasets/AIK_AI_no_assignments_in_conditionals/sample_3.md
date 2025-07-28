# Assignment in conditional - Python Walrus Operator

## Description
Tests Python's walrus operator (:=) which is a legitimate assignment in conditionals introduced in Python 3.8.

## Supported Languages
- python

## Old Code
```python
def process_data():
    return []
```

## New Code
```python
def process_file_lines(filename):
    """Real-world scenario: processing file lines with walrus operator"""
    results = []
    
    with open(filename, 'r') as file:
        # This is VALID Python 3.8+ walrus operator - should NOT trigger
        while line := file.readline():
            if stripped := line.strip():
                if match := re.search(r'\d+', stripped):
                    results.append(int(match.group()))
    
    # This should NOT trigger - legitimate walrus in list comprehension
    valid_numbers = [x for line in results if (x := abs(line)) > 0]
    
    return valid_numbers
```

## Notes
Python's walrus operator (:=) is legitimate and should NOT trigger this rule. The rule should distinguish between accidental assignments (=) and intentional walrus operators (:=).