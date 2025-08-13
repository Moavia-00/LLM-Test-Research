import pytest
import time
from itertools import combinations
from leetcode_problems.subsets import Solution


class TestSubsets:
    """Comprehensive test suite for the subsets method."""
    
    def setup_method(self):
        """Setup method to initialize Solution instance for each test."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_subsets_empty_list(self):
        """Test empty input list."""
        nums = []
        result = self.solution.subsets(nums)
        assert result == [[]]
    
    def test_subsets_single_element(self):
        """Test single element input."""
        nums = [1]
        result = self.solution.subsets(nums)
        expected = [[], [1]]
        assert len(result) == 2
        assert sorted(result) == sorted(expected)
    
    def test_subsets_two_elements(self):
        """Test two elements input."""
        nums = [1, 2]
        result = self.solution.subsets(nums)
        expected = [[], [1], [2], [1, 2]]
        assert len(result) == 4
        assert sorted(result) == sorted(expected)
    
    def test_subsets_three_elements(self):
        """Test three elements input (classic example)."""
        nums = [1, 2, 3]
        result = self.solution.subsets(nums)
        expected = [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
        assert len(result) == 8
        assert sorted(result) == sorted(expected)
    
    def test_subsets_four_elements(self):
        """Test four elements input."""
        nums = [1, 2, 3, 4]
        result = self.solution.subsets(nums)
        assert len(result) == 16  # 2^4
        
        # Verify all expected subsets are present
        expected_subsets = []
        for i in range(len(nums) + 1):
            for combo in combinations(nums, i):
                expected_subsets.append(list(combo))
        
        assert len(result) == len(expected_subsets)
        assert sorted(result) == sorted(expected_subsets)
    
    # Edge cases and boundary conditions
    def test_subsets_negative_numbers(self):
        """Test with negative numbers."""
        nums = [-1, 0, 1]
        result = self.solution.subsets(nums)
        expected = [[], [-1], [0], [-1, 0], [1], [-1, 1], [0, 1], [-1, 0, 1]]
        assert len(result) == 8
        assert sorted(result) == sorted(expected)
    
    def test_subsets_duplicate_numbers(self):
        """Test with duplicate numbers (algorithm should still work)."""
        nums = [1, 1]
        result = self.solution.subsets(nums)
        expected = [[], [1], [1], [1, 1]]
        assert len(result) == 4
        assert sorted(result) == sorted(expected)
    
    def test_subsets_zero_values(self):
        """Test with zero values."""
        nums = [0, 1]
        result = self.solution.subsets(nums)
        expected = [[], [0], [1], [0, 1]]
        assert len(result) == 4
        assert sorted(result) == sorted(expected)
    
    def test_subsets_large_numbers(self):
        """Test with large numbers."""
        nums = [100, 200, 300]
        result = self.solution.subsets(nums)
        expected = [[], [100], [200], [100, 200], [300], [100, 300], [200, 300], [100, 200, 300]]
        assert len(result) == 8
        assert sorted(result) == sorted(expected)
    
    # Mathematical properties validation
    def test_subsets_count_validation(self):
        """Test that result count equals 2^n."""
        test_cases = [
            ([], 1),      # 2^0 = 1
            ([1], 2),     # 2^1 = 2
            ([1, 2], 4),  # 2^2 = 4
            ([1, 2, 3], 8),  # 2^3 = 8
            ([1, 2, 3, 4], 16),  # 2^4 = 16
            ([1, 2, 3, 4, 5], 32)  # 2^5 = 32
        ]
        
        for nums, expected_count in test_cases:
            result = self.solution.subsets(nums)
            assert len(result) == expected_count
    
    def test_subsets_empty_subset_always_present(self):
        """Test that empty subset is always present."""
        test_cases = [[], [1], [1, 2], [1, 2, 3], [-1, 0, 1]]
        
        for nums in test_cases:
            result = self.solution.subsets(nums)
            assert [] in result
    
    def test_subsets_original_set_present(self):
        """Test that original set is always present (except for empty input)."""
        test_cases = [[1], [1, 2], [1, 2, 3], [-1, 0, 1]]
        
        for nums in test_cases:
            result = self.solution.subsets(nums)
            assert nums in result
    
    def test_subsets_all_single_elements_present(self):
        """Test that all single elements are present as subsets."""
        nums = [1, 2, 3, 4, 5]
        result = self.solution.subsets(nums)
        
        for num in nums:
            assert [num] in result
    
    # Correctness validation
    def test_subsets_no_duplicates_in_result(self):
        """Test that result contains no duplicate subsets for unique input."""
        nums = [1, 2, 3, 4]
        result = self.solution.subsets(nums)
        
        # Convert to tuples for hashability and check uniqueness
        result_tuples = [tuple(sorted(subset)) for subset in result]
        assert len(result_tuples) == len(set(result_tuples))
    
    def test_subsets_all_combinations_present(self):
        """Test that all possible combinations are present."""
        nums = [1, 2, 3]
        result = self.solution.subsets(nums)
        
        # Generate all expected combinations
        expected = []
        for i in range(len(nums) + 1):
            for combo in combinations(nums, i):
                expected.append(list(combo))
        
        # Sort both for comparison
        result_sorted = sorted([sorted(subset) for subset in result])
        expected_sorted = sorted([sorted(subset) for subset in expected])
        
        assert result_sorted == expected_sorted
    
    def test_subsets_maintains_order_property(self):
        """Test that subsets maintain the relative order from input."""
        nums = [3, 1, 4, 2]
        result = self.solution.subsets(nums)
        
        # Check that elements in each subset maintain relative order from original
        for subset in result:
            if len(subset) > 1:
                indices = [nums.index(elem) for elem in subset]
                assert indices == sorted(indices)
    
    # Performance tests
    def test_subsets_performance_medium_input(self):
        """Test performance with medium-sized input."""
        nums = list(range(10))  # 10 elements, 2^10 = 1024 subsets
        
        start_time = time.time()
        result = self.solution.subsets(nums)
        end_time = time.time()
        
        assert len(result) == 1024
        assert end_time - start_time < 0.1  # Should complete within 100ms
    
    def test_subsets_performance_larger_input(self):
        """Test performance with larger input."""
        nums = list(range(15))  # 15 elements, 2^15 = 32768 subsets
        
        start_time = time.time()
        result = self.solution.subsets(nums)
        end_time = time.time()
        
        assert len(result) == 32768
        assert end_time - start_time < 1.0  # Should complete within 1 second
    
    def test_subsets_exponential_growth(self):
        """Test exponential growth behavior."""
        sizes = [5, 6, 7, 8]
        times = []
        
        for size in sizes:
            nums = list(range(size))
            start_time = time.time()
            result = self.solution.subsets(nums)
            end_time = time.time()
            
            times.append(end_time - start_time)
            assert len(result) == 2**size
        
        # Each step should roughly double the time (exponential growth)
        for i in range(1, len(times)):
            if times[i-1] > 0:
                ratio = times[i] / times[i-1]
                assert ratio < 10  # Allow some variance but should be reasonable
    
    # Algorithm-specific tests
    def test_subsets_iterative_building(self):
        """Test the iterative building process of the algorithm."""
        nums = [1, 2]
        
        # Manually trace the algorithm
        # Start: result = [[]]
        # After processing 1: result = [[], [1]]
        # After processing 2: result = [[], [1], [2], [1, 2]]
        
        result = self.solution.subsets(nums)
        expected = [[], [1], [2], [1, 2]]
        assert sorted(result) == sorted(expected)
    
    def test_subsets_step_by_step_validation(self):
        """Test step-by-step building for three elements."""
        nums = [1, 2, 3]
        result = self.solution.subsets(nums)
        
        # After processing all elements, we should have all 2^3 = 8 subsets
        assert len(result) == 8
        
        # Verify specific subsets exist
        required_subsets = [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]
        for subset in required_subsets:
            assert subset in result
    
    # Return type and structure validation
    def test_subsets_return_type(self):
        """Test that method returns list of lists."""
        nums = [1, 2]
        result = self.solution.subsets(nums)
        
        assert isinstance(result, list)
        for subset in result:
            assert isinstance(subset, list)
    
    def test_subsets_immutable_input(self):
        """Test that input list is not modified."""
        nums = [1, 2, 3]
        original = nums.copy()
        
        self.solution.subsets(nums)
        
        assert nums == original
    
    def test_subsets_independent_sublists(self):
        """Test that sublists in result are independent."""
        nums = [1, 2]
        result = self.solution.subsets(nums)
        
        # Modify one sublist
        if len(result) > 1:
            result[1].append(999)
            
            # Other sublists should not be affected
            for i, subset in enumerate(result):
                if i != 1:
                    assert 999 not in subset
    
    # Edge cases for different data types
    def test_subsets_mixed_positive_negative(self):
        """Test with mixed positive and negative numbers."""
        nums = [-2, -1, 0, 1, 2]
        result = self.solution.subsets(nums)
        
        assert len(result) == 32  # 2^5
        assert [] in result
        assert nums in result
        
        # Check some specific subsets
        assert [-2] in result
        assert [2] in result
        assert [-1, 1] in result
    
    def test_subsets_large_range_numbers(self):
        """Test with numbers in large range."""
        nums = [-1000, 0, 1000]
        result = self.solution.subsets(nums)
        
        expected = [[], [-1000], [0], [-1000, 0], [1000], [-1000, 1000], [0, 1000], [-1000, 0, 1000]]
        assert len(result) == 8
        assert sorted(result) == sorted(expected)
    
    # Comprehensive integration tests
    def test_subsets_comprehensive_validation(self):
        """Comprehensive validation with multiple test cases."""
        test_cases = [
            [],
            [1],
            [1, 2],
            [1, 2, 3],
            [0],
            [-1, 0, 1],
            [5, 4, 3, 2, 1],
            [10, 20, 30, 40]
        ]
        
        for nums in test_cases:
            result = self.solution.subsets(nums)
            
            # Basic validations
            assert len(result) == 2**len(nums)
            assert [] in result
            if nums:
                assert nums in result
            
            # All elements should appear in single-element subsets
            for num in nums:
                assert [num] in result
    
    def test_subsets_stress_test(self):
        """Stress test with various input patterns."""
        # Test with sequential numbers
        for size in range(1, 8):
            nums = list(range(size))
            result = self.solution.subsets(nums)
            assert len(result) == 2**size
        
        # Test with reverse sequential numbers
        for size in range(1, 8):
            nums = list(range(size-1, -1, -1))
            result = self.solution.subsets(nums)
            assert len(result) == 2**size
        
        # Test with alternating positive/negative
        nums = [-3, 2, -1, 4]
        result = self.solution.subsets(nums)
        assert len(result) == 16
    
    def test_subsets_mathematical_correctness(self):
        """Test mathematical correctness of subset generation."""
        nums = [1, 2, 3, 4]
        result = self.solution.subsets(nums)
        
        # Count subsets by size
        size_counts = {}
        for subset in result:
            size = len(subset)
            size_counts[size] = size_counts.get(size, 0) + 1
        
        # Verify binomial coefficients: C(n,k) for each k
        n = len(nums)
        from math import comb
        for k in range(n + 1):
            expected_count = comb(n, k)
            actual_count = size_counts.get(k, 0)
            assert actual_count == expected_count, f"Size {k}: expected {expected_count}, got {actual_count}"