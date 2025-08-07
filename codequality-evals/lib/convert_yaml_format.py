"""
YAML Format Converter Module

Converts YAML content from escaped string format to multiline format for better readability.
"""

import yaml


def convert_yaml_string(yaml_content: str) -> str:
    """
    Convert YAML content string from escaped format to multiline format.
    
    Args:
        yaml_content: YAML content as a string
        
    Returns:
        Converted YAML content string with multiline format for code fields
    """
    # Parse YAML
    data = yaml.safe_load(yaml_content)
    
    if not isinstance(data, dict):
        return yaml_content
    
    # Find code fields that should be converted to multiline format
    code_fields = ['old_code', 'new_code', 'code', 'content', 'source']
    converted_fields = []
    
    for field in code_fields:
        if (field in data and isinstance(data[field], str) and 
            '\n' in data[field] and len(data[field]) > 200):
            converted_fields.append(field)
    
    if not converted_fields:
        return yaml_content
    
    # Generate YAML with multiline format
    result_lines = []
    
    for key, value in data.items():
        if key in converted_fields:
            result_lines.append(f"{key}: |")
            for line in value.split('\n'):
                result_lines.append(f"  {line}")
        else:
            yaml_value = yaml.dump({key: value}, default_flow_style=False).strip()
            result_lines.append(yaml_value)
    
    return '\n'.join(result_lines)