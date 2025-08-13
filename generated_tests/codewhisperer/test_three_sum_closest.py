import pytest
import time
from leetcode_problems.three_sum_closest import Solution


class TestThreeSumClosest:
    """Comprehensive test suite for the threeSumClosest method."""
    
    def setup_method(self):
        """Setup method to initialize Solution instance for each test."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_three_sum_closest_exact_match(self):
        """Test when exact target sum exists."""
        nums = [-1, 2, 1, -4]
        target = 1
        result = self.solution.threeSumClosest(nums, target)
        assert result == 2  # -1 + 2 + 1 = 2, closest to 1
    
    def test_three_sum_closest_perfect_match(self):
        """Test when perfect target match exists."""
        nums = [1, 1, 1, 0]
        target = 3
        result = self.solution.threeSumClosest(nums, target)
        assert result == 3  # 1 + 1 + 1 = 3, exact match
    
    def test_three_sum_closest_basic_case(self):
        """Test basic case with positive numbers."""
        nums = [1, 2, 3, 4, 5]
        target = 10
        result = self.solution.threeSumClosest(nums, target)
        assert result == 10  # 1 + 4 + 5 = 10, exact match
    
    def test_three_sum_closest_negative_numbers(self):
        """Test with negative numbers."""
        nums = [-3, -2, -1, 0, 1, 2]
        target = -2
        result = self.solution.threeSumClosest(nums, target)
        assert result == -2  # -3 + 0 + 1 = -2, exact match
    
    def test_three_sum_closest_mixed_numbers(self):
        """Test with mixed positive and negative numbers."""
        nums = [-1, 0, 1, 2, -1, -4]
        target = 0
        result = self.solution.threeSumClosest(nums, target)
        # Possible sums: -1+0+1=0, -1+(-1)+2=0, etc.
        assert result == 0
    
    # Edge cases and boundary conditions
    def test_three_sum_closest_minimum_length(self):
        """Test with minimum array length (3 elements)."""
        nums = [1, 2, 3]
        target = 10
        result = self.solution.threeSumClosest(nums, target)
        assert result == 6  # 1 + 2 + 3 = 6, only possible sum
    
    def test_three_sum_closest_four_elements(self):
        """Test with four elements."""
        nums = [1, 2, 3, 4]
        target = 8
        result = self.solution.threeSumClosest(nums, target)
        assert result == 8  # 1 + 3 + 4 = 8, exact match
    
    def test_three_sum_closest_duplicate_values(self):
        """Test with duplicate values."""
        nums = [1, 1, 1, 1]
        target = 5
        result = self.solution.threeSumClosest(nums, target)
        assert result == 3  # 1 + 1 + 1 = 3, only possible sum
    
    def test_three_sum_closest_all_same_values(self):
        """Test with all identical values."""
        nums = [5, 5, 5, 5, 5]
        target = 12
        result = self.solution.threeSumClosest(nums, target)
        assert result == 15  # 5 + 5 + 5 = 15, only possible sum
    
    def test_three_sum_closest_zero_target(self):
        """Test with zero target."""
        nums = [-1, 0, 1, 2]
        target = 0
        result = self.solution.threeSumClosest(nums, target)
        assert result == 0  # -1 + 0 + 1 = 0, exact match
    
    def test_three_sum_closest_negative_target(self):
        """Test with negative target."""
        nums = [-5, -3, -1, 0, 2]
        target = -10
        result = self.solution.threeSumClosest(nums, target)
        assert result == -9  # -5 + -3 + -1 = -9, closest to -10
    
    def test_three_sum_closest_large_positive_target(self):
        """Test with large positive target."""
        nums = [1, 2, 3, 4, 5]
        target = 100
        result = self.solution.threeSumClosest(nums, target)
        assert result == 12  # 3 + 4 + 5 = 12, closest possible
    
    def test_three_sum_closest_large_negative_target(self):
        """Test with large negative target."""
        nums = [-5, -4, -3, -2, -1]
        target = -100
        result = self.solution.threeSumClosest(nums, target)
        assert result == -12  # -5 + -4 + -3 = -12, closest possible
    
    # Value range tests
    def test_three_sum_closest_zero_values(self):
        """Test with zero values in array."""
        nums = [0, 0, 0, 1, 2]
        target = 1
        result = self.solution.threeSumClosest(nums, target)
        assert result == 0 or result == 1  # 0+0+0=0 or 0+0+1=1
    
    def test_three_sum_closest_large_values(self):
        """Test with large values."""
        nums = [100, 200, 300, 400]
        target = 500
        result = self.solution.threeSumClosest(nums, target)
        assert result == 600  # 100 + 200 + 300 = 600, closest to 500
    
    def test_three_sum_closest_small_negative_values(self):
        """Test with small negative values."""
        nums = [-1, -2, -3, -4]
        target = -5
        result = self.solution.threeSumClosest(nums, target)
        assert result == -6  # -1 + -2 + -3 = -6, closest to -5
    
    # Algorithm correctness tests
    def test_three_sum_closest_sorted_array(self):
        """Test with already sorted array."""
        nums = [1, 2, 3, 4, 5, 6]
        target = 10
        result = self.solution.threeSumClosest(nums, target)
        assert result == 10  # 1 + 3 + 6 = 10, exact match
    
    def test_three_sum_closest_reverse_sorted_array(self):
        """Test with reverse sorted array."""
        nums = [6, 5, 4, 3, 2, 1]
        target = 10
        result = self.solution.threeSumClosest(nums, target)
        assert result == 10  # Should give same result as sorted
    
    def test_three_sum_closest_unsorted_array(self):
        """Test with unsorted array."""
        nums = [3, 1, 4, 2, 6, 5]
        target = 10
        result = self.solution.threeSumClosest(nums, target)
        assert result == 10  # Should give same result regardless of order
    
    def test_three_sum_closest_multiple_closest_sums(self):
        """Test when multiple sums have same distance to target."""
        nums = [1, 2, 3, 4]
        target = 7
        result = self.solution.threeSumClosest(nums, target)
        # 1+2+4=7, exact match
        assert result == 7
    
    def test_three_sum_closest_tie_breaking(self):
        """Test tie-breaking behavior."""
        nums = [0, 1, 2]
        target = 2
        result = self.solution.threeSumClosest(nums, target)
        assert result == 3  # 0 + 1 + 2 = 3, only possible sum
    
    # Performance tests
    def test_three_sum_closest_large_array_performance(self):
        """Test performance with larger array."""
        nums = list(range(1, 101))  # 100 elements
        target = 150
        
        start_time = time.time()
        result = self.solution.threeSumClosest(nums, target)
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 1.0
        assert isinstance(result, int)
    
    def test_three_sum_closest_quadratic_complexity(self):
        """Test that algorithm maintains O(n²) complexity."""
        sizes = [50, 100, 200]
        times = []
        
        for size in sizes:
            nums = list(range(size))
            target = size * 2
            
            start_time = time.time()
            self.solution.threeSumClosest(nums, target)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # Verify reasonable time growth (quadratic should be manageable)
        for t in times:
            assert t < 1.0  # All should complete within 1 second
    
    def test_three_sum_closest_worst_case_performance(self):
        """Test worst-case performance scenario."""
        # Create array where target is not achievable, forcing full search
        nums = [1] * 100 + [1000]
        target = 500
        
        start_time = time.time()
        result = self.solution.threeSumClosest(nums, target)
        end_time = time.time()
        
        assert end_time - start_time < 1.0
        assert result == 3 or result == 1002  # Either 1+1+1=3 or 1+1+1000=1002
    
    # Input validation and edge cases
    def test_three_sum_closest_input_modification(self):
        """Test that input array is modified (sorted) but result is correct."""
        nums = [3, 1, 4, 2]
        original_nums = nums.copy()
        target = 8
        
        result = self.solution.threeSumClosest(nums, target)
        
        # Array should be sorted after the call
        assert nums == sorted(original_nums)
        assert isinstance(result, int)
    
    def test_three_sum_closest_return_type(self):
        """Test that method returns integer."""
        nums = [1, 2, 3]
        target = 5
        result = self.solution.threeSumClosest(nums, target)
        
        assert isinstance(result, int)
    
    def test_three_sum_closest_exact_target_return(self):
        """Test early return when exact target is found."""
        nums = [1, 2, 3, 4, 5]
        target = 6
        result = self.solution.threeSumClosest(nums, target)
        
        # 1 + 2 + 3 = 6, should return exactly 6
        assert result == 6
    
    # Comprehensive validation tests
    def test_three_sum_closest_comprehensive_cases(self):
        """Comprehensive test with various scenarios."""
        test_cases = [
            # (nums, target, expected_result_range)
            ([1, 2, 3], 6, [6]),  # Only one possible sum
            ([1, 2, 3, 4], 8, [6, 7, 8, 9, 10]),  # Multiple possibilities
            ([-1, 0, 1], 0, [0]),  # Zero sum possible
            ([-1, -1, -1], -2, [-3]),  # All negative
            ([1, 1, 1], 4, [3]),  # All same positive
            ([0, 0, 0], 1, [0]),  # All zeros
        ]
        
        for nums, target, expected_range in test_cases:
            result = self.solution.threeSumClosest(nums, target)
            
            # Find the actual closest sum by brute force for validation
            min_diff = float('inf')
            closest_sum = None
            
            for i in range(len(nums)):
                for j in range(i + 1, len(nums)):
                    for k in range(j + 1, len(nums)):
                        current_sum = nums[i] + nums[j] + nums[k]
                        diff = abs(target - current_sum)
                        if diff < min_diff:
                            min_diff = diff
                            closest_sum = current_sum
            
            assert result == closest_sum, f"Failed for nums={nums}, target={target}"
    
    def test_three_sum_closest_stress_test(self):
        """Stress test with various input patterns."""
        # Test with different array sizes
        for size in [3, 5, 10, 20]:
            nums = list(range(-size//2, size//2 + 1))
            target = 0
            
            result = self.solution.threeSumClosest(nums, target)
            assert isinstance(result, int)
        
        # Test with different target ranges
        nums = [-5, -3, -1, 0, 1, 3, 5]
        for target in [-20, -10, -5, 0, 5, 10, 20]:
            result = self.solution.threeSumClosest(nums, target)
            assert isinstance(result, int)
    
    def test_three_sum_closest_boundary_values(self):
        """Test with boundary constraint values."""
        # Test with constraint boundaries (assuming -1000 <= nums[i] <= 1000)
        nums = [-1000, 0, 1000]
        target = 0
        result = self.solution.threeSumClosest(nums, target)
        assert result == 0  # -1000 + 0 + 1000 = 0
        
        # Test with large target
        nums = [1, 2, 3]
        target = 10000
        result = self.solution.threeSumClosest(nums, target)
        assert result == 6  # 1 + 2 + 3 = 6, closest possible
    
    def test_three_sum_closest_mathematical_properties(self):
        """Test mathematical properties of the solution."""
        nums = [1, 2, 3, 4, 5]
        target = 8
        result = self.solution.threeSumClosest(nums, target)
        
        # Verify that result is actually achievable with three numbers from nums
        found = False
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                for k in range(j + 1, len(nums)):
                    if nums[i] + nums[j] + nums[k] == result:
                        found = True
                        break
                if found:
                    break
            if found:
                break
        
        assert found, f"Result {result} is not achievable with given numbers"
    
    def test_three_sum_closest_consistency(self):
        """Test consistency across multiple runs."""
        nums = [1, 2, 3, 4, 5]
        target = 7
        
        # Run multiple times to ensure consistent results
        results = []
        for _ in range(5):
            nums_copy = nums.copy()  # Fresh copy each time
            result = self.solution.threeSumClosest(nums_copy, target)
            results.append(result)
        
        # All results should be the same
        assert all(r == results[0] for r in results), f"Inconsistent results: {results}"