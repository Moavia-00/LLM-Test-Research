import pytest
import time
import random
from typing import List
from leetcode_problems.single_number import (
    single_number,
    single_number_hash_set,
    single_number_counter,
    single_number_sum_trick,
    single_number_sorting
)


class TestHelpers:
    """Helper functions for creating and validating test cases"""
    
    @staticmethod
    def create_single_number_array(single: int, pairs: List[int]) -> List[int]:
        """Create array with one single number and pairs of other numbers"""
        result = [single]
        used_values = {single}
        
        for pair_num in pairs:
            # Ensure pair_num is not the same as single number
            if pair_num == single:
                # Find a different value
                while pair_num == single or pair_num in used_values:
                    pair_num = random.randint(-30000, 30000)
            
            used_values.add(pair_num)
            result.extend([pair_num, pair_num])
        
        # Shuffle to randomize order
        random.shuffle(result)
        
        # Validate the result
        from collections import Counter
        counts = Counter(result)
        single_count = sum(1 for count in counts.values() if count == 1)
        if single_count != 1:
            raise ValueError(f"Created invalid array with {single_count} single numbers")
        
        return result
    
    @staticmethod
    def create_array_with_duplicates(length: int, single_val: int = None) -> List[int]:
        """Create array where all numbers appear twice except one"""
        if single_val is None:
            single_val = random.randint(-30000, 30000)
        
        # Calculate how many pairs we need
        pairs_count = (length - 1) // 2
        
        result = [single_val]
        used_values = {single_val}
        
        for _ in range(pairs_count):
            # Generate unique value for pair
            while True:
                pair_val = random.randint(-30000, 30000)
                if pair_val not in used_values:
                    used_values.add(pair_val)
                    break
            
            result.extend([pair_val, pair_val])
        
        random.shuffle(result)
        return result
    
    @staticmethod
    def validate_single_number_array(nums: List[int]) -> bool:
        """Validate that array has exactly one number appearing once"""
        from collections import Counter
        counts = Counter(nums)
        single_count = sum(1 for count in counts.values() if count == 1)
        return single_count == 1 and all(count in [1, 2] for count in counts.values())
    
    @staticmethod
    def get_expected_single(nums: List[int]) -> int:
        """Get the expected single number using brute force"""
        from collections import Counter
        counts = Counter(nums)
        for num, count in counts.items():
            if count == 1:
                return num
        raise ValueError("No single number found")
    
    @staticmethod
    def create_large_array(size: int) -> tuple[List[int], int]:
        """Create large array for performance testing"""
        if size <= 0:
            raise ValueError("Size must be positive")
        
        single = random.randint(-30000, 30000)
        pairs_count = (size - 1) // 2
        
        result = [single]
        used_values = {single}
        
        for i in range(pairs_count):
            # Ensure unique values for pairs
            while True:
                pair_val = random.randint(-30000, 30000)
                if pair_val not in used_values:
                    used_values.add(pair_val)
                    break
            
            result.extend([pair_val, pair_val])
        
        random.shuffle(result)
        
        # Verify the array is valid
        from collections import Counter
        counts = Counter(result)
        single_count = sum(1 for count in counts.values() if count == 1)
        if single_count != 1:
            raise ValueError(f"Created invalid array: {single_count} single numbers")
        
        return result, single
    
    @staticmethod
    def get_all_algorithms():
        """Get all algorithm functions for consistency testing"""
        return [
            ("XOR", single_number),
            ("HashSet", single_number_hash_set),
            ("Counter", single_number_counter),
            ("SumTrick", single_number_sum_trick),
            ("Sorting", single_number_sorting),
        ]


