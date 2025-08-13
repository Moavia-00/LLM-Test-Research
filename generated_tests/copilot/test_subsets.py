import pytest
from leetcode_problems.subsets import Solution


class TestSubsets:
    """Comprehensive test suite for the Subsets algorithm."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_empty_array(self):
        """Test subsets of empty array."""
        nums = []
        result = self.solution.subsets(nums)
        expected = [[]]
        assert result == expected
    
    def test_single_element(self):
        """Test subsets of single element array."""
        nums = [1]
        result = self.solution.subsets(nums)
        expected = [[], [1]]
        # Sort both lists of lists for comparison since order might vary
        result_sorted = sorted([sorted(subset) for subset in result])
        expected_sorted = sorted([sorted(subset) for subset in expected])
        assert result_sorted == expected_sorted
    
    def test_two_elements(self):
        """Test subsets of two element array."""
        nums = [1, 2]
        result = self.solution.subsets(nums)
        expected = [[], [1], [2], [1, 2]]
        
        # Convert to sets of tuples for order-independent comparison
        result_set = {tuple(sorted(subset)) for subset in result}
        expected_set = {tuple(sorted(subset)) for subset in expected}
        assert result_set == expected_set
        assert len(result) == 4  # 2^2 = 4
    
    def test_three_elements(self):
        """Test subsets of three element array."""
        nums = [1, 2, 3]
        result = self.solution.subsets(nums)
        expected = [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]
        
        result_set = {tuple(sorted(subset)) for subset in result}
        expected_set = {tuple(sorted(subset)) for subset in expected}
        assert result_set == expected_set
        assert len(result) == 8  # 2^3 = 8
    
    def test_four_elements(self):
        """Test subsets of four element array."""
        nums = [1, 2, 3, 4]
        result = self.solution.subsets(nums)
        
        # Should have 2^4 = 16 subsets
        assert len(result) == 16
        
        # Check that all subsets are unique
        result_set = {tuple(sorted(subset)) for subset in result}
        assert len(result_set) == 16
        
        # Check specific subsets exist
        result_tuples = [tuple(sorted(subset)) for subset in result]
        assert () in result_tuples  # empty set
        assert (1, 2, 3, 4) in result_tuples  # full set
        assert (1,) in result_tuples  # single elements
        assert (2,) in result_tuples
        assert (3,) in result_tuples
        assert (4,) in result_tuples
    
    # Edge cases and boundary conditions
    def test_duplicate_elements(self):
        """Test array with duplicate elements."""
        nums = [1, 2, 2]
        result = self.solution.subsets(nums)
        
        # Should still generate 2^3 = 8 subsets (duplicates treated as separate)
        assert len(result) == 8
        
        # Check that duplicates are handled properly
        result_list = [sorted(subset) for subset in result]
        expected_patterns = [
            [],
            [1],
            [2],
            [2],  # second 2
            [1, 2],
            [1, 2],  # with second 2
            [2, 2],  # both 2s
            [1, 2, 2]  # all elements
        ]
        
        # Count occurrences of each pattern
        from collections import Counter
        result_counter = Counter(tuple(subset) for subset in result_list)
        
        # Verify specific patterns exist
        assert tuple([]) in result_counter
        assert tuple([1, 2, 2]) in result_counter
        assert tuple([2, 2]) in result_counter
    
    def test_negative_numbers(self):
        """Test array with negative numbers."""
        nums = [-1, 0, 1]
        result = self.solution.subsets(nums)
        
        assert len(result) == 8  # 2^3 = 8
        
        result_set = {tuple(sorted(subset)) for subset in result}
        expected_set = {
            (),
            (-1,),
            (0,),
            (1,),
            (-1, 0),
            (-1, 1),
            (0, 1),
            (-1, 0, 1)
        }
        assert result_set == expected_set
    
    def test_all_same_elements(self):
        """Test array where all elements are the same."""
        nums = [5, 5, 5]
        result = self.solution.subsets(nums)
        
        assert len(result) == 8  # 2^3 = 8
        
        # Should include subsets with 0, 1, 2, and 3 copies of 5
        result_lengths = sorted([len(subset) for subset in result])
        expected_lengths = [0, 1, 1, 1, 2, 2, 2, 3]  # frequencies of each length
        assert result_lengths == expected_lengths
    
    def test_large_numbers(self):
        """Test array with large numbers."""
        nums = [1000000, 2000000, 3000000]
        result = self.solution.subsets(nums)
        
        assert len(result) == 8
        
        # Check that large numbers are handled correctly
        result_set = {tuple(sorted(subset)) for subset in result}
        assert (1000000, 2000000, 3000000) in result_set
        assert () in result_set
    
    # Performance and complexity tests
    def test_subset_count_formula(self):
        """Test that number of subsets follows 2^n formula."""
        test_cases = [
            ([], 1),      # 2^0 = 1
            ([1], 2),     # 2^1 = 2
            ([1, 2], 4),  # 2^2 = 4
            ([1, 2, 3], 8),      # 2^3 = 8
            ([1, 2, 3, 4], 16),  # 2^4 = 16
            ([1, 2, 3, 4, 5], 32)  # 2^5 = 32
        ]
        
        for nums, expected_count in test_cases:
            result = self.solution.subsets(nums)
            assert len(result) == expected_count, \
                f"For {nums}, expected {expected_count} subsets, got {len(result)}"
    
    def test_all_subsets_unique(self):
        """Test that all generated subsets are unique when input has unique elements."""
        nums = [1, 2, 3, 4, 5]
        result = self.solution.subsets(nums)
        
        # Convert to tuples for hashability
        result_tuples = [tuple(sorted(subset)) for subset in result]
        result_set = set(result_tuples)
        
        # All subsets should be unique
        assert len(result_tuples) == len(result_set)
    
    def test_empty_subset_always_present(self):
        """Test that empty subset is always included."""
        test_arrays = [
            [],
            [1],
            [1, 2],
            [1, 2, 3],
            [-1, 0, 1],
            [5, 5, 5]
        ]
        
        for nums in test_arrays:
            result = self.solution.subsets(nums)
            # Check that empty subset exists
            empty_subset_exists = any(len(subset) == 0 for subset in result)
            assert empty_subset_exists, f"Empty subset missing for input {nums}"
    
    def test_original_array_as_subset(self):
        """Test that the original array appears as a subset."""
        test_arrays = [
            [1],
            [1, 2],
            [1, 2, 3],
            [4, 5, 6, 7],
            [-1, 0, 1]
        ]
        
        for nums in test_arrays:
            result = self.solution.subsets(nums)
            # Check that full array exists as a subset
            full_subset_exists = any(sorted(subset) == sorted(nums) for subset in result)
            assert full_subset_exists, f"Full array {nums} not found as subset"
    
    # Algorithm correctness verification
    def test_iterative_algorithm_correctness(self):
        """Test the specific iterative algorithm implementation."""
        nums = [1, 2]
        result = self.solution.subsets(nums)
        
        # The algorithm should start with [[]] and build incrementally
        # After processing 1: [[], [1]]
        # After processing 2: [[], [1], [2], [1, 2]]
        
        assert len(result) == 4
        result_set = {tuple(sorted(subset)) for subset in result}
        expected_set = {(), (1,), (2,), (1, 2)}
        assert result_set == expected_set
    
    def test_subset_size_distribution(self):
        """Test that subsets of all possible sizes are generated."""
        nums = [1, 2, 3, 4]
        result = self.solution.subsets(nums)
        
        # Group subsets by size
        by_size = {}
        for subset in result:
            size = len(subset)
            if size not in by_size:
                by_size[size] = []
            by_size[size].append(subset)
        
        # Should have subsets of sizes 0, 1, 2, 3, 4
        expected_sizes = {0, 1, 2, 3, 4}
        assert set(by_size.keys()) == expected_sizes
        
        # Check binomial coefficient C(4,k) for each size k
        from math import comb
        for size in expected_sizes:
            expected_count = comb(4, size)
            actual_count = len(by_size[size])
            assert actual_count == expected_count, \
                f"Size {size}: expected {expected_count} subsets, got {actual_count}"
    
    # Parametrized tests for comprehensive coverage
    @pytest.mark.parametrize("nums,expected_count", [
        ([], 1),
        ([1], 2),
        ([1, 2], 4),
        ([1, 2, 3], 8),
        ([1, 2, 3, 4], 16),
        ([0], 2),
        ([-1], 2),
        ([10, 20], 4),
        ([1, 1], 4),  # duplicates
    ])
    def test_parametrized_subset_counts(self, nums, expected_count):
        """Test subset count for various inputs."""
        result = self.solution.subsets(nums)
        assert len(result) == expected_count
    
    @pytest.mark.parametrize("nums", [
        [1, 2, 3],
        [0, 1, 2],
        [-1, 0, 1],
        [5, 10, 15],
        [1, 1, 2],
        [100, 200, 300]
    ])
    def test_parametrized_basic_properties(self, nums):
        """Test basic properties for various inputs."""
        result = self.solution.subsets(nums)
        
        # Check count
        expected_count = 2 ** len(nums)
        assert len(result) == expected_count
        
        # Check empty subset exists
        assert any(len(subset) == 0 for subset in result)
        
        # Check full subset exists
        assert any(sorted(subset) == sorted(nums) for subset in result)
    
    # Type and structure tests
    def test_return_type_is_list_of_lists(self):
        """Test that return type is list of lists."""
        nums = [1, 2, 3]
        result = self.solution.subsets(nums)
        
        assert isinstance(result, list)
        for subset in result:
            assert isinstance(subset, list)
    
    def test_subset_elements_from_original(self):
        """Test that all subset elements come from original array."""
        nums = [1, 2, 3, 4]
        result = self.solution.subsets(nums)
        
        original_set = set(nums)
        for subset in result:
            for element in subset:
                assert element in original_set, f"Element {element} not in original array"
    
    def test_input_not_modified(self):
        """Test that input array is not modified."""
        nums = [1, 2, 3]
        original_nums = nums[:]
        
        self.solution.subsets(nums)
        
        assert nums == original_nums, "Input array was modified"
    
    # Performance tests
    @pytest.mark.performance
    def test_performance_medium_array(self):
        """Test performance with medium-sized array."""
        import time
        
        nums = list(range(10))  # Array of size 10, should generate 2^10 = 1024 subsets
        
        start_time = time.time()
        result = self.solution.subsets(nums)
        end_time = time.time()
        
        execution_time = end_time - start_time
        
        # Verify correctness
        assert len(result) == 1024
        
        # Should complete reasonably quickly
        assert execution_time < 1.0, f"Too slow: {execution_time} seconds"
    
    @pytest.mark.performance
    def test_exponential_growth_awareness(self):
        """Test awareness of exponential growth in subset count."""
        import time
        
        # Test progressively larger arrays to show exponential growth
        sizes_and_times = []
        
        for size in [5, 6, 7, 8]:
            nums = list(range(size))
            
            start_time = time.time()
            result = self.solution.subsets(nums)
            end_time = time.time()
            
            execution_time = end_time - start_time
            sizes_and_times.append((size, execution_time))
            
            # Verify correctness
            expected_count = 2 ** size
            assert len(result) == expected_count
        
        # All should complete in reasonable time
        for size, time_taken in sizes_and_times:
            assert time_taken < 2.0, f"Size {size} took too long: {time_taken} seconds"
    
    # Special mathematical properties
    def test_power_set_properties(self):
        """Test mathematical properties of power sets."""
        nums = [1, 2, 3]
        result = self.solution.subsets(nums)
        
        # Power set should contain 2^n elements
        assert len(result) == 8
        
        # Should contain exactly one empty set
        empty_count = sum(1 for subset in result if len(subset) == 0)
        assert empty_count == 1
        
        # Should contain exactly one full set
        full_count = sum(1 for subset in result if len(subset) == len(nums))
        assert full_count == 1
        
        # Total number of elements across all subsets should be n * 2^(n-1)
        total_elements = sum(len(subset) for subset in result)
        expected_total = len(nums) * (2 ** (len(nums) - 1))
        assert total_elements == expected_total
    
    def test_subset_inclusion_property(self):
        """Test that generated subsets follow inclusion properties."""
        nums = [1, 2, 3]
        result = self.solution.subsets(nums)
        
        result_set = {tuple(sorted(subset)) for subset in result}
        
        # For any subset, all its subsets should also be present
        for subset_tuple in result_set:
            subset_list = list(subset_tuple)
            
            # Generate all subsets of this subset
            if len(subset_list) <= 1:
                continue
                
            # Check some basic subsets
            for i, element in enumerate(subset_list):
                # Remove one element at a time
                smaller_subset = tuple(sorted(subset_list[:i] + subset_list[i+1:]))
                assert smaller_subset in result_set, \
                    f"Subset {smaller_subset} should be present if {subset_tuple} is present"
    
    # Class and method structure tests
    def test_solution_class_exists(self):
        """Test that Solution class exists and can be instantiated."""
        solution = Solution()
        assert hasattr(solution, 'subsets')
        assert callable(solution.subsets)
    
    def test_method_signature(self):
        """Test method signature and basic functionality."""
        nums = [1, 2]
        result = self.solution.subsets(nums)
        
        # Should return a list
        assert isinstance(result, list)
        
        # Should have correct count
        assert len(result) == 4
    
    # Edge case stress tests
    def test_single_large_number(self):
        """Test with single very large number."""
        nums = [999999999]
        result = self.solution.subsets(nums)
        
        assert len(result) == 2
        result_set = {tuple(sorted(subset)) for subset in result}
        assert result_set == {(), (999999999,)}
    
    def test_zero_in_array(self):
        """Test arrays containing zero."""
        nums = [0, 1, 2]
        result = self.solution.subsets(nums)
        
        assert len(result) == 8
        
        # Zero should appear in some subsets
        zero_subsets = [subset for subset in result if 0 in subset]
        assert len(zero_subsets) == 4  # Half of all subsets should contain 0
    
    def test_alternating_signs(self):
        """Test array with alternating positive/negative numbers."""
        nums = [-2, 1, -4, 3]
        result = self.solution.subsets(nums)
        
        assert len(result) == 16
        
        # Check that mixed sign subsets are generated correctly
        result_set = {tuple(sorted(subset)) for subset in result}
        assert (-4, -2, 1, 3) in result_set  # full set
        assert (-2, 1) in result_set  # mixed subset
        assert (-4, 3) in result_set  # mixed subset


if __name__ == "__main__":
    # Run tests when script is executed directly
    pytest.main([__file__, "-v"])
