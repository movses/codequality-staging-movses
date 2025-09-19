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
    code_fields = ['old_code', 'new_code']
    
    # Check if any code fields need conversion
    has_multiline_fields = any(
        field in data and isinstance(data[field], str) and '\n' in data[field]
        for field in code_fields
    )
    
    if not has_multiline_fields:
        return yaml_content
    
    # Generate YAML with multiline format
    result_lines = []
    
    for key, value in data.items():
        if (key in code_fields and isinstance(value, str) and '\n' in value):
            result_lines.append(f"{key}: |")
            for line in value.split('\n'):
                result_lines.append(f"  {line}")
        else:
            yaml_value = yaml.dump({key: value}, default_flow_style=False).strip()
            result_lines.append(yaml_value)
    
    return '\n'.join(result_lines)