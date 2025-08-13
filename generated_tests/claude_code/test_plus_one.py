"""
Comprehensive test suite for plus_one.py

Tests cover:
1. Basic functionality for all three implementations
2. Edge cases and boundary conditions
3. Performance considerations
4. Error handling validation
5. All code paths and branches
"""

import pytest
import time
from typing import List
from unittest.mock import patch
from leetcode_problems.plus_one import plus_one, plus_one_alternative, plus_one_string_conversion


class TestPlusOneBasicFunctionality:
    """Test basic functionality with standard cases."""
    
    def test_simple_increment_no_carry(self):
        """Test incrementing without carry propagation."""
        assert plus_one([1, 2, 3]) == [1, 2, 4]
        assert plus_one([4, 3, 2, 1]) == [4, 3, 2, 2]
        assert plus_one([0]) == [1]
        assert plus_one([1, 0, 0]) == [1, 0, 1]
    
    def test_single_digit_nine(self):
        """Test single digit 9 case requiring new leading digit."""
        assert plus_one([9]) == [1, 0]
    
    def test_multiple_trailing_nines(self):
        """Test cases with multiple trailing 9s requiring carry propagation."""
        assert plus_one([1, 9]) == [2, 0]
        assert plus_one([1, 9, 9]) == [2, 0, 0]
        assert plus_one([9, 9]) == [1, 0, 0]
        assert plus_one([8, 9, 9, 9]) == [9, 0, 0, 0]
    
    def test_all_nines_various_lengths(self):
        """Test all 9s cases of different lengths."""
        assert plus_one([9]) == [1, 0]
        assert plus_one([9, 9]) == [1, 0, 0]
        assert plus_one([9, 9, 9]) == [1, 0, 0, 0]
        assert plus_one([9, 9, 9, 9]) == [1, 0, 0, 0, 0]
    
    def test_mixed_digits_with_carry(self):
        """Test mixed digits requiring partial carry propagation."""
        assert plus_one([1, 8, 9]) == [1, 9, 0]
        assert plus_one([5, 4, 9, 9]) == [5, 5, 0, 0]
        assert plus_one([7, 2, 8, 9]) == [7, 2, 9, 0]


class TestPlusOneAlternative:
    """Test the alternative implementation with explicit carry handling."""
    
    def test_alternative_basic_cases(self):
        """Test alternative implementation with basic cases."""
        assert plus_one_alternative([1, 2, 3]) == [1, 2, 4]
        assert plus_one_alternative([9]) == [1, 0]
        assert plus_one_alternative([9, 9]) == [1, 0, 0]
    
    def test_alternative_no_carry_early_termination(self):
        """Test that alternative implementation terminates early when no carry."""
        assert plus_one_alternative([1, 9, 8]) == [1, 9, 9]
        assert plus_one_alternative([5, 4, 3]) == [5, 4, 4]
    
    def test_alternative_carry_propagation(self):
        """Test carry propagation in alternative implementation."""
        assert plus_one_alternative([8, 9, 9, 9]) == [9, 0, 0, 0]
        assert plus_one_alternative([1, 9, 9, 9]) == [2, 0, 0, 0]
    
    def test_alternative_preserves_original(self):
        """Test that alternative implementation doesn't modify original array."""
        original = [1, 2, 3]
        result = plus_one_alternative(original)
        assert original == [1, 2, 3]  # Original unchanged
        assert result == [1, 2, 4]


