# Deep Indentation - Complex Real World

## Description
Complex real-world data processing scenario with deeply nested loops and conditions that should trigger the rule.

## Supported Languages
- java
- csharp
- javascript

## Old Code
```java
public void process() {
    System.out.println("Simple processing");
}
```

## New Code
```java
public class DataProcessor {
    
    public ProcessingResult processComplexDataStructure(DataSet dataset, ProcessingConfig config) {
        List<ProcessedItem> results = new ArrayList<>();
        
        // Level 1: Main dataset validation
        if (dataset != null && dataset.isValid()) {
            
            // Level 2: Iterate through data categories
            for (DataCategory category : dataset.getCategories()) {
                
                // Level 3: Process each category if enabled
                if (category.isEnabled() && config.shouldProcess(category.getType())) {
                    
                    // Level 4: Iterate through items in category
                    for (DataItem item : category.getItems()) {
                        
                        // Level 5: Validate and process item - SHOULD TRIGGER HERE
                        if (item.hasValidData() && item.getSize() > config.getMinSize()) {
                            
                            // Level 6: Process sub-components - DEEPLY NESTED
                            for (Component component : item.getComponents()) {
                                
                                // Level 7: Apply transformations - VERY DEEP
                                if (component.needsTransformation()) {
                                    
                                    // Level 8: Handle special cases - EXTREMELY DEEP
                                    switch (component.getType()) {
                                        case IMAGE:
                                            if (component.getWidth() > 1000) {
                                                results.add(processImageComponent(component, config));
                                            }
                                            break;
                                        case TEXT:
                                            if (component.getLength() > config.getMaxTextLength()) {
                                                results.add(truncateTextComponent(component));
                                            }
                                            break;
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
        
        return new ProcessingResult(results, dataset.getMetadata());
    }
    
    private ProcessedItem processImageComponent(Component component, ProcessingConfig config) {
        return new ProcessedItem(component.getId(), "processed_image");
    }
    
    private ProcessedItem truncateTextComponent(Component component) {
        return new ProcessedItem(component.getId(), "truncated_text");
    }
}

// Supporting classes for the example
class DataSet {
    public boolean isValid() { return true; }
    public List<DataCategory> getCategories() { return new ArrayList<>(); }
    public Object getMetadata() { return new Object(); }
}

class DataCategory {
    public boolean isEnabled() { return true; }
    public String getType() { return "default"; }
    public List<DataItem> getItems() { return new ArrayList<>(); }
}

class DataItem {
    public boolean hasValidData() { return true; }
    public int getSize() { return 100; }
    public List<Component> getComponents() { return new ArrayList<>(); }
}

class Component {
    public boolean needsTransformation() { return true; }
    public ComponentType getType() { return ComponentType.IMAGE; }
    public int getWidth() { return 1200; }
    public int getLength() { return 500; }
    public String getId() { return "comp_1"; }
}

enum ComponentType { IMAGE, TEXT }

class ProcessingConfig {
    public boolean shouldProcess(String type) { return true; }
    public int getMinSize() { return 50; }
    public int getMaxTextLength() { return 1000; }
}

class ProcessedItem {
    public ProcessedItem(String id, String type) {}
}

class ProcessingResult {
    public ProcessingResult(List<ProcessedItem> items, Object metadata) {}
}
```

## Notes
This real-world data processing example has 8 levels of nesting in some paths, far exceeding the 4-level limit. The rule should trigger at the 5th level and beyond.