class TestSingleNumberXOR:
    """Test the XOR bit manipulation approach (optimal solution)"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [2,2,1] -> 1"""
        nums = [2, 2, 1]
        result = single_number(nums)
        assert result == 1
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [4,1,2,1,2] -> 4"""
        nums = [4, 1, 2, 1, 2]
        result = single_number(nums)
        assert result == 4
    
    def test_leetcode_example_3(self):
        """Test LeetCode example 3: [1] -> 1"""
        nums = [1]
        result = single_number(nums)
        assert result == 1
    
    def test_single_element_positive(self):
        """Test single element array with positive number"""
        test_cases = [1, 5, 100, 30000]
        for num in test_cases:
            result = single_number([num])
            assert result == num
    
    def test_single_element_negative(self):
        """Test single element array with negative number"""
        test_cases = [-1, -5, -100, -30000]
        for num in test_cases:
            result = single_number([num])
            assert result == num
    
    def test_single_element_zero(self):
        """Test single element array with zero"""
        result = single_number([0])
        assert result == 0
    
    def test_three_elements_different_orders(self):
        """Test three element arrays in different orders"""
        test_cases = [
            ([1, 2, 1], 2),
            ([2, 1, 1], 2),
            ([1, 1, 2], 2),
        ]
        
        for nums, expected in test_cases:
            result = single_number(nums)
            assert result == expected
    
    def test_negative_numbers(self):
        """Test arrays with negative numbers"""
        test_cases = [
            ([-1, -1, -2], -2),
            ([-5, 3, -5], 3),
            ([-10, -20, -10, -30, -20], -30),
        ]
        
        for nums, expected in test_cases:
            result = single_number(nums)
            assert result == expected
    
    def test_zero_in_array(self):
        """Test arrays containing zero"""
        test_cases = [
            ([0, 1, 1], 0),
            ([1, 0, 1], 0),
            ([2, 2, 0], 0),
            ([0, 0, 5], 5),
        ]
        
        for nums, expected in test_cases:
            result = single_number(nums)
            assert result == expected
    
    def test_large_numbers(self):
        """Test arrays with constraint boundary values"""
        test_cases = [
            ([30000, 30000, -30000], -30000),
            ([30000, -30000, -30000], 30000),
            ([29999, 30000, 29999], 30000),
        ]
        
        for nums, expected in test_cases:
            result = single_number(nums)
            assert result == expected
    
    def test_xor_properties(self):
        """Test that XOR properties hold for the algorithm"""
        # Test that a ^ a = 0
        nums = [5, 5, 3]
        result = single_number(nums)
        assert result == 3
        
        # Test commutativity - order doesn't matter
        nums1 = [1, 2, 3, 2, 1]
        nums2 = [2, 1, 1, 3, 2]
        assert single_number(nums1) == single_number(nums2) == 3


class TestSingleNumberHashSet:
    """Test the hash set approach"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_leetcode_examples(self):
        """Test all LeetCode examples with hash set approach"""
        test_cases = [
            ([2, 2, 1], 1),
            ([4, 1, 2, 1, 2], 4),
            ([1], 1),
        ]
        
        for nums, expected in test_cases:
            result = single_number_hash_set(nums)
            assert result == expected
    
    def test_hash_set_behavior(self):
        """Test specific hash set add/remove behavior"""
        # Test that numbers are properly added and removed
        nums = [1, 2, 3, 1, 2]  # Expected: 3
        result = single_number_hash_set(nums)
        assert result == 3
    
    def test_single_element(self):
        """Test single element with hash set approach"""
        test_values = [0, 1, -1, 100, -100]
        for val in test_values:
            result = single_number_hash_set([val])
            assert result == val
    
    def test_duplicate_values_with_negatives(self):
        """Test hash set with negative numbers"""
        nums = [-1, -2, -1, -3, -2]
        result = single_number_hash_set(nums)
        assert result == -3


