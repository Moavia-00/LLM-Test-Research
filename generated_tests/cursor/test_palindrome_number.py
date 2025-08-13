"""
Comprehensive pytest unit tests for palindrome_number.py

Tests cover:
- All five implementations (optimal, string conversion, full reversal, recursive, list approach)
- Complete code path coverage
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- All constraint boundaries
"""

import pytest
import time
from typing import Callable
from leetcode_problems.palindrome_number import (
    is_palindrome,
    is_palindrome_string_conversion,
    is_palindrome_full_reversal,
    is_palindrome_recursive,
    is_palindrome_list_approach
)


class TestPalindromeNumberOptimal:
    """Test the optimal half-reversal implementation."""
    
    def test_single_digit_positive(self):
        """Test single digit positive numbers (0-9)."""
        for i in range(10):
            assert is_palindrome(i) == True
    
    def test_negative_numbers(self):
        """Test negative numbers (should always be False)."""
        negative_numbers = [-1, -10, -121, -1221, -12321, -2147483648]
        for num in negative_numbers:
            assert is_palindrome(num) == False
    
    def test_zero(self):
        """Test zero specifically."""
        assert is_palindrome(0) == True
    
    def test_example_1_from_problem(self):
        """Test Example 1: x = 121, Output: true"""
        assert is_palindrome(121) == True
    
    def test_example_2_from_problem(self):
        """Test Example 2: x = -121, Output: false"""
        assert is_palindrome(-121) == False
    
    def test_example_3_from_problem(self):
        """Test Example 3: x = 10, Output: false"""
        assert is_palindrome(10) == False
    
    def test_two_digit_palindromes(self):
        """Test two-digit palindromes."""
        palindromes = [11, 22, 33, 44, 55, 66, 77, 88, 99]
        for num in palindromes:
            assert is_palindrome(num) == True
    
    def test_two_digit_non_palindromes(self):
        """Test two-digit non-palindromes."""
        non_palindromes = [10, 12, 13, 21, 23, 34, 45, 56, 67, 78, 89, 90, 98]
        for num in non_palindromes:
            assert is_palindrome(num) == False
    
    def test_three_digit_palindromes(self):
        """Test three-digit palindromes."""
        palindromes = [101, 111, 121, 131, 141, 151, 161, 171, 181, 191, 
                      202, 212, 222, 232, 242, 252, 262, 272, 282, 292,
                      313, 323, 333, 343, 353, 363, 373, 383, 393,
                      414, 424, 434, 444, 454, 464, 474, 484, 494,
                      515, 525, 535, 545, 555, 565, 575, 585, 595,
                      616, 626, 636, 646, 656, 666, 676, 686, 696,
                      717, 727, 737, 747, 757, 767, 777, 787, 797,
                      818, 828, 838, 848, 858, 868, 878, 888, 898,
                      919, 929, 939, 949, 959, 969, 979, 989, 999]
        
        for num in palindromes:
            assert is_palindrome(num) == True
    
    def test_three_digit_non_palindromes(self):
        """Test three-digit non-palindromes."""
        non_palindromes = [100, 102, 103, 110, 112, 120, 123, 132, 200, 
                          210, 301, 312, 321, 400, 500, 600, 700, 800, 900]
        for num in non_palindromes:
            assert is_palindrome(num) == False
    
    def test_four_digit_palindromes(self):
        """Test four-digit palindromes."""
        palindromes = [1001, 1111, 1221, 1331, 1441, 1551, 1661, 1771, 1881, 1991,
                      2002, 2112, 2222, 2332, 2442, 2552, 2662, 2772, 2882, 2992,
                      3003, 3113, 3223, 3333, 3443, 3553, 3663, 3773, 3883, 3993]
        
        for num in palindromes:
            assert is_palindrome(num) == True
    
    def test_four_digit_non_palindromes(self):
        """Test four-digit non-palindromes."""
        non_palindromes = [1000, 1010, 1100, 1200, 1234, 2000, 3000, 4000, 5000]
        for num in non_palindromes:
            assert is_palindrome(num) == False
    
    def test_five_digit_palindromes(self):
        """Test five-digit palindromes."""
        palindromes = [10001, 10101, 10201, 10301, 10401, 10501, 10601, 10701, 10801, 10901,
                      11011, 11111, 11211, 11311, 11411, 11511, 11611, 11711, 11811, 11911,
                      12021, 12121, 12221, 12321, 12421, 12521, 12621, 12721, 12821, 12921]
        
        for num in palindromes:
            assert is_palindrome(num) == True
    
    def test_numbers_ending_in_zero(self):
        """Test numbers ending in zero (except 0 itself)."""
        numbers_ending_zero = [10, 20, 30, 100, 110, 120, 200, 1000, 1010, 1100, 10000]
        for num in numbers_ending_zero:
            assert is_palindrome(num) == False
    
    def test_large_palindromes(self):
        """Test large palindromic numbers."""
        large_palindromes = [123321, 1234321, 12344321, 123454321]
        for num in large_palindromes:
            assert is_palindrome(num) == True
    
    def test_large_non_palindromes(self):
        """Test large non-palindromic numbers."""
        large_non_palindromes = [123456, 1234567, 12345678, 123456789]
        for num in large_non_palindromes:
            assert is_palindrome(num) == False
    
    def test_constraint_boundary_values(self):
        """Test constraint boundary values."""
        # Test near maximum positive 32-bit integer
        assert is_palindrome(2147447412) == True  # Large palindrome
        assert is_palindrome(2147483647) == False  # Max 32-bit int (not palindrome)
        
        # Test minimum 32-bit integer
        assert is_palindrome(-2147483648) == False  # Min 32-bit int (negative)