class TestPlusOneStringConversion:
    """Test the string conversion implementation."""
    
    def test_string_conversion_basic_cases(self):
        """Test string conversion implementation with basic cases."""
        assert plus_one_string_conversion([1, 2, 3]) == [1, 2, 4]
        assert plus_one_string_conversion([9]) == [1, 0]
        assert plus_one_string_conversion([9, 9, 9]) == [1, 0, 0, 0]
    
    def test_string_conversion_large_numbers(self):
        """Test string conversion with larger numbers."""
        assert plus_one_string_conversion([1, 0, 0, 0, 0]) == [1, 0, 0, 0, 1]
        assert plus_one_string_conversion([9, 8, 7, 6, 5]) == [9, 8, 7, 6, 6]


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    def test_minimum_length_constraint(self):
        """Test minimum constraint: 1 <= digits.length."""
        # Single digit cases (minimum length)
        assert plus_one([0]) == [1]
        assert plus_one([1]) == [2]
        assert plus_one([8]) == [9]
        assert plus_one([9]) == [1, 0]
    
    def test_maximum_digit_values(self):
        """Test maximum digit constraint: digits[i] <= 9."""
        # All maximum digit values
        max_digits = [9] * 10
        expected = [1] + [0] * 10
        assert plus_one(max_digits) == expected
    
    def test_minimum_digit_values(self):
        """Test minimum digit constraint: 0 <= digits[i]."""
        # All minimum digit values except last
        assert plus_one([0, 0, 0]) == [0, 0, 1]
        assert plus_one([0, 0, 9]) == [0, 1, 0]
    
    def test_constraint_boundary_values(self):
        """Test constraint boundary values."""
        # Test with length close to maximum (100)
        large_input = [1] * 99 + [8]
        expected = [1] * 99 + [9]
        assert plus_one(large_input) == expected
        
        # Test all 9s at near maximum length
        all_nines = [9] * 50
        expected_nines = [1] + [0] * 50
        assert plus_one(all_nines) == expected_nines
    
    def test_no_leading_zeros_constraint(self):
        """Test that inputs and outputs respect no leading zeros constraint."""
        # Inputs should not have leading zeros (except single 0)
        # Our function should handle this correctly
        assert plus_one([1, 0, 0]) == [1, 0, 1]
        assert plus_one([1, 0, 9]) == [1, 1, 0]
        
        # Outputs should never have leading zeros
        result = plus_one([9, 9, 9])
        assert result[0] != 0 or len(result) == 1


class TestAllImplementationsEquivalence:
    """Test that all implementations produce equivalent results."""
    
    @pytest.mark.parametrize("test_input,expected", [
        ([1, 2, 3], [1, 2, 4]),
        ([9], [1, 0]),
        ([9, 9], [1, 0, 0]),
        ([1, 9, 9], [2, 0, 0]),
        ([0], [1]),
        ([8, 9, 9, 9], [9, 0, 0, 0]),
        ([1, 0, 0], [1, 0, 1]),
    ])
    def test_all_implementations_equivalent(self, test_input, expected):
        """Test that all three implementations produce the same results."""
        # Make copies to avoid mutation effects
        input1 = test_input[:]
        input2 = test_input[:]
        input3 = test_input[:]
        
        result1 = plus_one(input1)
        result2 = plus_one_alternative(input2)
        result3 = plus_one_string_conversion(input3)
        
        assert result1 == expected
        assert result2 == expected
        assert result3 == expected
        assert result1 == result2 == result3


class TestCodePathCoverage:
    """Test all code paths and branches."""
    
    def test_plus_one_early_return_path(self):
        """Test the early return path when digit < 9."""
        # This should hit the early return in plus_one
        result = plus_one([1, 2, 8])
        assert result == [1, 2, 9]
    
    def test_plus_one_carry_propagation_path(self):
        """Test the carry propagation path through the loop."""
        # This should go through multiple iterations of setting digits to 0
        result = plus_one([1, 9, 9])
        assert result == [2, 0, 0]
    
    def test_plus_one_all_nines_path(self):
        """Test the path where all digits are 9 (reaches end of function)."""
        # This should reach the final return statement
        result = plus_one([9, 9, 9])
        assert result == [1, 0, 0, 0]
    
    def test_alternative_carry_zero_break(self):
        """Test the early break when carry becomes 0 in alternative."""
        result = plus_one_alternative([1, 2, 8])
        assert result == [1, 2, 9]
    
    def test_alternative_carry_greater_than_zero(self):
        """Test the carry > 0 path in alternative."""
        result = plus_one_alternative([9, 9])
        assert result == [1, 0, 0]


