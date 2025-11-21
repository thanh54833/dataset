"""
Data loader utility for loading test cases from JSON files.
"""
import json
import os
from typing import List, Dict, Any
from pathlib import Path


def load_test_cases_from_dir(directory: str) -> List[Dict[str, Any]]:
    """
    Load all test cases from JSON files in a directory.
    
    Args:
        directory: Path to directory containing JSON files with test cases
        
    Returns:
        List of test case dictionaries
    """
    test_cases = []
    dir_path = Path(directory)
    
    if not dir_path.exists():
        raise FileNotFoundError(f"Directory not found: {directory}")
    
    # Load all JSON files in the directory
    for json_file in sorted(dir_path.glob("*.json")):
        try:
            with open(json_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
                # Handle both single object and array of objects
                if isinstance(data, list):
                    for item in data:
                        test_cases.append(_normalize_test_case(item))
                else:
                    test_cases.append(_normalize_test_case(data))
                    
        except Exception as e:
            print(f"Warning: Failed to load {json_file}: {e}")
            continue
    
    return test_cases


def _normalize_test_case(case: Dict[str, Any]) -> Dict[str, Any]:
    """
    Normalize test case field names to ensure consistency.
    
    Args:
        case: Raw test case dictionary
        
    Returns:
        Normalized test case dictionary
    """
    normalized = case.copy()
    
    # Normalize query field name (some files use 'query', others use 'user_query')
    if 'query' in normalized and 'user_query' not in normalized:
        normalized['user_query'] = normalized.pop('query')
    
    return normalized