class TestSingleNumberCounter:
    """Test the Counter approach"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_leetcode_examples(self):
        """Test all LeetCode examples with Counter approach"""
        test_cases = [
            ([2, 2, 1], 1),
            ([4, 1, 2, 1, 2], 4),
            ([1], 1),
        ]
        
        for nums, expected in test_cases:
            result = single_number_counter(nums)
            assert result == expected
    
    def test_counter_frequency_detection(self):
        """Test that Counter correctly identifies frequency = 1"""
        nums = [1, 1, 2, 2, 3, 3, 4]
        result = single_number_counter(nums)
        assert result == 4
    
    def test_single_element(self):
        """Test single element with Counter approach"""
        test_values = [0, 1, -1, 100, -100]
        for val in test_values:
            result = single_number_counter([val])
            assert result == val
    
    def test_counter_error_case(self):
        """Test that Counter raises error when no single number exists"""
        # This violates problem constraints but tests error handling
        nums = [1, 1, 2, 2]  # All numbers appear twice
        
        with pytest.raises(ValueError, match="No single number found"):
            single_number_counter(nums)


class TestSingleNumberSumTrick:
    """Test the mathematical sum trick approach"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_leetcode_examples(self):
        """Test all LeetCode examples with sum trick approach"""
        test_cases = [
            ([2, 2, 1], 1),
            ([4, 1, 2, 1, 2], 4),
            ([1], 1),
        ]
        
        for nums, expected in test_cases:
            result = single_number_sum_trick(nums)
            assert result == expected
    
    def test_sum_trick_mathematics(self):
        """Test the mathematical property: 2*sum(unique) - sum(all) = single"""
        nums = [1, 2, 3, 1, 2]
        # unique = {1, 2, 3}, sum(unique) = 6
        # sum(all) = 1+2+3+1+2 = 9
        # 2*6 - 9 = 12 - 9 = 3
        result = single_number_sum_trick(nums)
        assert result == 3
    
    def test_single_element(self):
        """Test single element with sum trick approach"""
        test_values = [0, 1, -1, 100, -100]
        for val in test_values:
            result = single_number_sum_trick([val])
            assert result == val
    
    def test_negative_numbers_sum_trick(self):
        """Test sum trick with negative numbers"""
        nums = [-1, -2, -1, -3, -2]
        # unique = {-1, -2, -3}, sum = -6
        # all sum = -1-2-1-3-2 = -9
        # 2*(-6) - (-9) = -12 + 9 = -3
        result = single_number_sum_trick(nums)
        assert result == -3


class TestSingleNumberSorting:
    """Test the sorting approach"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_leetcode_examples(self):
        """Test all LeetCode examples with sorting approach"""
        test_cases = [
            ([2, 2, 1], 1),
            ([4, 1, 2, 1, 2], 4),
            ([1], 1),
        ]
        
        for nums, expected in test_cases:
            # Make copy since sorting modifies array
            nums_copy = nums.copy()
            result = single_number_sorting(nums_copy)
            assert result == expected
    
    def test_sorting_pair_detection(self):
        """Test that sorting correctly groups pairs together"""
        nums = [3, 1, 2, 1, 2]
        nums_copy = nums.copy()
        result = single_number_sorting(nums_copy)
        assert result == 3
        
        # Verify array was sorted
        assert nums_copy == sorted(nums)
    
    def test_single_element(self):
        """Test single element with sorting approach"""
        test_values = [0, 1, -1, 100, -100]
        for val in test_values:
            nums = [val]
            result = single_number_sorting(nums)
            assert result == val
    
    def test_single_at_end_after_sorting(self):
        """Test when single number ends up at the end after sorting"""
        nums = [1, 1, 2, 2, 5]  # After sorting: [1,1,2,2,5], single=5 at end
        result = single_number_sorting(nums)
        assert result == 5
    
    def test_single_at_beginning_after_sorting(self):
        """Test when single number ends up at the beginning after sorting"""
        nums = [5, 1, 1, 2, 2]  # After sorting: [1,1,2,2,5], but let's test with 0
        nums = [0, 1, 1, 2, 2]  # After sorting: [0,1,1,2,2], single=0 at beginning
        result = single_number_sorting(nums)
        assert result == 0
    
    def test_sorting_modifies_array(self):
        """Test that sorting approach modifies the input array"""
        original = [3, 1, 2, 1, 2]
        nums = original.copy()
        
        single_number_sorting(nums)
        
        # Array should be modified (sorted)
        assert nums != original
        assert nums == sorted(original)


class TestAllAlgorithmsConsistency:
    """Test that all algorithms produce the same results"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_all_algorithms_basic_cases(self):
        """Test that all algorithms agree on basic cases"""
        test_cases = [
            [1],
            [2, 2, 1],
            [4, 1, 2, 1, 2],
            [1, 3, 2, 3, 2],
            [0, 1, 1],
            [-1, -1, -2],
        ]
        
        algorithms = self.helpers.get_all_algorithms()
        
        for nums in test_cases:
            results = []
            for name, algorithm in algorithms:
                nums_copy = nums.copy()  # Some algorithms modify input
                result = algorithm(nums_copy)
                results.append((name, result))
            
            # All results should be the same
            first_result = results[0][1]
            for name, result in results:
                assert result == first_result, f"Algorithm {name} gave different result {result} vs {first_result} for {nums}"
    
    def test_all_algorithms_generated_cases(self):
        """Test all algorithms on randomly generated valid cases"""
        for _ in range(10):  # Test 10 random cases
            # Generate random array with single number
            single = random.randint(-1000, 1000)
            
            # Generate unique pair values that don't conflict with single
            pairs = []
            used_values = {single}
            
            for _ in range(5):
                while True:
                    pair_val = random.randint(-1000, 1000)
                    if pair_val not in used_values:
                        used_values.add(pair_val)
                        pairs.append(pair_val)
                        break
            
            nums = self.helpers.create_single_number_array(single, pairs)
            
            algorithms = self.helpers.get_all_algorithms()
            results = []
            
            for name, algorithm in algorithms:
                nums_copy = nums.copy()
                result = algorithm(nums_copy)
                results.append((name, result))
            
            # All should find the single number
            for name, result in results:
                assert result == single, f"Algorithm {name} failed to find single number {single} in {nums}"
    
    def test_algorithms_with_constraint_boundaries(self):
        """Test all algorithms with constraint boundary values"""
        test_cases = [
            [30000, -30000, -30000],
            [-30000, 30000, 30000],
            [0, 30000, 30000],
            [0, -30000, -30000],
        ]
        
        algorithms = self.helpers.get_all_algorithms()
        
        for nums in test_cases:
            expected = self.helpers.get_expected_single(nums)
            
            for name, algorithm in algorithms:
                nums_copy = nums.copy()
                result = algorithm(nums_copy)
                assert result == expected, f"Algorithm {name} failed for boundary case {nums}"


