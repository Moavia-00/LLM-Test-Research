import pytest
import time
from leetcode_problems.plus_one import plus_one, plus_one_alternative, plus_one_string_conversion


class TestPlusOne:
    """Test suite for plus_one implementations"""
    
    @pytest.fixture(params=[plus_one, plus_one_alternative, plus_one_string_conversion])
    def implementation(self, request):
        """Parametrized fixture to test all implementations"""
        return request.param
    
    # Basic functionality tests
    def test_single_digit_no_carry(self, implementation):
        """Test single digit that doesn't require carry"""
        assert implementation([1]) == [2]
        assert implementation([5]) == [6]
        assert implementation([8]) == [9]
    
    def test_single_digit_with_carry(self, implementation):
        """Test single digit 9 that requires carry"""
        assert implementation([9]) == [1, 0]
    
    def test_multiple_digits_no_carry(self, implementation):
        """Test multiple digits without carry propagation"""
        assert implementation([1, 2, 3]) == [1, 2, 4]
        assert implementation([4, 3, 2, 1]) == [4, 3, 2, 2]
        assert implementation([1, 0, 0]) == [1, 0, 1]
    
    def test_multiple_digits_single_carry(self, implementation):
        """Test multiple digits with single carry"""
        assert implementation([1, 2, 9]) == [1, 3, 0]
        assert implementation([9, 8, 9]) == [9, 9, 0]
        assert implementation([1, 9, 9]) == [2, 0, 0]
    
    def test_multiple_digits_full_carry(self, implementation):
        """Test multiple digits requiring full carry propagation"""
        assert implementation([9, 9]) == [1, 0, 0]
        assert implementation([9, 9, 9]) == [1, 0, 0, 0]
        assert implementation([9, 9, 9, 9]) == [1, 0, 0, 0, 0]
    
    # Edge cases and boundary conditions
    def test_zero_digit(self, implementation):
        """Test with zero as last digit"""
        assert implementation([1, 0]) == [1, 1]
        assert implementation([0]) == [1]
    
    def test_leading_zeros_prevention(self, implementation):
        """Test that result doesn't have leading zeros (except valid cases)"""
        result = implementation([9])
        assert result[0] != 0 or len(result) == 1
        
        result = implementation([9, 9, 9])
        assert result[0] == 1  # Should be [1, 0, 0, 0]
    
    def test_large_number(self, implementation):
        """Test with large number representation"""
        digits = [1] + [0] * 10  # Represents 10000000000
        expected = [1] + [0] * 9 + [1]  # Should be 10000000001
        assert implementation(digits) == expected
    
    def test_alternating_nines(self, implementation):
        """Test with alternating 9s and other digits"""
        assert implementation([9, 8, 9, 8]) == [9, 8, 9, 9]
        assert implementation([8, 9, 8, 9]) == [8, 9, 9, 0]
    
    def test_maximum_constraint_length(self, implementation):
        """Test with maximum constraint length (100 digits)"""
        # Create 100-digit number ending in 8
        digits = [1] + [0] * 98 + [8]
        result = implementation(digits)
        assert len(result) == 100
        assert result[-1] == 9
        assert result[0] == 1
    
    def test_maximum_constraint_all_nines(self, implementation):
        """Test with 100 nines (maximum constraint with full carry)"""
        digits = [9] * 100
        result = implementation(digits)
        assert len(result) == 101
        assert result[0] == 1
        assert all(d == 0 for d in result[1:])
    
    # Input validation and type checking
    def test_valid_digit_range(self, implementation):
        """Test with all valid digits (0-9)"""
        for digit in range(10):
            result = implementation([digit])
            assert all(0 <= d <= 9 for d in result)
    
    def test_input_preservation(self, implementation):
        """Test that original input is preserved or properly handled"""
        original = [1, 2, 3]
        original_copy = original.copy()
        result = implementation(original)
        
        # For plus_one, input is modified; for others, check result is correct
        assert result == [1, 2, 4]
        if implementation != plus_one:
            assert original == original_copy
    
    # Mathematical correctness
    def test_mathematical_accuracy_small(self, implementation):
        """Test mathematical accuracy for small numbers"""
        test_cases = [
            ([1, 2, 3], 124),
            ([4, 3, 2, 1], 4322),
            ([9], 10),
            ([1, 0], 11),
            ([9, 9], 100)
        ]
        
        for digits, expected_num in test_cases:
            result = implementation(digits)
            result_num = int(''.join(map(str, result)))
            assert result_num == expected_num
    
    def test_mathematical_accuracy_large(self, implementation):
        """Test mathematical accuracy for larger numbers"""
        # Test with a known large number
        digits = [9, 8, 7, 6, 5, 4, 3, 2, 1]  # 987654321
        result = implementation(digits)
        expected = [9, 8, 7, 6, 5, 4, 3, 2, 2]  # 987654322
        assert result == expected
    
    def test_carry_propagation_correctness(self, implementation):
        """Test correct carry propagation in complex cases"""
        # Test cascading carries
        assert implementation([1, 9, 9, 9]) == [2, 0, 0, 0]
        assert implementation([8, 9, 9, 9]) == [9, 0, 0, 0]
        assert implementation([9, 8, 9, 9]) == [9, 9, 0, 0]
    
    # Performance tests
    def test_performance_small_input(self, implementation):
        """Test performance with small input"""
        start_time = time.time()
        for _ in range(1000):
            implementation([1, 2, 3, 4, 5])
        end_time = time.time()
        
        assert end_time - start_time < 0.1  # Should be very fast
    
    def test_performance_medium_input(self, implementation):
        """Test performance with medium input (50 digits)"""
        digits = [5] * 50
        start_time = time.time()
        result = implementation(digits)
        end_time = time.time()
        
        assert len(result) == 50
        assert end_time - start_time < 0.01  # Should be fast
    
    def test_performance_large_input(self, implementation):
        """Test performance with large input (100 digits)"""
        digits = [7] * 100
        start_time = time.time()
        result = implementation(digits)
        end_time = time.time()
        
        assert len(result) == 100
        assert end_time - start_time < 0.01  # Should still be fast
    
    def test_performance_worst_case(self, implementation):
        """Test performance with worst case (all 9s requiring full carry)"""
        digits = [9] * 100
        start_time = time.time()
        result = implementation(digits)
        end_time = time.time()
        
        assert len(result) == 101
        assert end_time - start_time < 0.01  # Should handle worst case efficiently
    
    # Memory efficiency tests
    def test_memory_efficiency_no_carry(self, implementation):
        """Test memory usage when no carry is needed"""
        digits = [1, 2, 3, 4, 5]
        result = implementation(digits)
        
        # Result should be same length for no-carry case
        if implementation == plus_one:
            # plus_one modifies in place, so same object
            assert len(result) == 5
        else:
            assert len(result) == 5
    
    def test_memory_efficiency_with_carry(self, implementation):
        """Test memory usage when carry creates new array"""
        digits = [9, 9, 9]
        result = implementation(digits)
        
        # Should create new array with one additional digit
        assert len(result) == 4
        assert result == [1, 0, 0, 0]
    
    # Robustness tests
    def test_consecutive_operations(self, implementation):
        """Test multiple consecutive plus_one operations"""
        digits = [9, 9, 8]
        
        # First operation: 998 + 1 = 999
        result1 = implementation(digits.copy())
        assert result1 == [9, 9, 9]
        
        # Second operation: 999 + 1 = 1000
        result2 = implementation(result1.copy() if implementation != plus_one else [9, 9, 9])
        assert result2 == [1, 0, 0, 0]
    
    def test_idempotency_check(self, implementation):
        """Test that function produces consistent results"""
        digits = [1, 2, 3]
        result1 = implementation(digits.copy())
        result2 = implementation([1, 2, 3])
        assert result1 == result2
    
    # Specific implementation tests
    def test_plus_one_in_place_modification(self):
        """Test that plus_one modifies input in place when possible"""
        digits = [1, 2, 3]
        original_id = id(digits)
        result = plus_one(digits)
        
        # Should return the same object when no new array needed
        assert id(result) == original_id
        assert result == [1, 2, 4]
    
    def test_plus_one_new_array_creation(self):
        """Test that plus_one creates new array when needed"""
        digits = [9, 9, 9]
        result = plus_one(digits)
        
        # Should create new array for all-9s case
        assert result == [1, 0, 0, 0]
        assert len(result) == 4
    
    def test_alternative_implementation_immutability(self):
        """Test that alternative implementation doesn't modify input"""
        digits = [1, 2, 3]
        original = digits.copy()
        result = plus_one_alternative(digits)
        
        assert digits == original  # Input should be unchanged
        assert result == [1, 2, 4]
    
    def test_string_conversion_accuracy(self):
        """Test string conversion implementation accuracy"""
        test_cases = [
            [1, 2, 3],
            [9, 9, 9],
            [1, 0, 0, 0],
            [5, 4, 3, 2, 1]
        ]
        
        for digits in test_cases:
            result = plus_one_string_conversion(digits)
            expected = plus_one_alternative(digits.copy())
            assert result == expected
    
    # Error condition tests
    def test_empty_list_handling(self):
        """Test behavior with edge case inputs"""
        # Note: According to constraints, digits.length >= 1
        # But test robustness anyway
        try:
            result = plus_one([])
            # If it doesn't raise an error, check result makes sense
            assert isinstance(result, list)
        except (IndexError, ValueError):
            # Expected behavior for invalid input
            pass
    
    def test_result_validity(self, implementation):
        """Test that all results are valid digit arrays"""
        test_inputs = [
            [1], [9], [1, 2, 3], [9, 9, 9], [5, 0, 0], [1, 9, 8, 7]
        ]
        
        for digits in test_inputs:
            result = implementation(digits.copy())
            
            # All results should be valid
            assert isinstance(result, list)
            assert len(result) >= 1
            assert all(isinstance(d, int) for d in result)
            assert all(0 <= d <= 9 for d in result)
            assert result[0] != 0 or len(result) == 1  # No leading zeros except [0]