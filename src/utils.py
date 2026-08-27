"""Utility functions for the Python Lab project."""


def square(n):
    """Return the square of a number.
    
    Args:
        n: A number to square
        
    Returns:
        The square of n
    """
    return n * n


def is_even(n):
    """Determine if a number is even.
    
    Args:
        n: A number to check
        
    Returns:
        True if n is even, False otherwise
    """
    return n % 2 == 0


def celsius_to_fahrenheit(c):
    """Convert Celsius to Fahrenheit.
    
    Args:
        c: Temperature in Celsius
        
    Returns:
        Temperature in Fahrenheit using F = (C * 9/5) + 32
    """
    return (c * 9/5) + 32


def greet(name):
    """Return a personalized greeting string.
    
    Args:
        name: The name of the person to greet
        
    Returns:
        A personalized greeting string
    """
    return f"Hello, {name}! Welcome to Python Lab."