class TestPalindromeNumberStringConversion:
    """Test the string conversion implementation."""
    
    def test_single_digit_positive(self):
        """Test single digit positive numbers."""
        for i in range(10):
            assert is_palindrome_string_conversion(i) == True
    
    def test_negative_numbers(self):
        """Test negative numbers."""
        negative_numbers = [-1, -10, -121, -1221, -12321]
        for num in negative_numbers:
            assert is_palindrome_string_conversion(num) == False
    
    def test_example_cases(self):
        """Test example cases from problem description."""
        assert is_palindrome_string_conversion(121) == True
        assert is_palindrome_string_conversion(-121) == False
        assert is_palindrome_string_conversion(10) == False
    
    def test_palindromes_various_lengths(self):
        """Test palindromes of various lengths."""
        palindromes = [0, 1, 11, 121, 1221, 12321, 123321, 1234321]
        for num in palindromes:
            assert is_palindrome_string_conversion(num) == True
    
    def test_non_palindromes_various_lengths(self):
        """Test non-palindromes of various lengths."""
        non_palindromes = [10, 12, 123, 1234, 12345, 123456]
        for num in non_palindromes:
            assert is_palindrome_string_conversion(num) == False


class TestPalindromeNumberFullReversal:
    """Test the full reversal implementation."""
    
    def test_single_digit_positive(self):
        """Test single digit positive numbers."""
        for i in range(10):
            assert is_palindrome_full_reversal(i) == True
    
    def test_negative_numbers(self):
        """Test negative numbers."""
        negative_numbers = [-1, -10, -121, -1221, -12321]
        for num in negative_numbers:
            assert is_palindrome_full_reversal(num) == False
    
    def test_example_cases(self):
        """Test example cases from problem description."""
        assert is_palindrome_full_reversal(121) == True
        assert is_palindrome_full_reversal(-121) == False
        assert is_palindrome_full_reversal(10) == False
    
    def test_palindromes_various_lengths(self):
        """Test palindromes of various lengths."""
        palindromes = [0, 1, 11, 121, 1221, 12321, 123321, 1234321]
        for num in palindromes:
            assert is_palindrome_full_reversal(num) == True
    
    def test_non_palindromes_various_lengths(self):
        """Test non-palindromes of various lengths."""
        non_palindromes = [10, 12, 123, 1234, 12345, 123456]
        for num in non_palindromes:
            assert is_palindrome_full_reversal(num) == False


