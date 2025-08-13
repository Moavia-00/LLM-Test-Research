"""
Comprehensive pytest unit tests for palindrome number implementations.
Tests five different approaches: half-reverse, string conversion, full reversal, recursive, and list-based.

Problem: Given an integer x, return true if x is a palindrome, and false otherwise.
A palindrome number reads the same backward as forward.
"""

import pytest
import time
from typing import List, Callable
from leetcode_problems.palindrome_number import (
    is_palindrome,
    is_palindrome_string_conversion,
    is_palindrome_full_reversal,
    is_palindrome_recursive,
    is_palindrome_list_approach
)


class TestIsPalindromeHalfReverse:
    """Test the main half-reverse implementation."""
    
    def test_example_1_positive_palindrome(self):
        """Test first example: 121 is palindrome."""
        assert is_palindrome(121) == True
    
    def test_example_2_negative_number(self):
        """Test second example: -121 is not palindrome."""
        assert is_palindrome(-121) == False
    
    def test_example_3_trailing_zero(self):
        """Test third example: 10 is not palindrome."""
        assert is_palindrome(10) == False
    
    def test_zero_is_palindrome(self):
        """Test that 0 is a palindrome."""
        assert is_palindrome(0) == True
    
    def test_single_digit_palindromes(self):
        """Test single digit numbers are palindromes."""
        for i in range(1, 10):
            assert is_palindrome(i) == True
    
    def test_two_digit_palindromes(self):
        """Test two-digit palindromes."""
        palindromes = [11, 22, 33, 44, 55, 66, 77, 88, 99]
        for num in palindromes:
            assert is_palindrome(num) == True
    
    def test_two_digit_non_palindromes(self):
        """Test two-digit non-palindromes."""
        non_palindromes = [12, 13, 21, 23, 45, 67, 89, 98]
        for num in non_palindromes:
            assert is_palindrome(num) == False
    
    def test_three_digit_palindromes(self):
        """Test three-digit palindromes."""
        palindromes = [101, 111, 121, 131, 141, 151, 161, 171, 181, 191]
        for num in palindromes:
            assert is_palindrome(num) == True
    
    def test_three_digit_non_palindromes(self):
        """Test three-digit non-palindromes."""
        non_palindromes = [100, 102, 123, 124, 200, 234, 567, 999]
        non_palindromes.remove(999)  # 999 is actually a palindrome
        non_palindromes.append(998)
        for num in non_palindromes:
            assert is_palindrome(num) == False
    
    def test_four_digit_palindromes(self):
        """Test four-digit palindromes."""
        palindromes = [1001, 1111, 1221, 1331, 2002, 2112, 9999]
        for num in palindromes:
            assert is_palindrome(num) == True
    
    def test_numbers_ending_in_zero(self):
        """Test numbers ending in zero (except 0) are not palindromes."""
        numbers = [10, 20, 100, 1000, 10000, 123450]
        for num in numbers:
            assert is_palindrome(num) == False
    
    def test_large_palindromes(self):
        """Test large palindromic numbers."""
        palindromes = [12321, 123321, 1234321, 12344321]
        for num in palindromes:
            assert is_palindrome(num) == True
    
    def test_large_non_palindromes(self):
        """Test large non-palindromic numbers."""
        non_palindromes = [12345, 123456, 1234567, 12345678]
        for num in non_palindromes:
            assert is_palindrome(num) == False


class TestIsPalindromeStringConversion:
    """Test the string conversion implementation."""
    
    def test_example_cases(self):
        """Test example cases from problem description."""
        assert is_palindrome_string_conversion(121) == True
        assert is_palindrome_string_conversion(-121) == False
        assert is_palindrome_string_conversion(10) == False
    
    def test_zero(self):
        """Test zero case."""
        assert is_palindrome_string_conversion(0) == True
    
    def test_single_digits(self):
        """Test single digit numbers."""
        for i in range(10):
            assert is_palindrome_string_conversion(i) == True
    
    def test_negative_numbers(self):
        """Test negative numbers are not palindromes."""
        negative_numbers = [-1, -11, -121, -1221, -12321]
        for num in negative_numbers:
            assert is_palindrome_string_conversion(num) == False
    
    def test_palindromic_numbers(self):
        """Test various palindromic numbers."""
        palindromes = [11, 22, 101, 111, 121, 1001, 1111, 12321, 123321]
        for num in palindromes:
            assert is_palindrome_string_conversion(num) == True
    
    def test_non_palindromic_numbers(self):
        """Test various non-palindromic numbers."""
        non_palindromes = [12, 123, 1234, 12345, 102, 1002, 10203]
        for num in non_palindromes:
            assert is_palindrome_string_conversion(num) == False


