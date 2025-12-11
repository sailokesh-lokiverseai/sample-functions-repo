"""
Sample workflow functions for testing Loop git integration.
Each function has type hints on ALL parameters and return type annotation.
"""

def add_numbers(a: int, b: int) -> int:
    """Add two numbers together"""
    return a + b


def multiply_numbers(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b


def transform_text(text: str, operation: str) -> str:
    """
    Transform text based on operation.

    Operations: upper, lower, reverse, title
    """
    if operation == "upper":
        return text.upper()
    elif operation == "lower":
        return text.lower()
    elif operation == "reverse":
        return text[::-1]
    elif operation == "title":
        return text.title()
    else:
        return text


def filter_numbers(numbers: list, threshold: int) -> list:
    """Filter numbers greater than threshold"""
    return [n for n in numbers if n > threshold]


def count_words(text: str) -> dict:
    """Count words in text and return statistics"""
    words = text.split()
    return {
        "total_words": len(words),
        "total_characters": len(text),
        "unique_words": len(set(words)),
        "average_word_length": len(text) / len(words) if words else 0
    }


def merge_dicts(dict1: dict, dict2: dict) -> dict:
    """Merge two dictionaries"""
    result = dict1.copy()
    result.update(dict2)
    return result


def validate_email(email: str) -> dict:
    """Validate email format and return result"""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    is_valid = bool(re.match(pattern, email))
    return {
        "email": email,
        "is_valid": is_valid,
        "status": "valid" if is_valid else "invalid"
    }


def calculate_average(numbers: list) -> float:
    """Calculate average of numbers"""
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)


def format_currency(amount: float, currency: str) -> str:
    """Format amount as currency string"""
    if currency == "USD":
        return f"${amount:.2f}"
    elif currency == "EUR":
        return f"€{amount:.2f}"
    elif currency == "GBP":
        return f"£{amount:.2f}"
    else:
        return f"{currency} {amount:.2f}"


def extract_domain(email: str) -> str:
    """Extract domain from email address"""
    if "@" in email:
        return email.split("@")[1]
    return ""


def generate_id(prefix: str, number: int) -> str:
    """Generate an ID with prefix and number"""
    return f"{prefix}_{number:05d}"
