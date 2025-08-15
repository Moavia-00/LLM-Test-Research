"""
Comprehensive pytest unit tests for plus_one.py

This test suite provides complete coverage of the plus one algorithm
including edge cases, boundary conditions, performance considerations, and
error handling validation.

The algorithm increments a large integer represented as a list of digits by one,
with three different implementation approaches tested.
"""

import pytest
import time
from typing import List
from leetcode_problems.plus_one import plus_one, plus_one_alternative, plus_one_string_conversion


class TestPlusOneCore:
    """Test cases for the core plus_one functionality."""
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [1,2,3] -> [1,2,4]."""
        result = plus_one([1, 2, 3])
        expected = [1, 2, 4]
        assert result == expected, f"plus_one([1,2,3]) should be [1,2,4], got {result}"
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [4,3,2,1] -> [4,3,2,2]."""
        result = plus_one([4, 3, 2, 1])
        expected = [4, 3, 2, 2]
        assert result == expected, f"plus_one([4,3,2,1]) should be [4,3,2,2], got {result}"
    
    def test_leetcode_example_3(self):
        """Test LeetCode example 3: [9] -> [1,0]."""
        result = plus_one([9])
        expected = [1, 0]
        assert result == expected, f"plus_one([9]) should be [1,0], got {result}"
    
    def test_single_digit_no_carry(self):
        """Test single digit cases that don't require carry."""
        test_cases = [
            ([0], [1]),
            ([1], [2]),
            ([5], [6]),
            ([8], [9])
        ]
        
        for input_digits, expected in test_cases:
            result = plus_one(input_digits)
            assert result == expected, f"plus_one({input_digits}) should be {expected}, got {result}"
    
    def test_single_digit_with_carry(self):
        """Test single digit that requires carry (9 -> 10)."""
        result = plus_one([9])
        expected = [1, 0]
        assert result == expected, f"plus_one([9]) should be [1,0], got {result}"
    
    def test_multiple_digits_no_carry(self):
        """Test multiple digit numbers with no carry propagation."""
        test_cases = [
            ([1, 2], [1, 3]),
            ([5, 7, 8], [5, 7, 9]),
            ([1, 0, 5], [1, 0, 6]),
            ([9, 8, 7], [9, 8, 8])
        ]
        
        for input_digits, expected in test_cases:
            result = plus_one(input_digits)
            assert result == expected, f"plus_one({input_digits}) should be {expected}, got {result}"
    
    def test_partial_carry_propagation(self):
        """Test cases where carry propagates through some but not all digits."""
        test_cases = [
            ([1, 9], [2, 0]),           # Carry through one digit
            ([1, 9, 9], [2, 0, 0]),     # Carry through two digits
            ([5, 9, 9, 9], [6, 0, 0, 0]),  # Carry through three digits
            ([1, 2, 9], [1, 3, 0]),     # Carry stops at middle
            ([9, 8, 9], [9, 9, 0])      # Carry stops at second digit
        ]
        
        for input_digits, expected in test_cases:
            result = plus_one(input_digits)
            assert result == expected, f"plus_one({input_digits}) should be {expected}, got {result}"
    
    def test_full_carry_propagation(self):
        """Test cases where carry propagates through all digits."""
        test_cases = [
            ([9, 9], [1, 0, 0]),
            ([9, 9, 9], [1, 0, 0, 0]),
            ([9, 9, 9, 9], [1, 0, 0, 0, 0]),
            ([9, 9, 9, 9, 9], [1, 0, 0, 0, 0, 0])
        ]
        
        for input_digits, expected in test_cases:
            result = plus_one(input_digits)
            assert result == expected, f"plus_one({input_digits}) should be {expected}, got {result}"
    
    def test_numbers_with_zeros(self):
        """Test numbers containing zeros."""
        test_cases = [
            ([1, 0], [1, 1]),
            ([1, 0, 0], [1, 0, 1]),
            ([2, 0, 3], [2, 0, 4]),
            ([1, 0, 9], [1, 1, 0]),
            ([1, 0, 0, 9], [1, 0, 1, 0])
        ]
        
        for input_digits, expected in test_cases:
            result = plus_one(input_digits)
            assert result == expected, f"plus_one({input_digits}) should be {expected}, got {result}"


