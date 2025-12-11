# Workflow Functions Sample Repository

This is a sample repository containing 11 Python functions for testing Loop git integration.

## Overview

Each function is designed to demonstrate different aspects of the Loop custom function system:

- **Basic arithmetic**: `add_numbers`, `multiply_numbers`
- **Text processing**: `transform_text`, `extract_domain`
- **Data filtering**: `filter_numbers`, `count_words`
- **Data transformation**: `merge_dicts`, `format_currency`
- **Validation**: `validate_email`
- **Calculations**: `calculate_average`
- **ID generation**: `generate_id`

## Functions

### add_numbers(a: int, b: int) -> int
Adds two numbers together.
```
Input:  a=5, b=3
Output: 8
```

### multiply_numbers(a: int, b: int) -> int
Multiplies two numbers.
```
Input:  a=4, b=5
Output: 20
```

### transform_text(text: str, operation: str) -> str
Transforms text based on operation (upper, lower, reverse, title).
```
Input:  text="hello", operation="upper"
Output: "HELLO"
```

### filter_numbers(numbers: list, threshold: int) -> list
Returns numbers greater than threshold.
```
Input:  numbers=[1,2,3,4,5,6,7,8,9,10], threshold=5
Output: [6,7,8,9,10]
```

### count_words(text: str) -> dict
Returns word statistics including count, unique words, and average length.
```
Input:  text="the quick brown fox"
Output: {
  "total_words": 4,
  "total_characters": 19,
  "unique_words": 4,
  "average_word_length": 4.75
}
```

### merge_dicts(dict1: dict, dict2: dict) -> dict
Merges two dictionaries.
```
Input:  dict1={"a": 1}, dict2={"b": 2}
Output: {"a": 1, "b": 2}
```

### validate_email(email: str) -> dict
Validates email format and returns validation result.
```
Input:  email="test@example.com"
Output: {
  "email": "test@example.com",
  "is_valid": true,
  "status": "valid"
}
```

### calculate_average(numbers: list) -> float
Calculates average of a list of numbers.
```
Input:  numbers=[10, 20, 30, 40, 50]
Output: 30.0
```

### format_currency(amount: float, currency: str) -> str
Formats amount as currency string (USD, EUR, GBP).
```
Input:  amount=99.99, currency="USD"
Output: "$99.99"
```

### extract_domain(email: str) -> str
Extracts domain from email address.
```
Input:  email="user@example.com"
Output: "example.com"
```

### generate_id(prefix: str, number: int) -> str
Generates formatted ID with prefix and zero-padded number.
```
Input:  prefix="USER", number=123
Output: "USER_00123"
```

## Usage in Loop

1. Open Loop at http://localhost:3000
2. Click **Git** button
3. Enter repository URL (local or GitHub)
4. Wait for status to change to "Ready"
5. Click **Scan** button to discover functions
6. Click **Functions** to browse and test
7. Use **Use in Workflow** to add functions to workflows

## Testing

Each function is ready to test immediately:

```
Test: add_numbers(5, 3) → 8
Test: transform_text("hello", "upper") → "HELLO"
Test: validate_email("test@example.com") → {is_valid: true}
Test: calculate_average([10, 20, 30]) → 20.0
```

## Requirements

- All functions use only Python standard library (no external packages)
- All functions have complete type hints on parameters and return type
- All functions have docstrings

## License

Sample code for testing purposes.