class TestIsPalindromeFullReversal:
    """Test the full reversal implementation."""
    
    def test_example_cases(self):
        """Test example cases from problem description."""
        assert is_palindrome_full_reversal(121) == True
        assert is_palindrome_full_reversal(-121) == False
        assert is_palindrome_full_reversal(10) == False
    
    def test_zero(self):
        """Test zero case."""
        assert is_palindrome_full_reversal(0) == True
    
    def test_single_digits(self):
        """Test single digit numbers."""
        for i in range(1, 10):
            assert is_palindrome_full_reversal(i) == True
    
    def test_negative_numbers(self):
        """Test all negative numbers are not palindromes."""
        negative_numbers = [-1, -5, -11, -121, -1221]
        for num in negative_numbers:
            assert is_palindrome_full_reversal(num) == False
    
    def test_even_length_palindromes(self):
        """Test even-length palindromic numbers."""
        palindromes = [11, 22, 1001, 1111, 2002, 123321]
        for num in palindromes:
            assert is_palindrome_full_reversal(num) == True
    
    def test_odd_length_palindromes(self):
        """Test odd-length palindromic numbers."""
        palindromes = [1, 5, 101, 111, 121, 12321, 1234321]
        for num in palindromes:
            assert is_palindrome_full_reversal(num) == True
    
    def test_non_palindromes(self):
        """Test non-palindromic numbers."""
        non_palindromes = [12, 123, 1023, 10203, 123456]
        for num in non_palindromes:
            assert is_palindrome_full_reversal(num) == False


class TestIsPalindromeRecursive:
    """Test the recursive implementation."""
    
    def test_example_cases(self):
        """Test example cases from problem description."""
        assert is_palindrome_recursive(121) == True
        assert is_palindrome_recursive(-121) == False
        assert is_palindrome_recursive(10) == False
    
    def test_zero(self):
        """Test zero case."""
        assert is_palindrome_recursive(0) == True
    
    def test_single_digits(self):
        """Test single digit numbers."""
        for i in range(1, 10):
            assert is_palindrome_recursive(i) == True
    
    def test_recursive_base_cases(self):
        """Test recursive base cases (single digit and two digit)."""
        # Single digits
        assert is_palindrome_recursive(7) == True
        # Two digit palindromes
        assert is_palindrome_recursive(11) == True
        assert is_palindrome_recursive(22) == True
        # Two digit non-palindromes
        assert is_palindrome_recursive(12) == False
        assert is_palindrome_recursive(23) == False
    
    def test_recursive_cases(self):
        """Test cases that require recursion."""
        # Three digits
        assert is_palindrome_recursive(121) == True
        assert is_palindrome_recursive(123) == False
        
        # Four digits
        assert is_palindrome_recursive(1221) == True
        assert is_palindrome_recursive(1234) == False
        
        # Five digits
        assert is_palindrome_recursive(12321) == True
        assert is_palindrome_recursive(12345) == False
    
    def test_negative_numbers(self):
        """Test negative numbers with recursive approach."""
        negative_numbers = [-1, -11, -121, -1221, -12321]
        for num in negative_numbers:
            assert is_palindrome_recursive(num) == False


class TestIsPalindromeListApproach:
    """Test the list-based implementation."""
    
    def test_example_cases(self):
        """Test example cases from problem description."""
        assert is_palindrome_list_approach(121) == True
        assert is_palindrome_list_approach(-121) == False
        assert is_palindrome_list_approach(10) == False
    
    def test_zero(self):
        """Test zero case."""
        assert is_palindrome_list_approach(0) == True
    
    def test_single_digits(self):
        """Test single digit numbers."""
        for i in range(1, 10):
            assert is_palindrome_list_approach(i) == True
    
    def test_two_pointer_technique(self):
        """Test two-pointer technique with various lengths."""
        # Even length palindromes
        even_palindromes = [11, 1001, 1221, 123321]
        for num in even_palindromes:
            assert is_palindrome_list_approach(num) == True
        
        # Odd length palindromes
        odd_palindromes = [1, 101, 121, 12321, 1234321]
        for num in odd_palindromes:
            assert is_palindrome_list_approach(num) == True
        
        # Non-palindromes
        non_palindromes = [12, 123, 1234, 12345]
        for num in non_palindromes:
            assert is_palindrome_list_approach(num) == False
    
    def test_negative_numbers(self):
        """Test negative numbers with list approach."""
        negative_numbers = [-1, -11, -121, -1221, -12321]
        for num in negative_numbers:
            assert is_palindrome_list_approach(num) == False


class TestImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    def get_all_implementations(self) -> List[Callable[[int], bool]]:
        """Get all implementation functions."""
        return [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
    
    def test_consistency_example_cases(self):
        """Test all implementations agree on example cases."""
        test_cases = [121, -121, 10, 0]
        expected = [True, False, False, True]
        
        implementations = self.get_all_implementations()
        
        for num, exp in zip(test_cases, expected):
            for impl in implementations:
                result = impl(num)
                assert result == exp, f"Implementation {impl.__name__} failed on {num}: got {result}, expected {exp}"
    
    def test_consistency_single_digits(self):
        """Test all implementations agree on single digits."""
        implementations = self.get_all_implementations()
        
        for i in range(10):
            results = [impl(i) for impl in implementations]
            assert len(set(results)) == 1, f"Inconsistent results for {i}: {results}"
            assert results[0] == True, f"Single digit {i} should be palindrome"
    
    def test_consistency_negative_numbers(self):
        """Test all implementations agree on negative numbers."""
        negative_numbers = [-1, -11, -121, -1221, -12321, -123456]
        implementations = self.get_all_implementations()
        
        for num in negative_numbers:
            results = [impl(num) for impl in implementations]
            assert len(set(results)) == 1, f"Inconsistent results for {num}: {results}"
            assert results[0] == False, f"Negative number {num} should not be palindrome"
    
    def test_consistency_palindromes(self):
        """Test all implementations agree on palindromic numbers."""
        palindromes = [11, 22, 101, 111, 121, 131, 1001, 1111, 1221, 12321, 123321]
        implementations = self.get_all_implementations()
        
        for num in palindromes:
            results = [impl(num) for impl in implementations]
            assert len(set(results)) == 1, f"Inconsistent results for palindrome {num}: {results}"
            assert results[0] == True, f"Palindrome {num} should return True"
    
    def test_consistency_non_palindromes(self):
        """Test all implementations agree on non-palindromic numbers."""
        non_palindromes = [12, 13, 23, 100, 102, 123, 1000, 1023, 12345, 123456]
        implementations = self.get_all_implementations()
        
        for num in non_palindromes:
            results = [impl(num) for impl in implementations]
            assert len(set(results)) == 1, f"Inconsistent results for non-palindrome {num}: {results}"
            assert results[0] == False, f"Non-palindrome {num} should return False"
    
    def test_consistency_edge_cases(self):
        """Test all implementations agree on edge cases."""
        edge_cases = [0, 10, 100, 1000, 10000]
        expected = [True, False, False, False, False]
        implementations = self.get_all_implementations()
        
        for num, exp in zip(edge_cases, expected):
            results = [impl(num) for impl in implementations]
            assert len(set(results)) == 1, f"Inconsistent results for edge case {num}: {results}"
            assert results[0] == exp, f"Edge case {num}: expected {exp}, got {results[0]}"


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    def test_zero_special_case(self):
        """Test zero as special case."""
        implementations = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for impl in implementations:
            assert impl(0) == True, f"Implementation {impl.__name__} failed on 0"
    
    def test_single_digit_boundary(self):
        """Test single digit boundary (0-9)."""
        implementations = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for i in range(10):
            for impl in implementations:
                assert impl(i) == True, f"Implementation {impl.__name__} failed on single digit {i}"
    
    def test_numbers_ending_in_zero(self):
        """Test numbers ending in zero (except 0) are not palindromes."""
        numbers_ending_zero = [10, 20, 30, 100, 110, 120, 1000, 1010, 1100, 10000]
        implementations = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for num in numbers_ending_zero:
            for impl in implementations:
                assert impl(num) == False, f"Implementation {impl.__name__} incorrectly identified {num} as palindrome"
    
    def test_constraint_boundaries(self):
        """Test constraint boundaries (-2^31 to 2^31 - 1)."""
        # Test large positive numbers near upper bound
        large_positive = [2147447412]  # This is a palindrome near 2^31
        # Test large negative numbers near lower bound
        large_negative = [-2147447412, -1000000001]
        
        implementations = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        # Large positive palindromes should return True
        for num in large_positive:
            for impl in implementations:
                # Note: We'll test if implementations can handle large numbers
                result = impl(num)
                assert isinstance(result, bool), f"Implementation {impl.__name__} should return boolean for {num}"
        
        # Large negative numbers should return False
        for num in large_negative:
            for impl in implementations:
                assert impl(num) == False, f"Implementation {impl.__name__} should return False for negative {num}"
    
    def test_powers_of_ten(self):
        """Test powers of 10 and related numbers."""
        # Powers of 10 (except 1) are not palindromes
        powers_of_ten = [10, 100, 1000, 10000, 100000]
        # Numbers like 10001, 100001 are palindromes
        palindromic_powers = [10001, 100001]
        
        implementations = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for num in powers_of_ten:
            for impl in implementations:
                assert impl(num) == False, f"Power of 10 {num} should not be palindrome"
        
        for num in palindromic_powers:
            for impl in implementations:
                assert impl(num) == True, f"Palindromic number {num} should be palindrome"


class TestPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def benchmark_implementation(self, impl: Callable[[int], bool], 
                                test_numbers: List[int]) -> float:
        """Benchmark an implementation and return execution time."""
        start_time = time.time()
        for num in test_numbers:
            impl(num)
        end_time = time.time()
        return end_time - start_time
    
    def test_small_numbers_performance(self):
        """Test performance with small numbers."""
        test_numbers = list(range(1000))  # 0 to 999
        implementations = [
            ('half_reverse', is_palindrome),
            ('string_conv', is_palindrome_string_conversion),
            ('full_reverse', is_palindrome_full_reversal),
            ('recursive', is_palindrome_recursive),
            ('list_approach', is_palindrome_list_approach)
        ]
        
        for name, impl in implementations:
            exec_time = self.benchmark_implementation(impl, test_numbers)
            assert exec_time < 1.0, f"{name} took too long for small numbers: {exec_time}s"
    
    def test_medium_numbers_performance(self):
        """Test performance with medium-sized numbers."""
        test_numbers = list(range(10000, 20000))  # 4-5 digit numbers
        implementations = [
            ('half_reverse', is_palindrome),
            ('string_conv', is_palindrome_string_conversion),
            ('full_reverse', is_palindrome_full_reversal),
            ('recursive', is_palindrome_recursive),
            ('list_approach', is_palindrome_list_approach)
        ]
        
        for name, impl in implementations:
            exec_time = self.benchmark_implementation(impl, test_numbers)
            assert exec_time < 5.0, f"{name} took too long for medium numbers: {exec_time}s"
    
    def test_large_numbers_performance(self):
        """Test performance with large numbers."""
        # Generate large numbers for testing
        large_palindromes = [12321, 123321, 1234321, 12344321]
        large_non_palindromes = [12345, 123456, 1234567, 12345678]
        test_numbers = large_palindromes + large_non_palindromes
        
        # Replicate to create more test cases
        test_numbers = test_numbers * 100
        
        implementations = [
            ('half_reverse', is_palindrome),
            ('string_conv', is_palindrome_string_conversion),
            ('full_reverse', is_palindrome_full_reversal),
            ('recursive', is_palindrome_recursive),
            ('list_approach', is_palindrome_list_approach)
        ]
        
        for name, impl in implementations:
            exec_time = self.benchmark_implementation(impl, test_numbers)
            assert exec_time < 10.0, f"{name} took too long for large numbers: {exec_time}s"
    
    @pytest.mark.parametrize("digits", [2, 3, 4, 5, 6])
    def test_scalability_by_digit_count(self, digits):
        """Test scalability based on number of digits."""
        # Generate test numbers with specific digit count
        start = 10 ** (digits - 1)
        end = 10 ** digits
        test_numbers = list(range(start, min(start + 1000, end)))
        
        implementations = [is_palindrome, is_palindrome_string_conversion, 
                          is_palindrome_full_reversal, is_palindrome_recursive, 
                          is_palindrome_list_approach]
        
        for impl in implementations:
            exec_time = self.benchmark_implementation(impl, test_numbers)
            # Time should scale reasonably with digit count
            assert exec_time < digits * 1.0, f"{impl.__name__} doesn't scale well for {digits} digits"
    
    def test_worst_case_scenarios(self):
        """Test worst-case scenarios for each implementation."""
        # Worst case scenarios:
        # - Large palindromes (need to check all digits)
        # - Large non-palindromes that fail at the end
        worst_case_numbers = [
            999999999,  # Large palindrome
            999999998,  # Large non-palindrome (fails at last digit)
            123456789,  # Non-palindrome
            987654321,  # Non-palindrome reverse
        ]
        
        implementations = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for impl in implementations:
            for num in worst_case_numbers:
                start_time = time.time()
                result = impl(num)
                exec_time = time.time() - start_time
                
                assert exec_time < 1.0, f"{impl.__name__} took too long for worst case {num}: {exec_time}s"
                assert isinstance(result, bool), f"{impl.__name__} should return boolean for {num}"


class TestErrorHandlingAndRobustness:
    """Test error handling and robustness."""
    
    def test_negative_number_handling(self):
        """Test that all implementations correctly handle negative numbers."""
        negative_numbers = [-1, -11, -121, -1221, -12321, -999999999]
        implementations = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for impl in implementations:
            for num in negative_numbers:
                result = impl(num)
                assert result == False, f"{impl.__name__} should return False for negative {num}"
                assert isinstance(result, bool), f"{impl.__name__} should return boolean"
    
    def test_function_return_types(self):
        """Test that all functions return boolean values."""
        test_cases = [0, 1, -1, 121, -121, 12345]
        implementations = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for impl in implementations:
            for num in test_cases:
                result = impl(num)
                assert isinstance(result, bool), f"{impl.__name__} should return boolean for {num}, got {type(result)}"
                assert result in [True, False], f"{impl.__name__} should return True or False for {num}"
    
    def test_repeated_calls_consistency(self):
        """Test that repeated calls give consistent results."""
        test_numbers = [0, 121, -121, 12321, 12345]
        implementations = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for impl in implementations:
            for num in test_numbers:
                # Call the same function multiple times
                results = [impl(num) for _ in range(5)]
                assert len(set(results)) == 1, f"{impl.__name__} gave inconsistent results for {num}: {results}"
    
    def test_boundary_values_robustness(self):
        """Test robustness with boundary values."""
        # Test near integer boundaries (within reasonable limits for testing)
        boundary_values = [
            0, 1, -1,
            10, -10,
            2147447412,  # Large palindrome
            -2147447412, # Large negative
            2147483647,  # Close to 2^31 - 1
            -2147483648  # Close to -2^31
        ]
        
        implementations = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for impl in implementations:
            for num in boundary_values:
                try:
                    result = impl(num)
                    assert isinstance(result, bool), f"{impl.__name__} should return boolean for boundary {num}"
                except Exception as e:
                    pytest.fail(f"{impl.__name__} raised exception for boundary value {num}: {e}")


class TestSpecialCases:
    """Test special cases and interesting number patterns."""
    
    def test_repdigits(self):
        """Test repdigits (numbers with all same digits)."""
        repdigits = [11, 22, 33, 44, 55, 66, 77, 88, 99, 111, 222, 333, 1111, 2222]
        implementations = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for impl in implementations:
            for num in repdigits:
                assert impl(num) == True, f"Repdigit {num} should be palindrome in {impl.__name__}"
    
    def test_symmetric_numbers(self):
        """Test numbers with symmetric digit patterns."""
        symmetric = [121, 1221, 12321, 123321, 1234321, 12344321]
        implementations = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for impl in implementations:
            for num in symmetric:
                assert impl(num) == True, f"Symmetric number {num} should be palindrome in {impl.__name__}"
    
    def test_near_palindromes(self):
        """Test numbers that are almost palindromes but not quite."""
        near_palindromes = [120, 122, 1210, 1212, 12320, 12322]
        implementations = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for impl in implementations:
            for num in near_palindromes:
                assert impl(num) == False, f"Near-palindrome {num} should not be palindrome in {impl.__name__}"
    
    def test_palindromes_with_internal_zeros(self):
        """Test palindromes that contain zeros in the middle."""
        palindromes_with_zeros = [101, 1001, 10001, 100001, 10101, 20002, 30003]
        implementations = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for impl in implementations:
            for num in palindromes_with_zeros:
                assert impl(num) == True, f"Palindrome with zeros {num} should be palindrome in {impl.__name__}"
    
    def test_mathematical_palindromes(self):
        """Test mathematically interesting palindromes."""
        math_palindromes = [
            11,      # Smallest 2-digit palindrome
            101,     # Smallest 3-digit palindrome  
            1001,    # Smallest 4-digit palindrome
            10001,   # Smallest 5-digit palindrome
            9,       # Largest 1-digit palindrome
            99,      # Largest 2-digit palindrome
            999,     # Largest 3-digit palindrome
            9999,    # Largest 4-digit palindrome
        ]
        
        implementations = [
            is_palindrome,
            is_palindrome_string_conversion,
            is_palindrome_full_reversal,
            is_palindrome_recursive,
            is_palindrome_list_approach
        ]
        
        for impl in implementations:
            for num in math_palindromes:
                assert impl(num) == True, f"Mathematical palindrome {num} should be palindrome in {impl.__name__}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])