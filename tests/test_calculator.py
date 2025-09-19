"""
Test suite for the calculator module.
"""

import pytest
from src.calculator import Calculator, StringUtils, fibonacci, is_prime


class TestCalculator:
    """Test cases for Calculator class."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.calc = Calculator()
    
    def test_add(self):
        """Test addition operation."""
        assert self.calc.add(2, 3) == 5
        assert self.calc.add(-1, 1) == 0
        assert self.calc.add(0, 0) == 0
        assert self.calc.add(1.5, 2.5) == 4.0
    
    def test_subtract(self):
        """Test subtraction operation."""
        assert self.calc.subtract(5, 3) == 2
        assert self.calc.subtract(0, 5) == -5
        assert self.calc.subtract(-3, -5) == 2
        assert self.calc.subtract(10.5, 0.5) == 10.0
    
    def test_multiply(self):
        """Test multiplication operation."""
        assert self.calc.multiply(3, 4) == 12
        assert self.calc.multiply(-2, 5) == -10
        assert self.calc.multiply(0, 100) == 0
        assert self.calc.multiply(2.5, 4) == 10.0
    
    def test_divide(self):
        """Test division operation."""
        assert self.calc.divide(10, 2) == 5
        assert self.calc.divide(7, 2) == 3.5
        assert self.calc.divide(-8, 4) == -2
        assert self.calc.divide(0, 5) == 0
    
    def test_divide_by_zero(self):
        """Test division by zero raises ValueError."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            self.calc.divide(10, 0)
    
    def test_power(self):
        """Test power operation."""
        assert self.calc.power(2, 3) == 8
        assert self.calc.power(5, 0) == 1
        assert self.calc.power(3, 2) == 9
        assert self.calc.power(2, -1) == 0.5


class TestStringUtils:
    """Test cases for StringUtils class."""
    
    def test_reverse_string(self):
        """Test string reversal."""
        assert StringUtils.reverse_string("hello") == "olleh"
        assert StringUtils.reverse_string("") == ""
        assert StringUtils.reverse_string("a") == "a"
        assert StringUtils.reverse_string("12345") == "54321"
    
    def test_reverse_string_type_error(self):
        """Test that non-string input raises TypeError."""
        with pytest.raises(TypeError, match="Input must be a string"):
            StringUtils.reverse_string(123)
        
        with pytest.raises(TypeError, match="Input must be a string"):
            StringUtils.reverse_string(None)
    
    def test_count_words(self):
        """Test word counting."""
        assert StringUtils.count_words("hello world") == 2
        assert StringUtils.count_words("one") == 1
        assert StringUtils.count_words("") == 0
        assert StringUtils.count_words("  multiple   spaces  between  words  ") == 4
    
    def test_count_words_type_error(self):
        """Test that non-string input raises TypeError."""
        with pytest.raises(TypeError, match="Input must be a string"):
            StringUtils.count_words(123)
    
    def test_capitalize_words(self):
        """Test word capitalization."""
        assert StringUtils.capitalize_words("hello world") == "Hello World"
        assert StringUtils.capitalize_words("python is great") == "Python Is Great"
        assert StringUtils.capitalize_words("") == ""
        assert StringUtils.capitalize_words("single") == "Single"


class TestFibonacci:
    """Test cases for fibonacci function."""
    
    def test_fibonacci_positive(self):
        """Test fibonacci with positive numbers."""
        assert fibonacci(1) == [0]
        assert fibonacci(2) == [0, 1]
        assert fibonacci(5) == [0, 1, 1, 2, 3]
        assert fibonacci(8) == [0, 1, 1, 2, 3, 5, 8, 13]
    
    def test_fibonacci_zero_negative(self):
        """Test fibonacci with zero and negative numbers."""
        assert fibonacci(0) == []
        assert fibonacci(-5) == []
    
    @pytest.mark.parametrize("n, expected", [
        (3, [0, 1, 1]),
        (4, [0, 1, 1, 2]),
        (6, [0, 1, 1, 2, 3, 5]),
        (7, [0, 1, 1, 2, 3, 5, 8])
    ])
    def test_fibonacci_parametrized(self, n, expected):
        """Parametrized test for fibonacci function."""
        assert fibonacci(n) == expected


class TestIsPrime:
    """Test cases for is_prime function."""
    
    def test_prime_numbers(self):
        """Test with known prime numbers."""
        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
        for num in primes:
            assert is_prime(num), f"{num} should be prime"
    
    def test_non_prime_numbers(self):
        """Test with known non-prime numbers."""
        non_primes = [0, 1, 4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 22]
        for num in non_primes:
            assert not is_prime(num), f"{num} should not be prime"
    
    def test_edge_cases(self):
        """Test edge cases."""
        assert not is_prime(-5)
        assert not is_prime(-1)
        assert not is_prime(0)
        assert not is_prime(1)
        assert is_prime(2)
    
    @pytest.mark.parametrize("num, expected", [
        (2, True),
        (3, True),
        (4, False),
        (25, False),
        (97, True),
        (100, False)
    ])
    def test_is_prime_parametrized(self, num, expected):
        """Parametrized test for is_prime function."""
        assert is_prime(num) == expected


@pytest.fixture
def sample_data():
    """Fixture providing sample test data."""
    return {
        'numbers': [1, 2, 3, 4, 5],
        'strings': ['hello', 'world', 'python', 'testing'],
        'calculator': Calculator()
    }


def test_with_fixture(sample_data):
    """Test using a fixture."""
    calc = sample_data['calculator']
    numbers = sample_data['numbers']
    
    # Test with fixture data
    assert calc.add(numbers[0], numbers[1]) == 3
    assert len(sample_data['strings']) == 4


@pytest.mark.slow
def test_slow_operation():
    """Test marked as slow (can be skipped in CI)."""
    import time
    time.sleep(0.1)  # Simulate slow operation
    assert True


@pytest.mark.integration
def test_integration_example():
    """Test marked as integration test."""
    calc = Calculator()
    result = calc.add(calc.multiply(2, 3), calc.divide(10, 2))
    assert result == 11  # (2*3) + (10/2) = 6 + 5 = 11