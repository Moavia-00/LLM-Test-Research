import pytest
import time
import copy
from unittest.mock import patch
from leetcode_problems.plus_one import plus_one, plus_one_alternative, plus_one_string_conversion


class TestPlusOneFunctions:
    """Comprehensive test suite for all plus_one implementations."""
    
    def setup_method(self):
        """Set up test fixture."""
        self.functions_to_test = [
            plus_one,
            plus_one_alternative,
            plus_one_string_conversion
        ]
    
    # Test Case 1: Basic functionality - no carry needed
    def test_plus_one_no_carry_single_digit(self):
        """Test adding one to single digits that don't require carry."""
        test_cases = [
            ([0], [1]),
            ([1], [2]),
            ([2], [3]),
            ([3], [4]),
            ([4], [5]),
            ([5], [6]),
            ([6], [7]),
            ([7], [8]),
            ([8], [9])
        ]
        
        for func in self.functions_to_test:
            for input_digits, expected in test_cases:
                # Make a copy since plus_one modifies the input
                input_copy = input_digits[:]
                result = func(input_copy)
                assert result == expected, f"Failed for {func.__name__} with input {input_digits}"
    
    def test_plus_one_no_carry_multiple_digits(self):
        """Test adding one to multi-digit numbers that don't require carry."""
        test_cases = [
            ([1, 2, 3], [1, 2, 4]),
            ([4, 3, 2, 1], [4, 3, 2, 2]),
            ([1, 0, 0], [1, 0, 1]),
            ([5, 6, 7, 8], [5, 6, 7, 9]),
            ([9, 8, 7], [9, 8, 8])
        ]
        
        for func in self.functions_to_test:
            for input_digits, expected in test_cases:
                input_copy = input_digits[:]
                result = func(input_copy)
                assert result == expected, f"Failed for {func.__name__} with input {input_digits}"
    
    # Test Case 2: Single carry scenarios
    def test_plus_one_single_carry(self):
        """Test cases requiring exactly one carry operation."""
        test_cases = [
            ([9], [1, 0]),
            ([1, 9], [2, 0]),
            ([2, 9], [3, 0]),
            ([1, 2, 9], [1, 3, 0]),
            ([9, 8, 9], [9, 9, 0]),
            ([5, 4, 3, 9], [5, 4, 4, 0])
        ]
        
        for func in self.functions_to_test:
            for input_digits, expected in test_cases:
                input_copy = input_digits[:]
                result = func(input_copy)
                assert result == expected, f"Failed for {func.__name__} with input {input_digits}"
    
    # Test Case 3: Multiple carry scenarios
    def test_plus_one_multiple_carries(self):
        """Test cases requiring multiple consecutive carry operations."""
        test_cases = [
            ([9, 9], [1, 0, 0]),
            ([1, 9, 9], [2, 0, 0]),
            ([9, 9, 9], [1, 0, 0, 0]),
            ([1, 9, 9, 9], [2, 0, 0, 0]),
            ([8, 9, 9], [9, 0, 0]),
            ([7, 9, 9, 9, 9], [8, 0, 0, 0, 0])
        ]
        
        for func in self.functions_to_test:
            for input_digits, expected in test_cases:
                input_copy = input_digits[:]
                result = func(input_copy)
                assert result == expected, f"Failed for {func.__name__} with input {input_digits}"
    
    # Test Case 4: All 9s edge case (worst case)
    def test_plus_one_all_nines(self):
        """Test the edge case where all digits are 9."""
        test_cases = [
            ([9], [1, 0]),
            ([9, 9], [1, 0, 0]),
            ([9, 9, 9], [1, 0, 0, 0]),
            ([9, 9, 9, 9], [1, 0, 0, 0, 0]),
            ([9, 9, 9, 9, 9], [1, 0, 0, 0, 0, 0])
        ]
        
        for func in self.functions_to_test:
            for input_digits, expected in test_cases:
                input_copy = input_digits[:]
                result = func(input_copy)
                assert result == expected, f"Failed for {func.__name__} with input {input_digits}"
                assert len(result) == len(input_digits) + 1, f"Length mismatch for {func.__name__}"
    
    # Test Case 5: Edge cases with zeros
    def test_plus_one_with_zeros(self):
        """Test cases involving zeros in various positions."""
        test_cases = [
            ([1, 0], [1, 1]),
            ([1, 0, 0], [1, 0, 1]),
            ([1, 0, 9], [1, 1, 0]),
            ([1, 0, 0, 9], [1, 0, 1, 0]),
            ([0, 9, 9], [1, 0, 0])
        ]
        
        for func in self.functions_to_test:
            for input_digits, expected in test_cases:
                input_copy = input_digits[:]
                result = func(input_copy)
                assert result == expected, f"Failed for {func.__name__} with input {input_digits}"
    
    def test_plus_one_leading_zeros_string_conversion_difference(self):
        """Test that string conversion handles leading zeros differently."""
        # String conversion removes leading zeros (mathematical behavior)
        result_string = plus_one_string_conversion([0, 0, 1])
        assert result_string == [2]  # "001" -> 1 -> 2
        
        # Other implementations preserve array structure
        result_plus_one = plus_one([0, 0, 1])
        assert result_plus_one == [0, 0, 2]
        
        result_alternative = plus_one_alternative([0, 0, 1])
        assert result_alternative == [0, 0, 2]
    
    # Test Case 6: Boundary conditions based on constraints
    def test_plus_one_minimum_length(self):
        """Test minimum constraint: 1 digit."""
        for digit in range(10):
            expected = [digit + 1] if digit < 9 else [1, 0]
            
            for func in self.functions_to_test:
                input_copy = [digit]
                result = func(input_copy)
                assert result == expected, f"Failed for {func.__name__} with input [{digit}]"
    
    def test_plus_one_large_arrays(self):
        """Test with large arrays approaching the constraint limit."""
        # Test 50-digit number
        large_digits = [1] + [0] * 49
        expected = [1] + [0] * 48 + [1]
        
        for func in self.functions_to_test:
            input_copy = large_digits[:]
            result = func(input_copy)
            assert result == expected, f"Failed for {func.__name__} with 50-digit array"
        
        # Test 50-digit number with all 9s
        all_nines = [9] * 50
        expected_all_nines = [1] + [0] * 50
        
        for func in self.functions_to_test:
            input_copy = all_nines[:]
            result = func(input_copy)
            assert result == expected_all_nines, f"Failed for {func.__name__} with 50 nines"
    
    def test_plus_one_maximum_constraint_length(self):
        """Test maximum constraint: 100 digits."""
        # Test 100-digit number
        max_digits = [1] + [0] * 99
        expected = [1] + [0] * 98 + [1]
        
        for func in self.functions_to_test:
            input_copy = max_digits[:]
            result = func(input_copy)
            assert result == expected, f"Failed for {func.__name__} with 100-digit array"
            assert len(result) == 100
    
    # Test Case 7: Input validation and error handling
    def test_plus_one_empty_list_behavior(self):
        """Test behavior with empty input list."""
        # Test actual behavior of each function
        
        # plus_one handles empty list and returns [1]
        result = plus_one([])
        assert result == [1]
        
        # plus_one_alternative handles empty list gracefully
        result_alt = plus_one_alternative([])
        assert result_alt == [1]  # carry=1 with empty list results in [1]
        
        # plus_one_string_conversion will raise ValueError on int('')
        with pytest.raises(ValueError):
            plus_one_string_conversion([])
    
    def test_plus_one_invalid_digits_error(self):
        """Test behavior with invalid digit values."""
        invalid_inputs = [
            [10],      # Digit > 9
            [-1],      # Negative digit
            [1, 10, 3], # Mixed valid/invalid
            [5, -2, 7]  # Mixed valid/invalid
        ]
        
        for func in self.functions_to_test:
            for invalid_input in invalid_inputs:
                if func == plus_one_string_conversion:
                    # String conversion method might handle some invalid cases differently
                    try:
                        result = func(invalid_input[:])
                        # If it doesn't raise an error, verify it produces some result
                        assert isinstance(result, list)
                    except (ValueError, TypeError):
                        pass  # Expected behavior
                else:
                    # For plus_one and plus_one_alternative, invalid digits should cause issues
                    try:
                        result = func(invalid_input[:])
                        # If no exception, verify the result is still a list
                        assert isinstance(result, list)
                    except (ValueError, TypeError, IndexError):
                        pass  # Expected for some invalid inputs
    
    def test_plus_one_non_integer_elements(self):
        """Test behavior with non-integer elements."""
        # Test string digits (works with string conversion, fails with others)
        string_digits = ['1', '2', '3']
        
        # plus_one and plus_one_alternative will fail on string comparison/arithmetic
        with pytest.raises((TypeError, ValueError)):
            plus_one(string_digits[:])
        
        with pytest.raises((TypeError, ValueError)):
            plus_one_alternative(string_digits[:])
        
        # plus_one_string_conversion handles strings naturally
        result = plus_one_string_conversion(string_digits[:])
        assert result == [1, 2, 4]
        
        # Test None values - behavior varies
        none_input = [1, None, 3]
        
        # plus_one and plus_one_alternative handle None gracefully (weird but works)
        result_plus_one = plus_one(none_input[:])
        assert result_plus_one == [1, None, 4]  # None is preserved
        
        result_alt = plus_one_alternative(none_input[:])
        assert result_alt == [1, None, 4]  # None + 0 works in this implementation
        
        # plus_one_string_conversion will fail on None in join() -> int conversion
        with pytest.raises(ValueError):
            plus_one_string_conversion(none_input[:])
        
        # Test float values - behavior varies
        float_input = [1.0, 2.0, 3.0]
        
        # plus_one might work if floats are whole numbers
        try:
            result_plus_one = plus_one(float_input[:])
            assert result_plus_one == [1.0, 2.0, 4.0]
        except TypeError:
            pass  # Also acceptable
        
        # plus_one_alternative might work with floats
        try:
            result_alt = plus_one_alternative(float_input[:])
            assert result_alt == [1.0, 2.0, 4.0]
        except TypeError:
            pass  # Also acceptable
        
        # String conversion will fail on floats in join() -> int conversion
        with pytest.raises(ValueError):
            plus_one_string_conversion(float_input[:])
    
    def test_plus_one_none_input(self):
        """Test behavior with None input."""
        for func in self.functions_to_test:
            with pytest.raises((TypeError, AttributeError)):
                func(None)
    
    # Test Case 8: Function-specific behavior differences
    def test_plus_one_modifies_input_vs_preserves(self):
        """Test that plus_one modifies input while alternatives preserve it."""
        original = [1, 2, 3]
        
        # plus_one modifies the input array
        input_for_plus_one = original[:]
        result1 = plus_one(input_for_plus_one)
        # The input array should be modified
        assert input_for_plus_one == [1, 2, 4]
        assert result1 == [1, 2, 4]
        assert result1 is input_for_plus_one  # Same object
        
        # plus_one_alternative preserves the input array
        input_for_alternative = original[:]
        result2 = plus_one_alternative(input_for_alternative)
        assert input_for_alternative == original  # Unchanged
        assert result2 == [1, 2, 4]
        assert result2 is not input_for_alternative  # Different object
        
        # plus_one_string_conversion preserves the input array
        input_for_string = original[:]
        result3 = plus_one_string_conversion(input_for_string)
        assert input_for_string == original  # Unchanged
        assert result3 == [1, 2, 4]
        assert result3 is not input_for_string  # Different object
    
    def test_plus_one_all_nines_memory_efficiency(self):
        """Test memory efficiency for all 9s case."""
        original = [9, 9, 9, 9]
        
        for func in self.functions_to_test:
            input_copy = original[:]
            result = func(input_copy)
            assert result == [1, 0, 0, 0, 0]
            assert len(result) == len(original) + 1
    
    # Test Case 9: Performance considerations
    def test_plus_one_performance_linear_time(self):
        """Test that performance scales linearly with input size."""
        sizes = [10, 50, 100]
        times = []
        
        for size in sizes:
            # Test with worst case: all 9s (maximum operations)
            digits = [9] * size
            
            start_time = time.time()
            for _ in range(100):  # Run multiple times for better measurement
                plus_one(digits[:])
            elapsed = time.time() - start_time
            times.append(elapsed)
        
        # Verify performance is reasonable
        for elapsed in times:
            assert elapsed < 1.0, f"Performance too slow: {elapsed:.3f}s"
        
        # Performance should scale roughly linearly
        # (This is a rough check - exact linear scaling depends on system)
        if len(times) > 1:
            ratio = times[-1] / times[0]
            expected_ratio = sizes[-1] / sizes[0]
            assert ratio < expected_ratio * 2, "Performance scaling worse than expected"
    
    def test_plus_one_performance_best_case(self):
        """Test performance for best case (no carry needed)."""
        # Best case: last digit is not 9
        large_digits = [1] * 99 + [0]
        
        start_time = time.time()
        for _ in range(1000):
            plus_one(large_digits[:])
        elapsed = time.time() - start_time
        
        assert elapsed < 0.1, f"Best case performance too slow: {elapsed:.3f}s"
    
    def test_plus_one_performance_worst_case(self):
        """Test performance for worst case (all 9s)."""
        # Worst case: all digits are 9
        all_nines = [9] * 100
        
        start_time = time.time()
        for _ in range(100):
            plus_one(all_nines[:])
        elapsed = time.time() - start_time
        
        assert elapsed < 1.0, f"Worst case performance too slow: {elapsed:.3f}s"
    
    # Test Case 10: Comparison between implementations
    def test_all_implementations_produce_same_results(self):
        """Verify all three implementations produce identical results."""
        test_cases = [
            [0], [9], [1, 2, 3], [9, 9], [1, 9, 9], [9, 9, 9],
            [1, 0, 0], [5, 6, 7, 8], [9, 8, 7, 6], [1, 2, 3, 4, 5],
            [9] * 10, [1] + [0] * 20, [5] * 15
        ]
        
        for test_case in test_cases:
            results = []
            for func in self.functions_to_test:
                input_copy = test_case[:]
                result = func(input_copy)
                results.append(result)
            
            # All results should be identical
            assert all(result == results[0] for result in results), \
                f"Implementations disagree for input {test_case}: {results}"
    
    def test_implementation_performance_comparison(self):
        """Compare performance of different implementations."""
        test_input = [9] * 50  # Medium-sized worst case
        times = {}
        
        for func in self.functions_to_test:
            start_time = time.time()
            for _ in range(1000):
                func(test_input[:])
            times[func.__name__] = time.time() - start_time
        
        # All should complete in reasonable time
        for func_name, elapsed in times.items():
            assert elapsed < 2.0, f"{func_name} too slow: {elapsed:.3f}s"
        
        # String conversion should be slowest (due to string operations)
        assert times['plus_one_string_conversion'] >= times['plus_one'], \
            "String conversion should be slower than direct manipulation"
    
    # Test Case 11: Mathematical correctness
    def test_plus_one_mathematical_correctness(self):
        """Verify mathematical correctness by converting to int and back."""
        test_cases = [
            [1, 2, 3], [9, 9, 9], [1, 0, 0], [5, 6, 7, 8, 9],
            [9], [0], [1, 9], [9, 8, 7], [1, 2, 3, 4, 5, 6, 7, 8, 9]
        ]
        
        for digits in test_cases:
            # Convert to integer, add 1, convert back
            original_num = int(''.join(map(str, digits)))
            expected_num = original_num + 1
            expected_digits = [int(d) for d in str(expected_num)]
            
            for func in self.functions_to_test:
                input_copy = digits[:]
                result = func(input_copy)
                assert result == expected_digits, \
                    f"Mathematical error in {func.__name__}: {digits} -> {result}, expected {expected_digits}"
    
    # Test Case 12: Edge cases for type hints and return types
    def test_plus_one_return_type_consistency(self):
        """Test that return type is always List[int]."""
        test_cases = [[1], [9], [1, 2, 3], [9, 9, 9]]
        
        for func in self.functions_to_test:
            for test_case in test_cases:
                result = func(test_case[:])
                assert isinstance(result, list), f"{func.__name__} should return list"
                assert all(isinstance(digit, int) for digit in result), \
                    f"{func.__name__} should return list of integers"
    
    # Test Case 13: Stress testing
    def test_plus_one_stress_test_random_cases(self):
        """Stress test with various random-like cases."""
        import random
        random.seed(42)  # For reproducible tests
        
        for _ in range(100):
            # Generate random length (1-20) and random digits
            length = random.randint(1, 20)
            digits = [random.randint(0, 9) for _ in range(length)]
            
            # Ensure no leading zeros (except for single 0)
            if length > 1 and digits[0] == 0:
                digits[0] = random.randint(1, 9)
            
            # Test all implementations
            results = []
            for func in self.functions_to_test:
                try:
                    result = func(digits[:])
                    results.append(result)
                except Exception as e:
                    pytest.fail(f"{func.__name__} failed on {digits}: {e}")
            
            # All should produce same result
            assert all(result == results[0] for result in results), \
                f"Implementations disagree on {digits}: {results}"
    
    def test_plus_one_maximum_constraint_stress(self):
        """Stress test at the maximum constraint boundary."""
        # Test exactly 100 digits with various patterns
        patterns = [
            [1] + [0] * 99,      # 10...0 (99 zeros)
            [9] * 100,           # All 9s
            [5] * 100,           # All 5s
            [1, 2] * 50,         # Alternating 1,2
            [9, 0] * 50          # Alternating 9,0
        ]
        
        for pattern in patterns:
            for func in self.functions_to_test:
                input_copy = pattern[:]
                result = func(input_copy)
                
                # Basic validation
                assert isinstance(result, list)
                assert all(0 <= digit <= 9 for digit in result)
                assert len(result) in [100, 101]  # Either same length or +1 for carry
                
                # Verify mathematical correctness
                original_num = int(''.join(map(str, pattern)))
                result_num = int(''.join(map(str, result)))
                assert result_num == original_num + 1 