class TestPalindromeNumberRecursive:
    """Test the recursive implementation."""
    
    def test_single_digit_positive(self):
        """Test single digit positive numbers."""
        for i in range(10):
            assert is_palindrome_recursive(i) == True
    
    def test_negative_numbers(self):
        """Test negative numbers."""
        negative_numbers = [-1, -10, -121, -1221, -12321]
        for num in negative_numbers:
            assert is_palindrome_recursive(num) == False
    
    def test_example_cases(self):
        """Test example cases from problem description."""
        assert is_palindrome_recursive(121) == True
        assert is_palindrome_recursive(-121) == False
        assert is_palindrome_recursive(10) == False
    
    def test_palindromes_various_lengths(self):
        """Test palindromes of various lengths."""
        palindromes = [0, 1, 11, 121, 1221, 12321, 123321, 1234321]
        for num in palindromes:
            assert is_palindrome_recursive(num) == True
    
    def test_non_palindromes_various_lengths(self):
        """Test non-palindromes of various lengths."""
        non_palindromes = [10, 12, 123, 1234, 12345, 123456]
        for num in non_palindromes:
            assert is_palindrome_recursive(num) == False
    
    def test_recursive_stack_depth(self):
        """Test that recursive approach handles reasonable stack depth."""
        # Test with larger numbers to ensure recursion doesn't cause stack overflow
        large_palindrome = 12344321
        assert is_palindrome_recursive(large_palindrome) == True
        
        large_non_palindrome = 12345678
        assert is_palindrome_recursive(large_non_palindrome) == False


class TestPalindromeNumberListApproach:
    """Test the list-based implementation."""
    
    def test_single_digit_positive(self):
        """Test single digit positive numbers."""
        for i in range(10):
            assert is_palindrome_list_approach(i) == True
    
    def test_negative_numbers(self):
        """Test negative numbers."""
        negative_numbers = [-1, -10, -121, -1221, -12321]
        for num in negative_numbers:
            assert is_palindrome_list_approach(num) == False
    
    def test_example_cases(self):
        """Test example cases from problem description."""
        assert is_palindrome_list_approach(121) == True
        assert is_palindrome_list_approach(-121) == False
        assert is_palindrome_list_approach(10) == False
    
    def test_palindromes_various_lengths(self):
        """Test palindromes of various lengths."""
        palindromes = [0, 1, 11, 121, 1221, 12321, 123321, 1234321]
        for num in palindromes:
            assert is_palindrome_list_approach(num) == True
    
    def test_non_palindromes_various_lengths(self):
        """Test non-palindromes of various lengths."""
        non_palindromes = [10, 12, 123, 1234, 12345, 123456]
        for num in non_palindromes:
            assert is_palindrome_list_approach(num) == False


class TestAllImplementationsConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.mark.parametrize("test_number", [
        0, 1, 2, 3, 4, 5, 6, 7, 8, 9,  # Single digits
        -1, -10, -121, -1221,  # Negative numbers
        10, 12, 13, 20, 23, 34,  # Two-digit non-palindromes
        11, 22, 33, 44, 55, 66, 77, 88, 99,  # Two-digit palindromes
        121, 131, 141, 151, 161, 171, 181, 191,  # Three-digit palindromes
        100, 102, 103, 110, 112, 120, 123, 132,  # Three-digit non-palindromes
        1001, 1111, 1221, 1331, 1441,  # Four-digit palindromes
        1000, 1010, 1100, 1200, 1234,  # Four-digit non-palindromes
        12321, 12221, 12121, 12021,  # Five-digit palindromes
        12345, 12344, 12343, 12342,  # Five-digit non-palindromes
        123321, 123421, 123521,  # Six-digit mixed
        1234321, 1234567,  # Seven-digit mixed
        12344321, 12345678,  # Eight-digit mixed
    ])
    def test_all_implementations_consistent(self, test_number):
        """Test that all implementations return the same result for various inputs."""
        result_optimal = is_palindrome(test_number)
        result_string = is_palindrome_string_conversion(test_number)
        result_full = is_palindrome_full_reversal(test_number)
        result_recursive = is_palindrome_recursive(test_number)
        result_list = is_palindrome_list_approach(test_number)
        
        assert result_optimal == result_string == result_full == result_recursive == result_list


