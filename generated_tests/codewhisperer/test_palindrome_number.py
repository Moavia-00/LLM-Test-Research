"""
Comprehensive pytest unit tests for palindrome_number.py

Tests cover:
- All code paths and edge cases
- Boundary conditions
- Performance considerations
- Error handling validation
- Multiple implementation variants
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


class TestPalindromeNumber:
    """Test suite for all palindrome number implementations."""
    
    # All implementations to test
    IMPLEMENTATIONS = [
        is_palindrome,
        is_palindrome_string_conversion,
        is_palindrome_full_reversal,
        is_palindrome_recursive,
        is_palindrome_list_approach
    ]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_basic_palindrome_examples(self, func: Callable):
        """Test basic palindrome examples from problem description."""
        assert func(121) == True
        assert func(-121) == False
        assert func(10) == False
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_single_digit_numbers(self, func: Callable):
        """Test single digit numbers (all should be palindromes)."""
        for i in range(10):
            assert func(i) == True, f"Single digit {i} should be palindrome"
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_negative_numbers(self, func: Callable):
        """Test negative numbers (all should be False)."""
        test_cases = [-1, -11, -121, -1221, -12321, -2**31]
        for num in test_cases:
            assert func(num) == False, f"Negative number {num} should not be palindrome"
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_two_digit_palindromes(self, func: Callable):
        """Test two digit palindromes."""
        palindromes = [11, 22, 33, 44, 55, 66, 77, 88, 99]
        for num in palindromes:
            assert func(num) == True, f"{num} should be palindrome"
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_two_digit_non_palindromes(self, func: Callable):
        """Test two digit non-palindromes."""
        non_palindromes = [10, 12, 13, 21, 23, 32, 45, 67, 89, 98]
        for num in non_palindromes:
            assert func(num) == False, f"{num} should not be palindrome"
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_three_digit_palindromes(self, func: Callable):
        """Test three digit palindromes."""
        palindromes = [101, 111, 121, 131, 141, 151, 161, 171, 181, 191,
                      202, 212, 222, 232, 242, 252, 262, 272, 282, 292,
                      313, 323, 333, 343, 353, 363, 373, 383, 393,
                      404, 414, 424, 434, 444, 454, 464, 474, 484, 494,
                      505, 515, 525, 535, 545, 555, 565, 575, 585, 595,
                      606, 616, 626, 636, 646, 656, 666, 676, 686, 696,
                      707, 717, 727, 737, 747, 757, 767, 777, 787, 797,
                      808, 818, 828, 838, 848, 858, 868, 878, 888, 898,
                      909, 919, 929, 939, 949, 959, 969, 979, 989, 999]
        
        for num in palindromes:
            assert func(num) == True, f"{num} should be palindrome"
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_three_digit_non_palindromes(self, func: Callable):
        """Test three digit non-palindromes."""
        non_palindromes = [100, 102, 103, 110, 112, 120, 123, 132, 200, 
                          210, 213, 231, 301, 310, 312, 321, 401, 410, 
                          412, 421, 501, 510, 512, 521, 601, 610, 612, 621]
        
        for num in non_palindromes:
            assert func(num) == False, f"{num} should not be palindrome"
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_four_digit_palindromes(self, func: Callable):
        """Test four digit palindromes."""
        palindromes = [1001, 1111, 1221, 1331, 1441, 1551, 1661, 1771, 1881, 1991,
                      2002, 2112, 2222, 2332, 2442, 2552, 2662, 2772, 2882, 2992,
                      3003, 3113, 3223, 3333, 3443, 3553, 3663, 3773, 3883, 3993,
                      4004, 4114, 4224, 4334, 4444, 4554, 4664, 4774, 4884, 4994,
                      5005, 5115, 5225, 5335, 5445, 5555, 5665, 5775, 5885, 5995,
                      6006, 6116, 6226, 6336, 6446, 6556, 6666, 6776, 6886, 6996,
                      7007, 7117, 7227, 7337, 7447, 7557, 7667, 7777, 7887, 7997,
                      8008, 8118, 8228, 8338, 8448, 8558, 8668, 8778, 8888, 8998,
                      9009, 9119, 9229, 9339, 9449, 9559, 9669, 9779, 9889, 9999]
        
        for num in palindromes:
            assert func(num) == True, f"{num} should be palindrome"
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_numbers_ending_in_zero(self, func: Callable):
        """Test numbers ending in zero (except 0 itself)."""
        non_palindromes = [10, 20, 30, 100, 110, 120, 200, 1000, 1010, 1100, 2000]
        for num in non_palindromes:
            assert func(num) == False, f"{num} ending in 0 should not be palindrome"
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_zero_special_case(self, func: Callable):
        """Test zero as special case (should be palindrome)."""
        assert func(0) == True, "0 should be palindrome"
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_large_palindromes(self, func: Callable):
        """Test large palindromic numbers."""
        large_palindromes = [
            12321, 123321, 1234321, 12344321, 123454321,
            1234554321, 12345654321, 123456654321, 1234567654321,
            12345678987654321
        ]
        
        for num in large_palindromes:
            assert func(num) == True, f"Large palindrome {num} should be True"
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_large_non_palindromes(self, func: Callable):
        """Test large non-palindromic numbers."""
        large_non_palindromes = [
            12345, 123456, 1234567, 12345678, 123456789,
            1234567890, 12345678901, 123456789012
        ]
        
        for num in large_non_palindromes:
            assert func(num) == False, f"Large non-palindrome {num} should be False"
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_boundary_values(self, func: Callable):
        """Test boundary values from constraints."""
        # Test maximum positive 32-bit integer
        max_int = 2**31 - 1  # 2147483647
        assert func(max_int) == False, "Max 32-bit int should not be palindrome"
        
        # Test minimum negative 32-bit integer
        min_int = -2**31  # -2147483648
        assert func(min_int) == False, "Min 32-bit int should not be palindrome"
        
        # Test some boundary palindromes
        assert func(1) == True
        assert func(2147447412) == True  # Large palindrome within bounds
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_edge_case_patterns(self, func: Callable):
        """Test specific edge case patterns."""
        # Numbers with repeated digits
        assert func(1111) == True
        assert func(2222) == True
        assert func(9999) == True
        
        # Numbers with alternating patterns
        assert func(1212) == False
        assert func(1313) == False
        assert func(2121) == False
        
        # Numbers with middle zeros
        assert func(10001) == True
        assert func(10101) == True
        assert func(20002) == True
    
    def test_return_type_consistency(self):
        """Test that all implementations return boolean values."""
        test_cases = [0, 1, 121, -121, 12321, 12345]
        
        for func in self.IMPLEMENTATIONS:
            for num in test_cases:
                result = func(num)
                assert isinstance(result, bool), f"{func.__name__} should return bool, got {type(result)}"


class TestPerformance:
    """Performance tests for palindrome implementations."""
    
    def test_performance_comparison(self):
        """Compare performance of different implementations."""
        test_numbers = [12321, 123454321, 1234567654321, 12345678987654321]
        
        results = {}
        
        for func in TestPalindromeNumber.IMPLEMENTATIONS:
            total_time = 0
            
            for _ in range(1000):  # Run multiple times for better measurement
                for num in test_numbers:
                    start_time = time.perf_counter()
                    func(num)
                    end_time = time.perf_counter()
                    total_time += end_time - start_time
            
            results[func.__name__] = total_time
        
        # All implementations should complete in reasonable time
        for func_name, duration in results.items():
            assert duration < 1.0, f"{func_name} took too long: {duration:.4f}s"
    
    def test_large_number_performance(self):
        """Test performance with very large numbers."""
        large_palindrome = int("1" + "23456789" * 10 + "987654321" * 10 + "1")
        large_non_palindrome = int("1" + "23456789" * 20)
        
        for func in TestPalindromeNumber.IMPLEMENTATIONS:
            start_time = time.perf_counter()
            func(large_palindrome)
            func(large_non_palindrome)
            end_time = time.perf_counter()
            
            duration = end_time - start_time
            assert duration < 0.1, f"{func.__name__} took too long with large numbers: {duration:.4f}s"
    
    def test_logarithmic_time_complexity(self):
        """Test that implementations have logarithmic time complexity."""
        # Test with numbers of different digit lengths
        test_cases = [
            (12321, 5),      # 5 digits
            (1234554321, 10), # 10 digits
            (123456787654321, 15) # 15 digits
        ]
        
        for func in TestPalindromeNumber.IMPLEMENTATIONS:
            times = []
            
            for num, digits in test_cases:
                start_time = time.perf_counter()
                for _ in range(1000):  # Multiple runs for better measurement
                    func(num)
                end_time = time.perf_counter()
                times.append(end_time - start_time)
            
            # Time should not increase dramatically with digit count
            # (allowing for some variance in measurement and recursion overhead)
            if times[0] > 0:
                ratio = times[2] / times[0]
                # Recursive implementation may have higher overhead
                max_ratio = 10 if 'recursive' in func.__name__ else 5
                assert ratio < max_ratio, f"{func.__name__} time complexity may not be logarithmic: ratio={ratio:.2f}"


class TestErrorHandling:
    """Error handling and edge case tests."""
    
    def test_none_input_handling(self):
        """Test handling of None input."""
        for func in TestPalindromeNumber.IMPLEMENTATIONS:
            try:
                result = func(None)
                # If no exception, the function should handle None gracefully
                assert isinstance(result, bool) or result is None
            except (TypeError, AttributeError):
                # Expected behavior for functions that don't handle None
                pass
    
    def test_string_input_handling(self):
        """Test handling of string input."""
        for func in TestPalindromeNumber.IMPLEMENTATIONS:
            try:
                result = func("121")
                # If no exception, check if result makes sense
                assert isinstance(result, bool)
            except (TypeError, ValueError, AttributeError):
                # Expected behavior for functions that don't handle strings
                pass
    
    def test_float_input_handling(self):
        """Test handling of float input."""
        for func in TestPalindromeNumber.IMPLEMENTATIONS:
            try:
                result = func(121.0)
                # If no exception, check if result makes sense
                assert isinstance(result, bool)
            except (TypeError, ValueError, AttributeError):
                # Expected behavior for functions that don't handle floats
                pass
    
    def test_boolean_input_handling(self):
        """Test handling of boolean input."""
        for func in TestPalindromeNumber.IMPLEMENTATIONS:
            # In Python, bool is a subclass of int, so this might work
            # but we should test the behavior
            try:
                result = func(True)
                assert isinstance(result, bool)
                result = func(False)
                assert isinstance(result, bool)
            except TypeError:
                # If the function explicitly rejects boolean input, that's also valid
                pass


class TestAlgorithmSpecificCases:
    """Tests for algorithm-specific edge cases."""
    
    def test_half_reversal_algorithm_edge_cases(self):
        """Test edge cases specific to half-reversal algorithm."""
        # Test cases where reversed_half might equal or exceed x
        test_cases = [
            (1, True),      # Single digit
            (11, True),     # Even palindrome
            (121, True),    # Odd palindrome
            (1221, True),   # Even palindrome
            (12321, True),  # Odd palindrome
            (123321, True), # Even palindrome
        ]
        
        for num, expected in test_cases:
            assert is_palindrome(num) == expected, f"Half-reversal failed for {num}"
    
    def test_string_conversion_edge_cases(self):
        """Test edge cases specific to string conversion algorithm."""
        # Test very large numbers that might cause string operation issues
        large_num = 123456789012345  # Large non-palindrome
        assert is_palindrome_string_conversion(large_num) == False
        
        # Test palindromic large number
        large_palindrome = 123454321  # Large palindrome
        assert is_palindrome_string_conversion(large_palindrome) == True
        
        # Test very large palindrome
        large_palindrome_str = "1" + "0" * 8 + "1"  # 1000000001
        large_palindrome = int(large_palindrome_str)
        assert is_palindrome_string_conversion(large_palindrome) == True
    
    def test_recursive_algorithm_depth(self):
        """Test recursive algorithm with numbers that might cause deep recursion."""
        # Test with reasonably large palindrome to check recursion depth
        large_palindrome = 123454321
        assert is_palindrome_recursive(large_palindrome) == True
        
        # Test with large non-palindrome
        large_non_palindrome = 123456789
        assert is_palindrome_recursive(large_non_palindrome) == False
    
    def test_list_approach_edge_cases(self):
        """Test edge cases specific to list approach."""
        # Test with zero (special case in list approach)
        assert is_palindrome_list_approach(0) == True
        
        # Test with single digit
        assert is_palindrome_list_approach(5) == True
        
        # Test with large palindrome
        assert is_palindrome_list_approach(1234554321) == True


class TestConsistencyAcrossImplementations:
    """Test consistency across all implementations."""
    
    def test_consistency_comprehensive(self):
        """Test that all implementations give consistent results."""
        test_cases = [
            0, 1, 5, 9, 10, 11, 12, 21, 99, 100, 101, 110, 111, 121, 
            131, 141, 151, 161, 171, 181, 191, 200, 202, 212, 222,
            1001, 1111, 1221, 1331, 2002, 2112, 2222, 3003, 3113,
            10001, 10101, 11011, 11111, 12121, 12321, 13231, 13331,
            -1, -11, -121, -1221, -12321,
            12345, 123456, 1234567, 12345678, 123456789,
            2147447412, 1234554321, 12345654321
        ]
        
        for num in test_cases:
            results = []
            for func in TestPalindromeNumber.IMPLEMENTATIONS:
                results.append(func(num))
            
            # All implementations should give the same result
            assert all(r == results[0] for r in results), \
                f"Inconsistent results for {num}: {dict(zip([f.__name__ for f in TestPalindromeNumber.IMPLEMENTATIONS], results))}"
    
    def test_boundary_consistency(self):
        """Test consistency at boundary values."""
        boundary_cases = [
            -2**31, -2**31 + 1, -1, 0, 1, 2**31 - 2, 2**31 - 1
        ]
        
        for num in boundary_cases:
            results = []
            for func in TestPalindromeNumber.IMPLEMENTATIONS:
                try:
                    results.append(func(num))
                except (OverflowError, RecursionError):
                    # Some implementations might have limitations
                    results.append(None)
            
            # Filter out None results and check consistency of valid results
            valid_results = [r for r in results if r is not None]
            if len(valid_results) > 1:
                assert all(r == valid_results[0] for r in valid_results), \
                    f"Inconsistent valid results for {num}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])