# Ultra short variables

## Description
Tests detection of overly short variable names that reduce readability.

## Supported Languages
- java
- javascript
- python
- csharp
- go
- rust

## Old Code
```java
public void calc() {}
```

## New Code
```java
public double calculateTotal(List<Item> items) {
    double t = 0;
    for (Item i : items) {
        t += i.getPrice();
    }
    return t;
}
```

## Notes
Variables `t` and `i` are too short and don't convey their purpose. Should be `total` and `item`.