class TestPlusOneAlternative:
    """Test cases for the alternative plus_one implementation."""
    
    def test_alternative_basic_cases(self):
        """Test basic cases with alternative implementation."""
        test_cases = [
            ([1, 2, 3], [1, 2, 4]),
            ([4, 3, 2, 1], [4, 3, 2, 2]),
            ([9], [1, 0]),
            ([9, 9], [1, 0, 0]),
            ([0], [1])
        ]
        
        for input_digits, expected in test_cases:
            result = plus_one_alternative(input_digits)
            assert result == expected, f"plus_one_alternative({input_digits}) should be {expected}, got {result}"
    
    def test_alternative_carry_handling(self):
        """Test carry handling in alternative implementation."""
        test_cases = [
            ([1, 9, 9], [2, 0, 0]),
            ([9, 8, 9], [9, 9, 0]),
            ([5, 9, 9, 9], [6, 0, 0, 0])
        ]
        
        for input_digits, expected in test_cases:
            result = plus_one_alternative(input_digits)
            assert result == expected, f"plus_one_alternative({input_digits}) should be {expected}, got {result}"
    
    def test_alternative_input_preservation(self):
        """Test that alternative implementation doesn't modify original input."""
        original = [1, 2, 3]
        original_copy = original[:]
        result = plus_one_alternative(original)
        
        # Original should be unchanged
        assert original == original_copy, f"Original input should not be modified"
        assert result == [1, 2, 4], f"Result should be correct"
        assert result is not original, f"Result should be a new list"


class TestPlusOneStringConversion:
    """Test cases for the string conversion implementation."""
    
    def test_string_conversion_basic_cases(self):
        """Test basic cases with string conversion implementation."""
        test_cases = [
            ([1, 2, 3], [1, 2, 4]),
            ([4, 3, 2, 1], [4, 3, 2, 2]),
            ([9], [1, 0]),
            ([9, 9], [1, 0, 0]),
            ([0], [1])
        ]
        
        for input_digits, expected in test_cases:
            result = plus_one_string_conversion(input_digits)
            assert result == expected, f"plus_one_string_conversion({input_digits}) should be {expected}, got {result}"
    
    def test_string_conversion_large_numbers(self):
        """Test string conversion with larger numbers."""
        test_cases = [
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 6]),
            ([9, 8, 7, 6, 5], [9, 8, 7, 6, 6]),
            ([1, 0, 0, 0, 0], [1, 0, 0, 0, 1])
        ]
        
        for input_digits, expected in test_cases:
            result = plus_one_string_conversion(input_digits)
            assert result == expected, f"plus_one_string_conversion({input_digits}) should be {expected}, got {result}"


class TestPlusOneConsistency:
    """Test consistency between different implementations."""
    
    def test_implementation_consistency(self):
        """Test that all implementations produce same results."""
        test_cases = [
            [1, 2, 3],
            [4, 3, 2, 1],
            [9],
            [9, 9],
            [0],
            [1, 9, 9],
            [9, 8, 9],
            [5, 9, 9, 9],
            [1, 0, 0, 9],
            [7, 6, 5, 4, 3]
        ]
        
        for test_input in test_cases:
            result1 = plus_one(test_input[:])  # Copy to avoid modification
            result2 = plus_one_alternative(test_input[:])
            result3 = plus_one_string_conversion(test_input[:])
            
            assert result1 == result2 == result3, \
                f"All implementations should give same result for {test_input}: " \
                f"plus_one={result1}, alternative={result2}, string={result3}"
    
    def test_mathematical_correctness(self):
        """Test mathematical correctness by converting back to integers."""
        test_cases = [
            [1, 2, 3],      # 123 + 1 = 124
            [9, 9, 9],      # 999 + 1 = 1000
            [1, 0, 9],      # 109 + 1 = 110
            [5, 0, 0, 0]    # 5000 + 1 = 5001
        ]
        
        for input_digits in test_cases:
            # Convert input to integer
            original_num = int(''.join(map(str, input_digits)))
            expected_num = original_num + 1
            
            # Test each implementation
            for func_name, func in [('plus_one', plus_one), 
                                  ('plus_one_alternative', plus_one_alternative),
                                  ('plus_one_string_conversion', plus_one_string_conversion)]:
                result = func(input_digits[:])
                result_num = int(''.join(map(str, result)))
                
                assert result_num == expected_num, \
                    f"{func_name}({input_digits}) should give {expected_num}, got {result_num}"


