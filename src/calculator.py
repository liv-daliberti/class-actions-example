"""
A simple calculator module for demonstrating pytest and GitHub Actions integration.
"""

class Calculator:
    """A basic calculator with common operations."""
    
    def add(self, a, b):
        """Add two numbers."""
        return a + b
    
    def subtract(self, a, b):
        """Subtract second number from first."""
        return a - b
    
    def multiply(self, a, b):
        """Multiply two numbers."""
        return a * b
    
    def divide(self, a, b):
        """Divide first number by second. Raises ValueError if b is zero."""
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    
    def power(self, base, exponent):
        """Raise base to the power of exponent."""
        return base ** exponent


class StringUtils:
    """Utility functions for string operations."""
    
    @staticmethod
    def reverse_string(text):
        """Reverse a string."""
        if not isinstance(text, str):
            raise TypeError("Input must be a string")
        return text[::-1]
    
    @staticmethod
    def count_words(text):
        """Count words in a string."""
        if not isinstance(text, str):
            raise TypeError("Input must be a string")
        return len(text.split())
    
    @staticmethod
    def capitalize_words(text):
        """Capitalize first letter of each word."""
        if not isinstance(text, str):
            raise TypeError("Input must be a string")
        return ' '.join(word.capitalize() for word in text.split())


def fibonacci(n):
    """Generate fibonacci sequence up to n terms."""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    elif n == 2:
        return [0, 1]
    
    sequence = [0, 1]
    for i in range(2, n):
        sequence.append(sequence[i-1] + sequence[i-2])
    
    return sequence


def is_prime(num):
    """Check if a number is prime."""
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True