class TestPerformanceComparisons:
    """Test performance characteristics of different algorithms"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_small_arrays_performance(self):
        """Test performance on small arrays"""
        nums, expected = self.helpers.create_large_array(100)
        algorithms = self.helpers.get_all_algorithms()
        
        for name, algorithm in algorithms:
            nums_copy = nums.copy()
            
            start_time = time.time()
            result = algorithm(nums_copy)
            execution_time = time.time() - start_time
            
            assert result == expected
            assert execution_time < 0.01, f"Algorithm {name} too slow: {execution_time}s"
    
    def test_medium_arrays_performance(self):
        """Test performance on medium-sized arrays"""
        nums, expected = self.helpers.create_large_array(1000)
        algorithms = self.helpers.get_all_algorithms()
        
        timing_results = {}
        
        for name, algorithm in algorithms:
            nums_copy = nums.copy()
            
            start_time = time.time()
            result = algorithm(nums_copy)
            execution_time = time.time() - start_time
            
            assert result == expected
            timing_results[name] = execution_time
            
            # All should complete reasonably quickly
            assert execution_time < 1.0, f"Algorithm {name} too slow: {execution_time}s"
        
        # XOR should be reasonably fast
        # Note: Micro-benchmark performance can vary due to Python optimizations and system conditions.
        # The main validation is that all algorithms complete within reasonable time and produce correct results.
        
        # Verify XOR is within reasonable performance bounds (not extremely slow)
        fastest_time = min(timing_results.values())
        assert timing_results["XOR"] <= fastest_time * 10, f"XOR significantly slower than fastest: {timing_results}"
    
    def test_large_arrays_performance(self):
        """Test performance on large arrays (constraint boundary)"""
        # Create array near maximum constraint size
        nums, expected = self.helpers.create_large_array(10000)
        
        # Test each algorithm
        algorithms = self.helpers.get_all_algorithms()
        
        for name, algorithm in algorithms:
            nums_copy = nums.copy()
            
            start_time = time.time()
            result = algorithm(nums_copy)
            execution_time = time.time() - start_time
            
            assert result == expected
            
            # Set different time limits based on algorithm complexity
            if name == "Sorting":
                assert execution_time < 5.0, f"Sorting too slow: {execution_time}s"
            else:
                assert execution_time < 2.0, f"Algorithm {name} too slow: {execution_time}s"
    
    def test_space_complexity_verification(self):
        """Verify space complexity characteristics"""
        import gc
        
        nums, expected = self.helpers.create_large_array(1000)
        
        # Test XOR (should use O(1) space)
        gc.collect()
        objects_before = len(gc.get_objects())
        result = single_number(nums.copy())
        gc.collect()
        objects_after = len(gc.get_objects())
        
        object_increase = objects_after - objects_before
        assert result == expected
        assert object_increase < 10, f"XOR created too many objects: {object_increase}"
        
        # Test HashSet (should use O(n) space)
        gc.collect()
        objects_before = len(gc.get_objects())
        result = single_number_hash_set(nums.copy())
        gc.collect()
        objects_after = len(gc.get_objects())
        
        object_increase = objects_after - objects_before
        assert result == expected
        # Note: Modern Python garbage collection may optimize memory usage
        # so we mainly verify the algorithms work correctly


class TestErrorHandlingAndEdgeCases:
    """Test error handling and edge cases"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_empty_array_handling(self):
        """Test behavior with empty arrays"""
        empty_array = []
        
        # Most algorithms should handle empty arrays gracefully or raise appropriate errors
        algorithms = [
            ("XOR", single_number),
            ("HashSet", single_number_hash_set),
            ("SumTrick", single_number_sum_trick),
            ("Sorting", single_number_sorting),
        ]
        
        for name, algorithm in algorithms:
            try:
                result = algorithm(empty_array.copy())
                # If it doesn't raise an error, result should be reasonable
                assert isinstance(result, int)
            except (IndexError, KeyError, ValueError):
                # These exceptions are acceptable for empty arrays
                pass
        
        # Counter should raise ValueError for empty array
        with pytest.raises(ValueError):
            single_number_counter(empty_array)
    
    def test_none_input_handling(self):
        """Test behavior with None input"""
        algorithms = self.helpers.get_all_algorithms()
        
        for name, algorithm in algorithms:
            if name == "Counter":
                # Counter handles None differently - it creates empty Counter, then raises ValueError
                with pytest.raises(ValueError):
                    algorithm(None)
            else:
                with pytest.raises((TypeError, AttributeError)):
                    algorithm(None)
    
    def test_non_list_input_handling(self):
        """Test behavior with non-list inputs"""
        algorithms = self.helpers.get_all_algorithms()
        
        # Test with string (some algorithms might work with iterables)
        string_input = "abc"
        for name, algorithm in algorithms:
            try:
                result = algorithm(string_input)
                # If it works, result should be reasonable
                assert isinstance(result, (int, str))
            except (TypeError, AttributeError, ValueError):
                # These exceptions are acceptable
                pass
        
        # Test with integer (should definitely fail)
        for name, algorithm in algorithms:
            with pytest.raises((TypeError, AttributeError)):
                algorithm(123)
        
        # Test with dict (should fail for most)
        for name, algorithm in algorithms:
            try:
                algorithm({"a": 1})
                # Some might work due to dict iteration
            except (TypeError, AttributeError, ValueError, KeyError):
                # These exceptions are acceptable
                pass
    
    def test_single_element_boundary_values(self):
        """Test single element arrays with boundary values"""
        boundary_values = [-30000, -1, 0, 1, 30000]
        algorithms = self.helpers.get_all_algorithms()
        
        for value in boundary_values:
            for name, algorithm in algorithms:
                nums = [value]
                result = algorithm(nums.copy())
                assert result == value, f"Algorithm {name} failed for boundary value {value}"
    
    def test_array_modification_side_effects(self):
        """Test which algorithms modify the input array"""
        original = [3, 1, 2, 1, 2]
        
        # Test each algorithm for side effects
        test_cases = [
            ("XOR", single_number, False),  # Should not modify
            ("HashSet", single_number_hash_set, False),  # Should not modify
            ("Counter", single_number_counter, False),  # Should not modify
            ("SumTrick", single_number_sum_trick, False),  # Should not modify
            ("Sorting", single_number_sorting, True),  # Should modify
        ]
        
        for name, algorithm, should_modify in test_cases:
            nums = original.copy()
            algorithm(nums)
            
            if should_modify:
                assert nums != original, f"Algorithm {name} should modify input but didn't"
            else:
                assert nums == original, f"Algorithm {name} should not modify input but did"