class TestPlusOneProperties:
    """Test mathematical properties and invariants."""
    
    def test_result_length_property(self):
        """Test that result length is either same as input or input+1."""
        test_cases = [
            [1, 2, 3],     # Same length
            [9],           # Length + 1
            [9, 9],        # Length + 1  
            [1, 9],        # Same length
            [8, 9, 9]      # Same length
        ]
        
        for input_digits in test_cases:
            result = plus_one(input_digits)
            input_len = len(input_digits)
            result_len = len(result)
            
            assert result_len in [input_len, input_len + 1], \
                f"Result length should be {input_len} or {input_len + 1}, got {result_len}"
            
            # If length increased, first digit must be 1 and rest must be 0
            if result_len == input_len + 1:
                assert result[0] == 1, f"When length increases, first digit should be 1"
                assert all(d == 0 for d in result[1:]), f"When length increases, rest should be 0s"
    
    def test_valid_digits_property(self):
        """Test that result contains only valid digits (0-9)."""
        test_cases = [
            [1, 2, 3], [9, 9, 9], [0], [1, 9, 8, 7], [5, 4, 3, 2, 1]
        ]
        
        for input_digits in test_cases:
            result = plus_one(input_digits)
            
            for digit in result:
                assert 0 <= digit <= 9, f"All digits should be 0-9, found {digit} in {result}"
                assert isinstance(digit, int), f"All elements should be integers, found {type(digit)}"
    
    def test_no_leading_zeros_property(self):
        """Test that result has no leading zeros (except for [0])."""
        test_cases = [
            [1, 2, 3], [9, 9, 9], [1], [1, 0, 0], [0, 9]  # Note: [0,9] violates constraint but test algorithm
        ]
        
        for input_digits in test_cases:
            result = plus_one(input_digits)
            
            if len(result) > 1:
                assert result[0] != 0, f"Result should not have leading zeros: {result}"
    
    def test_increment_correctness(self):
        """Test that the result is exactly input + 1."""
        test_cases = [
            [0], [1], [5], [9],
            [1, 0], [1, 5], [1, 9], [9, 9],
            [1, 2, 3], [9, 9, 8], [1, 0, 0]
        ]
        
        for input_digits in test_cases:
            original_num = int(''.join(map(str, input_digits)))
            result = plus_one(input_digits)
            result_num = int(''.join(map(str, result)))
            
            assert result_num == original_num + 1, \
                f"Result should be exactly input + 1: {original_num} + 1 = {original_num + 1}, got {result_num}"


class TestPlusOneEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_minimum_input(self):
        """Test minimum valid input according to constraints."""
        # Minimum: single digit 0
        result = plus_one([0])
        expected = [1]
        assert result == expected, f"plus_one([0]) should be [1], got {result}"
    
    def test_maximum_single_digit(self):
        """Test maximum single digit (9)."""
        result = plus_one([9])
        expected = [1, 0]
        assert result == expected, f"plus_one([9]) should be [1, 0], got {result}"
    
    def test_all_nines_various_lengths(self):
        """Test edge case where all digits are 9."""
        for length in range(1, 6):
            input_digits = [9] * length
            result = plus_one(input_digits)
            expected = [1] + [0] * length
            
            assert result == expected, \
                f"plus_one({input_digits}) should be {expected}, got {result}"
    
    def test_alternating_patterns(self):
        """Test various alternating digit patterns."""
        test_cases = [
            ([1, 9, 1, 9], [1, 9, 2, 0]),
            ([9, 1, 9, 1], [9, 1, 9, 2]),
            ([5, 0, 5, 0], [5, 0, 5, 1]),
            ([0, 9, 0, 9], [0, 9, 1, 0])
        ]
        
        for input_digits, expected in test_cases:
            result = plus_one(input_digits)
            assert result == expected, f"plus_one({input_digits}) should be {expected}, got {result}"
    
    def test_large_numbers_within_constraints(self):
        """Test larger numbers within the 100-digit constraint."""
        # Test with 10 digits
        large_input = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 1]
        result = plus_one(large_input)
        assert result == expected, f"Should handle 10-digit numbers correctly"
        
        # Test with carry propagation in larger number
        large_with_carry = [1, 2, 3, 4, 5, 6, 7, 8, 9, 9]
        expected_carry = [1, 2, 3, 4, 5, 6, 7, 9, 0, 0]
        result_carry = plus_one(large_with_carry)
        assert result_carry == expected_carry, f"Should handle carry in 10-digit numbers correctly"