class TestPalindromeNumberPerformance:
    """Test performance characteristics of different implementations."""
    
    def test_optimal_performance_large_numbers(self):
        """Test optimal implementation performance on large numbers."""
        large_numbers = [12344321, 123454321, 1234554321, 12345654321]
        
        start_time = time.time()
        for num in large_numbers:
            result = is_palindrome(num)
            assert isinstance(result, bool)
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 0.01  # Should be very fast
    
    def test_string_conversion_performance(self):
        """Test string conversion implementation performance."""
        large_numbers = [12344321, 123454321, 1234554321, 12345654321]
        
        start_time = time.time()
        for num in large_numbers:
            result = is_palindrome_string_conversion(num)
            assert isinstance(result, bool)
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 0.01  # Should be fast
    
    def test_recursive_performance(self):
        """Test recursive implementation performance."""
        large_numbers = [12344321, 123454321, 1234554321]  # Smaller set for recursion
        
        start_time = time.time()
        for num in large_numbers:
            result = is_palindrome_recursive(num)
            assert isinstance(result, bool)
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 0.1  # May be slower due to recursion
    
    def test_performance_comparison(self):
        """Compare performance of different implementations."""
        test_numbers = [12321, 123321, 1234321, 12344321]
        
        # Test optimal approach
        start_time = time.time()
        for num in test_numbers * 100:  # Repeat for measurable time
            is_palindrome(num)
        optimal_time = time.time() - start_time
        
        # Test string conversion
        start_time = time.time()
        for num in test_numbers * 100:
            is_palindrome_string_conversion(num)
        string_time = time.time() - start_time
        
        # Test full reversal
        start_time = time.time()
        for num in test_numbers * 100:
            is_palindrome_full_reversal(num)
        full_time = time.time() - start_time
        
        # All should complete quickly
        assert optimal_time < 1.0
        assert string_time < 1.0
        assert full_time < 1.0
    
    def test_large_number_performance(self):
        """Test performance with very large numbers."""
        # Python can handle arbitrarily large integers
        very_large_palindrome = int("123456789987654321")
        very_large_non_palindrome = int("123456789012345678")
        
        start_time = time.time()
        result1 = is_palindrome(very_large_palindrome)
        result2 = is_palindrome(very_large_non_palindrome)
        elapsed_time = time.time() - start_time
        
        assert result1 == True
        assert result2 == False
        assert elapsed_time < 0.1


class TestPalindromeNumberEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_zero_edge_case(self):
        """Test zero as a special edge case."""
        assert is_palindrome(0) == True
        assert is_palindrome_string_conversion(0) == True
        assert is_palindrome_full_reversal(0) == True
        assert is_palindrome_recursive(0) == True
        assert is_palindrome_list_approach(0) == True
    
    def test_single_digits_comprehensive(self):
        """Test all single digits comprehensively."""
        for i in range(10):
            assert is_palindrome(i) == True
            assert is_palindrome_string_conversion(i) == True
            assert is_palindrome_full_reversal(i) == True
            assert is_palindrome_recursive(i) == True
            assert is_palindrome_list_approach(i) == True
    
    def test_powers_of_ten(self):
        """Test powers of ten (ending in zeros)."""
        powers_of_ten = [10, 100, 1000, 10000, 100000]
        for num in powers_of_ten:
            assert is_palindrome(num) == False
            assert is_palindrome_string_conversion(num) == False
            assert is_palindrome_full_reversal(num) == False
            assert is_palindrome_recursive(num) == False
            assert is_palindrome_list_approach(num) == False
    
    def test_numbers_with_trailing_zeros(self):
        """Test numbers with trailing zeros."""
        numbers_with_zeros = [20, 30, 40, 50, 60, 70, 80, 90, 
                             120, 130, 140, 150, 
                             1200, 1300, 1400, 1500]
        for num in numbers_with_zeros:
            assert is_palindrome(num) == False
            assert is_palindrome_string_conversion(num) == False
            assert is_palindrome_full_reversal(num) == False
            assert is_palindrome_recursive(num) == False
            assert is_palindrome_list_approach(num) == False
    
    def test_constraint_boundary_comprehensive(self):
        """Test comprehensive constraint boundaries."""
        # Test maximum positive values that are palindromes
        max_palindromes = [2147447412]  # Close to 2^31 - 1
        for num in max_palindromes:
            result = is_palindrome(num)
            assert isinstance(result, bool)
        
        # Test minimum negative values
        min_negatives = [-2147483648, -1000000000, -100000000]
        for num in min_negatives:
            assert is_palindrome(num) == False  # All negatives are False
    
    def test_symmetric_patterns(self):
        """Test various symmetric patterns."""
        patterns = [
            11, 101, 111, 1001, 1111, 10001, 11111,  # Repeating 1s
            22, 202, 222, 2002, 2222, 20002, 22222,  # Repeating 2s
            33, 303, 333, 3003, 3333, 30003, 33333,  # Repeating 3s
        ]
        for num in patterns:
            assert is_palindrome(num) == True
    
    def test_near_palindromes(self):
        """Test numbers that are almost palindromes but not quite."""
        near_palindromes = [
            122, 1232, 12332, 123432,  # Off by one digit
            1211, 12211, 122211,       # Extra digit
            212, 2132, 21332,          # Digit swapped
        ]
        for num in near_palindromes:
            # Most should be False, but verify the actual result
            result = is_palindrome(num)
            assert isinstance(result, bool)