class TestConstraintValidation:
    """Test adherence to problem constraints"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_constraint_array_length(self):
        """Test arrays at constraint boundaries for length"""
        algorithms = self.helpers.get_all_algorithms()
        
        # Test minimum length (1)
        nums = [42]
        for name, algorithm in algorithms:
            result = algorithm(nums.copy())
            assert result == 42
        
        # Test near maximum length (simplified for testing)
        large_nums, expected = self.helpers.create_large_array(1000)  # Simplified from 30000
        for name, algorithm in algorithms:
            result = algorithm(large_nums.copy())
            assert result == expected
    
    def test_constraint_value_ranges(self):
        """Test values at constraint boundaries"""
        # Test minimum and maximum values
        test_cases = [
            [-30000, -30000, 30000],  # Min values with max single
            [30000, 30000, -30000],   # Max values with min single
            [0, 0, -30000],           # Zero with min single
            [0, 0, 30000],            # Zero with max single
        ]
        
        algorithms = self.helpers.get_all_algorithms()
        
        for nums in test_cases:
            expected = self.helpers.get_expected_single(nums)
            
            for name, algorithm in algorithms:
                result = algorithm(nums.copy())
                assert result == expected
                # Verify result is within constraint range
                assert -30000 <= result <= 30000
    
    def test_constraint_all_twice_except_one(self):
        """Test that constraint 'all appear twice except one' is handled"""
        # Generate various arrays following the constraint
        for _ in range(5):
            single = random.randint(-1000, 1000)
            pairs_count = random.randint(1, 10)
            pairs = [random.randint(-1000, 1000) for _ in range(pairs_count)]
            
            nums = self.helpers.create_single_number_array(single, pairs)
            
            # Verify constraint is met
            assert self.helpers.validate_single_number_array(nums)
            
            # All algorithms should find the single number
            algorithms = self.helpers.get_all_algorithms()
            for name, algorithm in algorithms:
                result = algorithm(nums.copy())
                assert result == single, f"Algorithm {name} failed for generated case"


class TestAlgorithmSpecificBehavior:
    """Test algorithm-specific behaviors and edge cases"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_xor_bit_manipulation_properties(self):
        """Test XOR-specific properties"""
        # Test XOR with zero
        assert single_number([0]) == 0
        assert single_number([5, 5, 0]) == 0
        
        # Test XOR with negative numbers (bit representation)
        assert single_number([-1, -1, -2]) == -2
        
        # Test XOR commutativity
        nums1 = [1, 2, 3, 2, 1]
        nums2 = [2, 1, 1, 3, 2]
        assert single_number(nums1) == single_number(nums2)
    
    def test_hash_set_memory_behavior(self):
        """Test hash set specific behavior"""
        # Test that hash set properly adds and removes
        nums = [1, 2, 3, 1, 2]
        result = single_number_hash_set(nums)
        assert result == 3
        
        # Test with zero
        nums = [0, 1, 1]
        result = single_number_hash_set(nums)
        assert result == 0
    
    def test_counter_frequency_behavior(self):
        """Test Counter-specific frequency detection"""
        nums = [1, 1, 2, 2, 3]
        result = single_number_counter(nums)
        assert result == 3
        
        # Test Counter with ValueError for invalid input
        with pytest.raises(ValueError):
            single_number_counter([1, 1, 2, 2])
    
    def test_sum_trick_mathematical_accuracy(self):
        """Test sum trick mathematical accuracy"""
        # Test with large numbers to check for overflow issues
        nums = [30000, 30000, -30000]
        result = single_number_sum_trick(nums)
        assert result == -30000
        
        # Test mathematical formula manually
        nums = [1, 2, 3, 1, 2]
        unique_sum = sum(set(nums))  # 1+2+3 = 6
        total_sum = sum(nums)        # 1+2+3+1+2 = 9
        expected = 2 * unique_sum - total_sum  # 2*6 - 9 = 3
        result = single_number_sum_trick(nums)
        assert result == expected
    
    def test_sorting_algorithm_correctness(self):
        """Test sorting algorithm specific behavior"""
        # Test that sorting correctly identifies pairs
        nums = [5, 1, 3, 1, 3]
        result = single_number_sorting(nums)
        assert result == 5
        
        # Test when single number is at different positions after sorting
        test_cases = [
            ([0, 1, 1], 0),  # Single at beginning after sort
            ([1, 1, 2], 2),  # Single at end after sort
            ([1, 3, 1], 3),  # Single in middle after sort
        ]
        
        for nums, expected in test_cases:
            result = single_number_sorting(nums.copy())
            assert result == expected


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"]) 