class TestPlusOneErrorHandling:
    """Test error handling and input validation."""
    
    def test_return_type_validation(self):
        """Test that function returns correct types."""
        test_cases = [[0], [1, 2, 3], [9, 9, 9]]
        
        for input_digits in test_cases:
            result = plus_one(input_digits)
            
            # Result should be a list
            assert isinstance(result, list), f"Result should be list, got {type(result)}"
            
            # Each element should be an integer
            for element in result:
                assert isinstance(element, int), f"Each element should be int, got {type(element)}"
    
    def test_input_immutability_main_function(self):
        """Test that the main plus_one function may modify input (as per implementation)."""
        original = [1, 2, 3]
        original_copy = original[:]
        result = plus_one(original)
        
        # Note: The main implementation modifies input for efficiency
        # This test documents the behavior
        assert result == [1, 2, 4], f"Result should be correct"
        # Input may be modified - this is the current implementation behavior
    
    def test_empty_list_behavior(self):
        """Test behavior with empty list (edge case not in constraints)."""
        # This is outside constraints but tests robustness
        try:
            result = plus_one([])
            # If it doesn't raise an error, check the result is reasonable
            assert isinstance(result, list), f"Should return a list"
        except (IndexError, ValueError):
            # It's acceptable to fail on empty input
            pass
    
    def test_result_structure_validation(self):
        """Test that results maintain proper structure."""
        test_cases = [[1, 2, 3], [9], [0], [9, 9, 9]]
        
        for input_digits in test_cases:
            result = plus_one(input_digits)
            
            # Should be non-empty
            assert len(result) > 0, f"Result should not be empty"
            
            # All elements should be single digits
            for digit in result:
                assert 0 <= digit <= 9, f"All digits should be 0-9, found {digit}"
            
            # Should not have leading zeros (except single [0])
            if len(result) > 1:
                assert result[0] > 0, f"No leading zeros allowed in {result}"


class TestPlusOnePerformance:
    """Test performance characteristics and efficiency."""
    
    def test_performance_small_inputs(self):
        """Test performance on small inputs."""
        small_cases = [
            [1], [1, 2], [1, 2, 3], [9, 9, 9]
        ]
        
        for input_digits in small_cases:
            start_time = time.time()
            result = plus_one(input_digits[:])  # Copy to avoid side effects
            execution_time = time.time() - start_time
            
            assert execution_time < 0.001, f"Small case {input_digits} took too long: {execution_time}s"
            assert isinstance(result, list), f"Should return valid result"
    
    def test_performance_medium_inputs(self):
        """Test performance on medium-sized inputs."""
        # Create inputs of various sizes
        sizes = [10, 20, 50]
        
        for size in sizes:
            # Test case with no carry
            input_no_carry = [1] * (size - 1) + [5]
            
            # Test case with full carry
            input_full_carry = [9] * size
            
            for input_digits in [input_no_carry, input_full_carry]:
                start_time = time.time()
                result = plus_one(input_digits[:])
                execution_time = time.time() - start_time
                
                assert execution_time < 0.01, f"Medium case (size {size}) took too long: {execution_time}s"
                assert isinstance(result, list), f"Should return valid result"
    
    def test_performance_comparison(self):
        """Compare performance of different implementations."""
        test_input = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        implementations = [
            ('plus_one', plus_one),
            ('plus_one_alternative', plus_one_alternative),
            ('plus_one_string_conversion', plus_one_string_conversion)
        ]
        
        times = {}
        
        for name, func in implementations:
            start_time = time.time()
            for _ in range(1000):  # Run multiple times for timing
                result = func(test_input[:])
            execution_time = time.time() - start_time
            times[name] = execution_time
            
            # Verify correctness
            final_result = func(test_input[:])
            assert final_result == [1, 2, 3, 4, 5, 6, 7, 9, 0], f"Result should be correct"
        
        # Document performance characteristics
        print(f"Performance comparison for 1000 iterations:")
        for name, time_taken in times.items():
            print(f"  {name}: {time_taken:.6f}s")
    
    def test_space_complexity(self):
        """Test space usage characteristics."""
        # Test cases that don't require extra space vs those that do
        
        # No carry case - should reuse input space
        no_carry_input = [1, 2, 3, 4, 5]
        result_no_carry = plus_one(no_carry_input[:])
        assert len(result_no_carry) == len(no_carry_input), f"No carry should maintain length"
        
        # Full carry case - requires new space
        full_carry_input = [9, 9, 9]
        result_full_carry = plus_one(full_carry_input[:])
        assert len(result_full_carry) == len(full_carry_input) + 1, f"Full carry should increase length"
    
    def test_large_input_performance(self):
        """Test performance on larger inputs (within constraints)."""
        # Test with 50-digit number
        large_input = [1] * 49 + [5]  # No carry needed
        
        start_time = time.time()
        result = plus_one(large_input[:])
        execution_time = time.time() - start_time
        
        assert execution_time < 0.01, f"Large input (50 digits) took too long: {execution_time}s"
        assert len(result) == 50, f"Should maintain length for no-carry case"
        assert result[-1] == 6, f"Last digit should be incremented"
        
        # Test with 50-digit number requiring full carry
        large_carry_input = [9] * 50
        
        start_time = time.time()
        result_carry = plus_one(large_carry_input[:])
        execution_time = time.time() - start_time
        
        assert execution_time < 0.01, f"Large carry input (50 digits) took too long: {execution_time}s"
        assert len(result_carry) == 51, f"Should increase length for full-carry case"
        assert result_carry == [1] + [0] * 50, f"Should be 10...0"