class TestInputModificationBehavior:
    """Test input modification behavior of different implementations."""
    
    def test_plus_one_modifies_input(self):
        """Test that plus_one modifies the input array (in-place operation)."""
        original = [1, 2, 3]
        result = plus_one(original)
        # plus_one modifies the input array
        assert original == [1, 2, 4]
        assert result is original
    
    def test_plus_one_all_nines_creates_new_array(self):
        """Test that plus_one creates new array only for all 9s case."""
        original = [9, 9]
        result = plus_one(original)
        # For all 9s, a new array is created
        assert original == [0, 0]  # Original was modified
        assert result == [1, 0, 0]
        assert result is not original
    
    def test_alternative_preserves_input(self):
        """Test that alternative implementation preserves input."""
        original = [1, 2, 3]
        original_copy = original[:]
        result = plus_one_alternative(original)
        assert original == original_copy
        assert result == [1, 2, 4]
    
    def test_string_conversion_preserves_input(self):
        """Test that string conversion preserves input."""
        original = [1, 2, 3]
        original_copy = original[:]
        result = plus_one_string_conversion(original)
        assert original == original_copy
        assert result == [1, 2, 4]


class TestErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def test_empty_list_handling(self):
        """Test behavior with empty list (violates constraint but test robustness)."""
        # plus_one with empty list returns [1] due to loop logic
        result = plus_one([])
        assert result == [1]
        
        # plus_one_alternative with empty list returns [1] 
        result = plus_one_alternative([])
        assert result == [1]
        
        # String conversion fails with empty list
        with pytest.raises(ValueError):
            plus_one_string_conversion([])
    
    def test_invalid_digit_values_plus_one(self):
        """Test behavior with invalid digit values in plus_one."""
        # plus_one handles digits > 9 but behavior is undefined
        result = plus_one([1, 2, 10])
        assert result == [1, 3, 0]  # 10 becomes 0 with carry
        
        # Test negative digits - plus_one will process but results may be unexpected
        result = plus_one([1, -1, 3])
        assert result == [1, -1, 4]  # Negative digits increment normally
    
    def test_invalid_digit_values_string_conversion(self):
        """Test that string conversion handles large digits by string concatenation."""
        # String conversion treats 10 as "10" which becomes "1" and "0" separately
        result = plus_one_string_conversion([1, 2, 10])
        assert result == [1, 2, 1, 1]  # "1210" + 1 = "1211" -> [1,2,1,1]
    
    def test_non_integer_inputs_plus_one(self):
        """Test behavior with non-integer inputs in plus_one."""
        # String inputs cause TypeError in comparison
        with pytest.raises(TypeError):
            plus_one([1, 2, "3"])
        
        # Float inputs work but may not behave as expected
        result = plus_one([1.5, 2, 3])
        assert result == [1.5, 2, 4]  # Floats are incremented
    
    def test_non_integer_inputs_string_conversion(self):
        """Test behavior with non-integer inputs in string conversion."""
        # String inputs work in string conversion
        result = plus_one_string_conversion([1, 2, "3"])
        assert result == [1, 2, 4]  # "123" + 1 = "124"
        
        # Float inputs fail in string conversion due to decimal points
        with pytest.raises(ValueError):
            plus_one_string_conversion([1.0, 2.0, 3.0])  # "1.02.03.0" is invalid
    
    def test_none_input(self):
        """Test behavior with None input."""
        with pytest.raises(TypeError):
            plus_one(None)
        
        with pytest.raises(TypeError):
            plus_one_alternative(None)
        
        with pytest.raises(TypeError):
            plus_one_string_conversion(None)


class TestPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def test_performance_large_input_no_carry(self):
        """Test performance with large input requiring no carry."""
        large_input = [1] * 99 + [8]  # Near constraint maximum
        
        start_time = time.time()
        result = plus_one(large_input[:])
        elapsed_time = time.time() - start_time
        
        expected = [1] * 99 + [9]
        assert result == expected
        assert elapsed_time < 0.01  # Should be very fast
    
    def test_performance_large_input_with_carry(self):
        """Test performance with large input requiring carry propagation."""
        large_input = [1] + [9] * 99  # Requires carry through many digits
        
        start_time = time.time()
        result = plus_one(large_input[:])
        elapsed_time = time.time() - start_time
        
        expected = [2] + [0] * 99
        assert result == expected
        assert elapsed_time < 0.01  # Should still be fast
    
    def test_performance_all_nines_maximum_length(self):
        """Test performance with maximum length all 9s."""
        all_nines = [9] * 100  # Maximum constraint length
        
        start_time = time.time()
        result = plus_one(all_nines[:])
        elapsed_time = time.time() - start_time
        
        expected = [1] + [0] * 100
        assert result == expected
        assert elapsed_time < 0.01
    
    def test_memory_efficiency_comparison(self):
        """Compare memory usage patterns of different implementations."""
        test_input = [9] * 50
        
        # Test that plus_one reuses space when possible
        original_id = id(test_input)
        plus_one(test_input)
        # For all 9s case, new array is created, but original space was reused first
        
        # Test that alternative always creates new array
        test_input2 = [1, 2, 3]
        original_id2 = id(test_input2)
        result2 = plus_one_alternative(test_input2)
        assert id(result2) != original_id2
    
    def test_time_complexity_linear(self):
        """Test that time complexity is linear with input size."""
        # Test with different sizes and ensure time grows linearly
        sizes = [10, 50, 100]
        times = []
        
        for size in sizes:
            test_input = [9] * size
            
            start_time = time.time()
            for _ in range(1000):  # Multiple iterations for better measurement
                plus_one(test_input[:])
            elapsed_time = time.time() - start_time
            times.append(elapsed_time)
        
        # Verify roughly linear growth (allowing for measurement noise)
        assert times[1] / times[0] < 10  # Should not be exponential
        assert times[2] / times[1] < 3   # Should scale reasonably


class TestSpecialCasesAndRegressions:
    """Test special cases and potential regression scenarios."""
    
    def test_alternating_pattern(self):
        """Test alternating digit patterns."""
        assert plus_one([1, 9, 1, 9]) == [1, 9, 2, 0]
        assert plus_one([9, 1, 9, 1]) == [9, 1, 9, 2]
    
    def test_sequential_digits(self):
        """Test sequential digit patterns."""
        assert plus_one([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 6]
        assert plus_one([5, 4, 3, 2, 1]) == [5, 4, 3, 2, 2]
    
    def test_palindromic_numbers(self):
        """Test palindromic number patterns."""
        assert plus_one([1, 2, 1]) == [1, 2, 2]
        assert plus_one([9, 0, 9]) == [9, 1, 0]
    
    def test_powers_of_ten_minus_one(self):
        """Test numbers that are powers of 10 minus 1."""
        assert plus_one([9]) == [1, 0]          # 10^1 - 1
        assert plus_one([9, 9]) == [1, 0, 0]    # 10^2 - 1
        assert plus_one([9, 9, 9]) == [1, 0, 0, 0]  # 10^3 - 1
    
    def test_single_carry_propagation(self):
        """Test cases with exactly one level of carry."""
        assert plus_one([1, 9]) == [2, 0]
        assert plus_one([2, 9]) == [3, 0]
        assert plus_one([8, 9]) == [9, 0]


class TestImplementationSpecificBehavior:
    """Test implementation-specific behaviors and optimizations."""
    
    def test_plus_one_in_place_optimization(self):
        """Test that plus_one optimizes for in-place modification."""
        # When no new array is needed, original should be modified
        original = [1, 2, 3]
        result = plus_one(original)
        assert result is original
    
    def test_alternative_immutability(self):
        """Test that alternative implementation maintains immutability."""
        original = [1, 2, 3]
        original_values = original[:]
        plus_one_alternative(original)
        assert original == original_values
    
    def test_string_conversion_type_consistency(self):
        """Test that string conversion maintains integer types."""
        result = plus_one_string_conversion([1, 2, 3])
        assert all(isinstance(digit, int) for digit in result)
        assert all(0 <= digit <= 9 for digit in result)