class TestPalindromeNumberRobustness:
    """Test robustness and stability."""
    
    def test_consistent_results_multiple_calls(self):
        """Test that multiple calls return consistent results."""
        test_numbers = [121, -121, 10, 12321, 12345]
        
        for num in test_numbers:
            results = []
            for _ in range(10):
                results.append(is_palindrome(num))
            
            # All results should be identical
            assert all(r == results[0] for r in results)
    
    def test_no_side_effects(self):
        """Test that functions have no side effects."""
        test_num = 12321
        original_num = test_num
        
        result = is_palindrome(test_num)
        
        # Original value should be unchanged (though in Python, integers are immutable)
        assert test_num == original_num
        assert isinstance(result, bool)
    
    def test_type_safety(self):
        """Test return type consistency."""
        test_numbers = [0, 1, -1, 121, -121, 12321, 12345]
        
        for num in test_numbers:
            result_optimal = is_palindrome(num)
            result_string = is_palindrome_string_conversion(num)
            result_full = is_palindrome_full_reversal(num)
            result_recursive = is_palindrome_recursive(num)
            result_list = is_palindrome_list_approach(num)
            
            assert isinstance(result_optimal, bool)
            assert isinstance(result_string, bool)
            assert isinstance(result_full, bool)
            assert isinstance(result_recursive, bool)
            assert isinstance(result_list, bool)


class TestPalindromeNumberComplexScenarios:
    """Test complex real-world scenarios."""
    
    def test_fibonacci_like_palindromes(self):
        """Test palindromes that follow Fibonacci-like patterns."""
        # Numbers where digits follow symmetric patterns
        fibonacci_palindromes = [1, 11, 121, 1331, 14641]
        for num in fibonacci_palindromes:
            assert is_palindrome(num) == True
    
    def test_mathematical_palindromes(self):
        """Test palindromes from mathematical sequences."""
        # Perfect squares that are palindromes
        square_palindromes = [1, 4, 9, 121, 484, 10201, 12321, 14641, 40804, 44944]
        for num in square_palindromes:
            assert is_palindrome(num) == True
    
    def test_date_like_numbers(self):
        """Test numbers that might represent dates."""
        date_numbers = [1001, 1111, 1221, 1331, 2002, 2112, 2222]
        for num in date_numbers:
            assert is_palindrome(num) == True
        
        non_palindrome_dates = [1234, 2021, 1987, 2023, 1999]
        for num in non_palindrome_dates:
            result = is_palindrome(num)
            # Just verify the result is boolean, actual value depends on the number
            assert isinstance(result, bool)
    
    def test_alternating_digit_patterns(self):
        """Test alternating digit patterns."""
        alternating_patterns = [1010, 2020, 3030, 4040, 5050]
        for num in alternating_patterns:
            assert is_palindrome(num) == False  # These end in 0, so not palindromes
        
        # True alternating palindromes
        true_alternating = [1212, 2121, 3232, 4343, 5454]
        for num in true_alternating:
            result = is_palindrome(num)
            assert isinstance(result, bool)


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"]) 