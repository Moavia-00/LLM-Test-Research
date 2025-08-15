"""
Comprehensive pytest unit tests for palindrome_number.py

This test suite provides complete coverage of all palindrome implementations
including edge cases, boundary conditions, performance considerations, and
error handling validation.
"""

import pytest
import time
from leetcode_problems.palindrome_number import (
    is_palindrome,
    is_palindrome_string_conversion,
    is_palindrome_full_reversal,
    is_palindrome_recursive,
    is_palindrome_list_approach
)


class TestPalindromeCore:
    """Test cases for the main optimized is_palindrome function."""
    
    def test_single_digit_numbers_are_palindromes(self):
        """Single digit numbers (0-9) should all be palindromes."""
        for digit in range(10):
            assert is_palindrome(digit) is True, f"Single digit {digit} should be palindrome"
    
    def test_negative_numbers_are_not_palindromes(self):
        """All negative numbers should return False."""
        negative_cases = [-1, -121, -123, -999, -2147447412]
        for num in negative_cases:
            assert is_palindrome(num) is False, f"Negative number {num} should not be palindrome"
    
    def test_numbers_ending_in_zero_except_zero_itself(self):
        """Numbers ending in 0 (except 0) are not palindromes."""
        non_palindrome_cases = [10, 20, 100, 1000, 12300, 54320]
        for num in non_palindrome_cases:
            assert is_palindrome(num) is False, f"Number {num} ending in 0 should not be palindrome"
        
        # Zero itself should be a palindrome
        assert is_palindrome(0) is True, "Zero should be a palindrome"
    
    def test_even_length_palindromes(self):
        """Test palindromes with even number of digits."""
        even_palindromes = [11, 22, 33, 44, 55, 66, 77, 88, 99, 1001, 1111, 1221, 1331, 1441, 1551, 1661, 1771, 1881, 1991, 2112, 2222, 2332, 2442, 2552]
        for num in even_palindromes:
            assert is_palindrome(num) is True, f"Even-length palindrome {num} should return True"
    
    def test_odd_length_palindromes(self):
        """Test palindromes with odd number of digits."""
        odd_palindromes = [101, 111, 121, 131, 141, 151, 161, 171, 181, 191, 202, 212, 222, 232, 242, 252, 262, 272, 282, 292, 12321, 12421, 123321, 1234321]
        for num in odd_palindromes:
            assert is_palindrome(num) is True, f"Odd-length palindrome {num} should return True"
    
    def test_non_palindromes(self):
        """Test numbers that are definitely not palindromes."""
        non_palindromes = [12, 13, 21, 31, 123, 124, 321, 432, 1234, 5678, 12345, 987654, 1234567]
        for num in non_palindromes:
            assert is_palindrome(num) is False, f"Non-palindrome {num} should return False"
    
    def test_boundary_conditions_32bit_integers(self):
        """Test edge cases near 32-bit integer boundaries."""
        # Test near maximum 32-bit signed integer (2^31 - 1 = 2147483647)
        assert is_palindrome(2147483647) is False, "Max 32-bit int should not be palindrome"
        assert is_palindrome(-2147483648) is False, "Min 32-bit int should not be palindrome"
        
        # Test some large palindromes within range
        large_palindromes = [1000000001, 1111111111, 1234554321]
        for num in large_palindromes:
            assert is_palindrome(num) is True, f"Large palindrome {num} should return True"
    
    def test_leetcode_examples(self):
        """Test the specific examples from LeetCode problem statement."""
        assert is_palindrome(121) is True, "LeetCode Example 1: 121 should be palindrome"
        assert is_palindrome(-121) is False, "LeetCode Example 2: -121 should not be palindrome"
        assert is_palindrome(10) is False, "LeetCode Example 3: 10 should not be palindrome"


class TestPalindromeStringConversion:
    """Test cases for string conversion approach."""
    
    def test_basic_palindrome_cases(self):
        """Test basic palindrome detection using string conversion."""
        test_cases = [
            (0, True), (1, True), (11, True), (121, True), (1221, True),
            (12, False), (-121, False), (10, False), (123, False)
        ]
        for num, expected in test_cases:
            assert is_palindrome_string_conversion(num) == expected, f"String conversion failed for {num}"
    
    def test_large_numbers(self):
        """Test string conversion with very large numbers."""
        large_palindrome = 123454321
        large_non_palindrome = 123456789
        assert is_palindrome_string_conversion(large_palindrome) is True
        assert is_palindrome_string_conversion(large_non_palindrome) is False
    
    def test_negative_numbers_string_approach(self):
        """Ensure negative numbers are handled correctly in string approach."""
        negatives = [-1, -11, -121, -1221]
        for num in negatives:
            assert is_palindrome_string_conversion(num) is False, f"Negative {num} should not be palindrome"