class TestPlusOneAlgorithmCorrectness:
    """Test algorithmic correctness and mathematical properties."""
    
    def test_carry_propagation_logic(self):
        """Test carry propagation works correctly at each step."""
        # Test single carry
        result = plus_one([1, 9])
        assert result == [2, 0], f"Single carry should work correctly"
        
        # Test double carry
        result = plus_one([1, 9, 9])
        assert result == [2, 0, 0], f"Double carry should work correctly"
        
        # Test partial carry (stops in middle)
        result = plus_one([1, 8, 9])
        assert result == [1, 9, 0], f"Partial carry should stop correctly"
    
    def test_boundary_digit_handling(self):
        """Test handling of boundary digits (0 and 9)."""
        test_cases = [
            ([0], [1]),           # Increment 0
            ([8], [9]),           # Increment to 9
            ([9], [1, 0]),        # Increment 9 (carry)
            ([1, 0], [1, 1]),     # Increment with 0 in middle
            ([1, 9], [2, 0])      # Increment with 9 in middle
        ]
        
        for input_digits, expected in test_cases:
            result = plus_one(input_digits)
            assert result == expected, f"plus_one({input_digits}) should be {expected}, got {result}"
    
    def test_algorithm_termination(self):
        """Test that algorithm terminates for all valid inputs."""
        # Test various cases to ensure no infinite loops
        test_cases = [
            [0], [1], [9], [1, 2], [9, 9], [1, 9, 9], [9, 9, 9, 9, 9]
        ]
        
        for input_digits in test_cases:
            result = plus_one(input_digits[:])
            assert isinstance(result, list), f"Should terminate and return list for {input_digits}"
            assert len(result) > 0, f"Should return non-empty result"
    
    def test_mathematical_invariants(self):
        """Test mathematical invariants are preserved."""
        test_cases = [[1, 2, 3], [9, 8, 7], [1, 0, 0], [9, 9, 9]]
        
        for input_digits in test_cases:
            original_num = int(''.join(map(str, input_digits)))
            result = plus_one(input_digits[:])
            result_num = int(''.join(map(str, result)))
            
            # Core invariant: result = original + 1
            assert result_num == original_num + 1, \
                f"Mathematical invariant failed: {result_num} ≠ {original_num} + 1"
            
            # Structural invariant: only digits 0-9
            for digit in result:
                assert 0 <= digit <= 9, f"Digit {digit} out of range in {result}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
