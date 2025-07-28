# Empty catch block

## Description
Tests detection of empty except blocks that silently swallow errors.

## Supported Languages
- python
- java
- csharp

## Old Code
```python
def process(): pass
```

## New Code
```python
def process_data(data):
    try:
        return parse(data)
    except ValueError:
        pass
    return None
```

## Notes
Empty except blocks silently swallow errors making debugging difficult.