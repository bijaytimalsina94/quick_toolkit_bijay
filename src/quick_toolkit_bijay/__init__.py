def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32

def km_to_miles(km: float) -> float:
    """Convert kilometers to miles."""
    return km * 0.621371

def average_score(scores: list[float]) -> float:
    """Calculate the average of a list of numbers."""
    if not scores:
        raise ValueError("Scores list cannot be empty.")
    return sum(scores) / len(scores)

def count_words(text: str) -> int:
    """Count the number of words in a string."""
    return len(text.split())