class TestPalindromeFullReversal:
    """Test cases for full number reversal approach."""
    
    def test_full_reversal_basic_cases(self):
        """Test basic cases with full number reversal."""
        test_cases = [
            (0, True), (7, True), (11, True), (121, True), (1331, True),
            (12, False), (123, False), (1234, False)
        ]
        for num, expected in test_cases:
            assert is_palindrome_full_reversal(num) == expected, f"Full reversal failed for {num}"
    
    def test_full_reversal_negative_handling(self):
        """Test that negative numbers are rejected in full reversal approach."""
        negatives = [-1, -121, -7, -999]
        for num in negatives:
            assert is_palindrome_full_reversal(num) is False, f"Full reversal should reject negative {num}"
    
    def test_full_reversal_large_numbers(self):
        """Test full reversal with large numbers that don't cause overflow in Python."""
        large_cases = [
            (1000000001, True),
            (1234554321, True),
            (1234567890, False),
            (9876543210, False)
        ]
        for num, expected in large_cases:
            assert is_palindrome_full_reversal(num) == expected, f"Full reversal failed for large number {num}"


class TestPalindromeRecursive:
    """Test cases for recursive approach."""
    
    def test_recursive_basic_cases(self):
        """Test basic palindrome cases with recursive approach."""
        test_cases = [
            (0, True), (5, True), (11, True), (121, True), (12321, True),
            (12, False), (123, False), (1234, False), (12345, False)
        ]
        for num, expected in test_cases:
            assert is_palindrome_recursive(num) == expected, f"Recursive approach failed for {num}"
    
    def test_recursive_negative_handling(self):
        """Test negative number handling in recursive approach."""
        negatives = [-5, -121, -12321]
        for num in negatives:
            assert is_palindrome_recursive(num) is False, f"Recursive should reject negative {num}"
    
    def test_recursive_edge_cases(self):
        """Test edge cases for recursive implementation."""
        # Test single and double digit palindromes
        assert is_palindrome_recursive(0) is True
        assert is_palindrome_recursive(9) is True
        assert is_palindrome_recursive(11) is True
        assert is_palindrome_recursive(99) is True
        
        # Test non-palindromes
        assert is_palindrome_recursive(10) is False
        assert is_palindrome_recursive(12) is False
        assert is_palindrome_recursive(98) is False


class TestPalindromeListApproach:
    """Test cases for list-based approach."""
    
    def test_list_approach_basic_cases(self):
        """Test basic cases using list approach."""
        test_cases = [
            (0, True), (3, True), (11, True), (121, True), (1331, True),
            (10, False), (12, False), (123, False), (1234, False)
        ]
        for num, expected in test_cases:
            assert is_palindrome_list_approach(num) == expected, f"List approach failed for {num}"
    
    def test_list_approach_zero_special_case(self):
        """Test that zero is handled correctly as special case in list approach."""
        assert is_palindrome_list_approach(0) is True, "List approach should handle zero correctly"
    
    def test_list_approach_negative_numbers(self):
        """Test negative number handling in list approach."""
        negatives = [-1, -11, -121, -1331]
        for num in negatives:
            assert is_palindrome_list_approach(num) is False, f"List approach should reject negative {num}"
    
    def test_list_approach_large_palindromes(self):
        """Test large palindromes with list approach."""
        large_palindromes = [1111111111, 1234554321, 123454321]
        for num in large_palindromes:
            assert is_palindrome_list_approach(num) is True, f"List approach failed for large palindrome {num}"


class TestAllImplementationsConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.fixture
    def test_cases(self):
        """Provide comprehensive test cases for consistency testing."""
        return [
            0, 1, 5, 9, 10, 11, 12, 21, 22, 99, 100, 101, 110, 111, 121, 131, 141,
            151, 161, 171, 181, 191, 202, 212, 222, 232, 242, 252, 262, 272, 282,
            292, 1001, 1111, 1221, 1331, 1441, 1551, 1661, 1771, 1881, 1991,
            2002, 2112, 2222, 2332, 2442, 2552, 12321, 12421, 123321, 1234321,
            1234554321, 1000000001, 2147447412,
            # Non-palindromes
            13, 23, 123, 124, 132, 213, 231, 312, 321, 412, 421, 1234, 5678,
            12345, 54321, 987654, 123456789, 987654321, 2147483647,
            # Negative numbers
            -1, -11, -121, -1221, -12321, -123321, -1234321,
            # Numbers ending in zero
            20, 30, 120, 130, 1200, 1230, 12300, 54320
        ]
    
    def test_all_implementations_agree(self, test_cases):
        """Verify all implementations return same results for all test cases."""
        functions = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for test_case in test_cases:
            results = [func(test_case) for func in functions]
            assert all(result == results[0] for result in results), \
                f"Inconsistent results for {test_case}: {dict(zip([f.__name__ for f in functions], results))}"
    
    def test_consistency_with_random_numbers(self):
        """Test consistency with some additional edge cases."""
        import random
        random.seed(42)  # For reproducible tests
        
        functions = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        # Generate some random test cases
        test_numbers = [random.randint(-10000, 10000) for _ in range(50)]
        
        for num in test_numbers:
            results = [func(num) for func in functions]
            assert all(result == results[0] for result in results), \
                f"Inconsistent results for random number {num}"


class TestPerformanceConsiderations:
    """Test performance characteristics of different implementations."""
    
    def test_performance_comparison_small_numbers(self):
        """Compare performance on small numbers (basic functionality test)."""
        test_numbers = [121, 1221, 12321, 123321, 1234321]
        
        functions = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        # Just ensure all functions complete in reasonable time
        for func in functions:
            start_time = time.time()
            for num in test_numbers * 100:  # Repeat for measurable time
                func(num)
            execution_time = time.time() - start_time
            assert execution_time < 1.0, f"Function {func.__name__} took too long: {execution_time}s"
    
    def test_large_number_handling(self):
        """Test that all implementations handle large numbers correctly."""
        large_palindrome = 1234567890987654321  # This is a palindrome
        large_non_palindrome = 1234567890123456789
        
        # All implementations should handle these without errors
        functions = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for func in functions:
            # Should complete without error
            result1 = func(large_palindrome)
            result2 = func(large_non_palindrome)
            # Basic sanity check - results should be boolean
            assert isinstance(result1, bool), f"{func.__name__} should return boolean for large palindrome"
            assert isinstance(result2, bool), f"{func.__name__} should return boolean for large non-palindrome"


class TestErrorHandlingAndTypeValidation:
    """Test error handling and input validation."""
    
    def test_type_safety_with_integers(self):
        """Ensure functions work correctly with different integer types."""
        test_value = 121
        
        functions = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for func in functions:
            # Test with regular int
            assert func(test_value) is True
            
            # Test with different int representations
            assert func(int(test_value)) is True
            assert func(int("121")) is True
    
    def test_return_type_validation(self):
        """Ensure all functions return proper boolean values."""
        test_cases = [0, 121, -121, 10, 1234321]
        
        functions = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for func in functions:
            for test_case in test_cases:
                result = func(test_case)
                assert isinstance(result, bool), f"{func.__name__} should return bool for {test_case}, got {type(result)}"
                assert result in [True, False], f"{func.__name__} should return True or False, got {result}"


class TestSpecialCases:
    """Test special edge cases and corner conditions."""
    
    def test_maximum_single_digit(self):
        """Test the maximum single digit number."""
        assert is_palindrome(9) is True, "Maximum single digit should be palindrome"
    
    def test_minimum_two_digit_palindrome(self):
        """Test the minimum two-digit palindrome."""
        assert is_palindrome(11) is True, "Minimum two-digit palindrome should return True"
    
    def test_powers_of_ten(self):
        """Test powers of 10, which should not be palindromes (except 1)."""
        powers = [1, 10, 100, 1000, 10000, 100000]
        expected = [True, False, False, False, False, False]  # Only 1 is palindrome
        
        for power, expected_result in zip(powers, expected):
            assert is_palindrome(power) == expected_result, f"Power of 10: {power} should return {expected_result}"
    
    def test_repdigits(self):
        """Test repdigits (numbers with all same digits)."""
        repdigits = [11, 22, 33, 44, 55, 66, 77, 88, 99, 111, 222, 333, 1111, 2222]
        
        for num in repdigits:
            assert is_palindrome(num) is True, f"Repdigit {num} should be palindrome"
    
    def test_alternating_patterns(self):
        """Test numbers with alternating digit patterns."""
        alternating_palindromes = [101, 111, 121, 131, 141, 151, 161, 171, 181, 191]
        alternating_non_palindromes = [102, 103, 104, 105, 106, 107, 108, 109, 120, 130]
        
        for num in alternating_palindromes:
            assert is_palindrome(num) is True, f"Alternating palindrome {num} should return True"
        
        for num in alternating_non_palindromes:
            assert is_palindrome(num) is False, f"Alternating non-palindrome {num} should return False"
    
    def test_symmetric_large_numbers(self):
        """Test large symmetric numbers."""
        large_symmetric = [
            12321, 123321, 1234321, 12344321, 123454321,
            1111111111, 2147447412  # This last one is close to 2^31
        ]
        
        for num in large_symmetric:
            assert is_palindrome(num) is True, f"Large symmetric number {num} should be palindrome"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
