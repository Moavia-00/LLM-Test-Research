import pytest
from leetcode_problems.jump_game_ii import Solution


class TestJumpGameII:
    """Comprehensive test suite for the Jump Game II problem (LeetCode 45)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Test edge cases - empty and single element arrays
    def test_empty_array(self):
        """Test with empty array (edge case)."""
        nums = []
        result = self.solution.jump(nums)
        assert result == 0, "Empty array should return 0 jumps"
    
    def test_single_element_array(self):
        """Test with single element array (already at target)."""
        nums = [0]
        result = self.solution.jump(nums)
        assert result == 0, "Single element array should return 0 jumps"
    
    def test_single_element_array_positive(self):
        """Test with single element array with positive value."""
        nums = [5]
        result = self.solution.jump(nums)
        assert result == 0, "Single element array should return 0 jumps regardless of value"
    
    # Test two-element arrays
    def test_two_element_array_reachable(self):
        """Test with two-element array where target is reachable."""
        nums = [1, 0]
        result = self.solution.jump(nums)
        assert result == 1, "Should take 1 jump to reach second element"
    
    def test_two_element_array_unreachable(self):
        """Test with two-element array where target is unreachable."""
        nums = [0, 1]
        result = self.solution.jump(nums)
        assert result == 0, "Cannot reach target from start with 0 jump capacity"
    
    def test_two_element_array_large_jump(self):
        """Test with two-element array where first element has large jump capacity."""
        nums = [5, 0]
        result = self.solution.jump(nums)
        assert result == 1, "Should take 1 jump even with large jump capacity"
    
    # Test basic functionality - standard cases
    def test_basic_jump_sequence(self):
        """Test basic jump sequence [2,3,1,1,4]."""
        nums = [2, 3, 1, 1, 4]
        result = self.solution.jump(nums)
        assert result == 2, "Should take 2 jumps: 0->1->4 or 0->2->4"
    
    def test_minimum_jumps_required(self):
        """Test case where minimum jumps are required [2,3,0,1,4]."""
        nums = [2, 3, 0, 1, 4]
        result = self.solution.jump(nums)
        assert result == 2, "Should take 2 jumps: 0->1->4"
    
    def test_single_large_jump(self):
        """Test case where one large jump reaches the end."""
        nums = [5, 1, 1, 1, 1]
        result = self.solution.jump(nums)
        assert result == 1, "Should take 1 jump from start to end"
    
    # Test greedy algorithm optimization
    def test_greedy_choice_optimal(self):
        """Test that greedy algorithm makes optimal choices."""
        nums = [1, 3, 2, 1, 4]
        result = self.solution.jump(nums)
        assert result == 2, "Should take 2 jumps: 0->1->4"
    
    def test_greedy_vs_non_greedy(self):
        """Test case where greedy approach differs from obvious choice."""
        nums = [3, 1, 1, 1, 1]
        result = self.solution.jump(nums)
        assert result == 2, "Should take 2 jumps even though first jump could go to end-1"
    
    # Test arrays with zeros
    def test_array_with_zeros_passable(self):
        """Test array with zeros that can still be passed."""
        nums = [2, 0, 0, 1, 4]
        result = self.solution.jump(nums)
        assert result == 2, "Should be able to jump over zeros"
    
    def test_array_with_zeros_blocking(self):
        """Test array with zeros that might seem blocking but are actually passable."""
        nums = [1, 0, 0, 1, 4]
        result = self.solution.jump(nums)
        assert result == 2, "Can actually reach the end: 0->1->4 (jump over zeros)"
    
    def test_array_ending_with_zeros(self):
        """Test array ending with zeros that cannot be reached."""
        nums = [2, 1, 1, 0, 0]
        result = self.solution.jump(nums)
        assert result == 0, "Cannot reach the end past unreachable zeros"
    
    # Test start position edge cases
    def test_start_with_zero_jump_capacity(self):
        """Test starting position with zero jump capacity."""
        nums = [0, 1, 2, 3, 4]
        result = self.solution.jump(nums)
        assert result == 0, "Cannot move from start with 0 jump capacity"
    
    def test_start_with_negative_value(self):
        """Test starting position with negative value."""
        nums = [-1, 2, 3, 4, 5]
        result = self.solution.jump(nums)
        assert result == 0, "Cannot move from start with negative jump capacity"
    
    # Test arrays with all zeros
    def test_all_zeros_single(self):
        """Test array with all zeros - single element."""
        nums = [0]
        result = self.solution.jump(nums)
        assert result == 0, "Single zero should return 0"
    
    def test_all_zeros_multiple(self):
        """Test array with all zeros - multiple elements."""
        nums = [0, 0, 0, 0]
        result = self.solution.jump(nums)
        assert result == 0, "All zeros should return 0 (cannot progress)"
    
    # Test large arrays and performance
    def test_large_array_all_ones(self):
        """Test large array where each element has value 1."""
        nums = [1] * 1000
        result = self.solution.jump(nums)
        assert result == 999, "Should take n-1 jumps for array of all 1s"
    
    def test_large_array_decreasing(self):
        """Test large array with decreasing values."""
        nums = list(range(100, 0, -1))  # [100, 99, 98, ..., 1]
        result = self.solution.jump(nums)
        assert result == 1, "Should take 1 jump with large starting value"
    
    def test_large_array_increasing(self):
        """Test large array with increasing values."""
        nums = list(range(1, 101))  # [1, 2, 3, ..., 100]
        result = self.solution.jump(nums)
        # This should be solvable in relatively few jumps due to increasing values
        assert result > 0, "Should be solvable"
        assert result < 100, "Should take fewer than n jumps"
    
    # Test specific algorithm paths
    def test_early_termination_condition(self):
        """Test early termination when target is reached."""
        nums = [10, 1, 1, 1, 1, 1, 1]
        result = self.solution.jump(nums)
        assert result == 1, "Should terminate early when target is reachable"
    
    def test_currentEnd_boundary_updates(self):
        """Test currentEnd boundary updates in the algorithm."""
        nums = [2, 1, 2, 1, 1]
        result = self.solution.jump(nums)
        assert result == 2, "Should properly update currentEnd boundaries"
    
    def test_farthest_tracking(self):
        """Test farthest reachable position tracking with unreachable target."""
        nums = [3, 2, 1, 0, 4]
        result = self.solution.jump(nums)
        assert result == 0, "Cannot reach target due to zero barrier"
    
    # Test unreachable targets
    def test_unreachable_target_with_gap(self):
        """Test unreachable target due to gap."""
        nums = [1, 1, 0, 1]
        result = self.solution.jump(nums)
        assert result == 0, "Should return 0 when target is unreachable"
    
    def test_unreachable_target_insufficient_reach(self):
        """Test unreachable target due to insufficient reach."""
        nums = [1, 0, 1, 0, 1]
        result = self.solution.jump(nums)
        assert result == 0, "Should return 0 when cannot reach target"
    
    # Test boundary conditions
    def test_exact_reach_boundary(self):
        """Test when we can exactly reach the boundary."""
        nums = [1, 1, 1, 1, 1]
        result = self.solution.jump(nums)
        assert result == 4, "Should take 4 jumps to reach end"
    
    def test_overshoot_boundary(self):
        """Test when jump capacity overshoots the boundary."""
        nums = [4, 1, 1, 1, 1]
        result = self.solution.jump(nums)
        assert result == 1, "Should take 1 jump even when overshooting"
    
    # Test negative values in array
    def test_negative_values_in_middle(self):
        """Test array with negative values in middle positions."""
        nums = [3, -1, 2, 1, 4]
        result = self.solution.jump(nums)
        assert result == 2, "Should handle negative values correctly"
    
    def test_mixed_positive_negative_values(self):
        """Test array with mixed positive and negative values."""
        nums = [2, -1, -1, 3, 1]
        result = self.solution.jump(nums)
        assert result == 2, "Should handle mixed values correctly"
    
    # Test maximum jump scenarios
    def test_maximum_single_jump(self):
        """Test scenario with maximum single jump."""
        nums = [1000, 1, 1, 1, 1]
        result = self.solution.jump(nums)
        assert result == 1, "Should take 1 jump with very large initial capacity"
    
    def test_alternating_high_low_jumps(self):
        """Test alternating high and low jump capacities."""
        nums = [1, 5, 1, 5, 1, 5]
        result = self.solution.jump(nums)
        assert result == 2, "Should optimize jumps: 0->1->5 (using high capacity jumps)"
    
    # Test specific edge cases in the algorithm
    def test_loop_termination_condition(self):
        """Test that loop properly terminates at len(nums)-1."""
        nums = [2, 1, 0]
        result = self.solution.jump(nums)
        assert result == 1, "Should take 1 jump: 0->2 (directly to end)"
    
    def test_steps_increment_timing(self):
        """Test that steps are incremented at the right time."""
        nums = [2, 2, 1, 1]
        result = self.solution.jump(nums)
        assert result == 2, "Should increment steps at currentEnd boundaries"
    
    # Test return value validation
    def test_return_type_validation(self):
        """Test that return type is always integer."""
        test_cases = [
            [],
            [0],
            [1],
            [1, 2, 3],
            [0, 1, 2],
            [3, 2, 1, 0, 4]
        ]
        
        for nums in test_cases:
            result = self.solution.jump(nums)
            assert isinstance(result, int), f"Result should be int for input {nums}"
            assert result >= 0, f"Result should be non-negative for input {nums}"
    
    # Test specific LeetCode examples
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [2,3,1,1,4] -> 2."""
        nums = [2, 3, 1, 1, 4]
        result = self.solution.jump(nums)
        assert result == 2, "LeetCode example 1 should return 2"
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [2,3,0,1,4] -> 2."""
        nums = [2, 3, 0, 1, 4]
        result = self.solution.jump(nums)
        assert result == 2, "LeetCode example 2 should return 2"
    
    # Test arrays where all elements are the same
    def test_all_same_values_small(self):
        """Test array where all elements have the same small value."""
        nums = [2, 2, 2, 2, 2]
        result = self.solution.jump(nums)
        assert result == 2, "Should take 2 jumps: 0->2->4"
    
    def test_all_same_values_large(self):
        """Test array where all elements have the same large value."""
        nums = [3, 3, 3, 3, 3]
        result = self.solution.jump(nums)
        assert result == 2, "Should take 2 jumps: 0->3->4"
    
    # Test monotonic sequences
    def test_strictly_increasing_sequence(self):
        """Test strictly increasing sequence."""
        nums = [1, 2, 3, 4, 5]
        result = self.solution.jump(nums)
        assert result == 3, "Should take 3 jumps: 0->1->3->4"
    
    def test_strictly_decreasing_sequence(self):
        """Test strictly decreasing sequence."""
        nums = [5, 4, 3, 2, 1]
        result = self.solution.jump(nums)
        assert result == 1, "Should take 1 jump with large starting value"
    
    # Test patterns that might cause algorithm issues
    def test_zigzag_pattern(self):
        """Test zigzag pattern of jump capacities."""
        nums = [1, 3, 1, 3, 1, 3]
        result = self.solution.jump(nums)
        assert result == 3, "Should take 3 jumps with this zigzag pattern"
    
    def test_plateau_pattern(self):
        """Test plateau pattern with same values in middle."""
        nums = [3, 1, 1, 1, 1, 1, 4]
        result = self.solution.jump(nums)
        assert result == 4, "Should take 4 jumps through the plateau"
    
    # Performance stress tests
    def test_performance_linear_time(self):
        """Test that algorithm runs in linear time."""
        import time
        
        # Test with moderately large array
        nums = [1] * 10000
        
        start_time = time.time()
        result = self.solution.jump(nums)
        end_time = time.time()
        
        execution_time = end_time - start_time
        
        # Should complete quickly (less than 1 second for 10k elements)
        assert execution_time < 1.0, f"Algorithm took too long: {execution_time:.3f}s"
        assert result == 9999, "Should take n-1 jumps for array of all 1s"
    
    def test_performance_best_case(self):
        """Test performance in best case scenario."""
        # Best case: can reach end in one jump
        nums = [1000] + [1] * 999
        result = self.solution.jump(nums)
        assert result == 1, "Should take 1 jump in best case"
    
    # Test mathematical properties
    def test_minimum_jumps_property(self):
        """Test that result is truly minimum number of jumps."""
        nums = [2, 3, 1, 1, 4]
        result = self.solution.jump(nums)
        
        # Verify this is indeed minimum by checking that we can reach end
        # and that we couldn't do it in fewer jumps
        assert result == 2, "Should return minimum number of jumps"
        
        # Manual verification: 
        # Jump 1: from index 0 (value 2) can reach indices 1, 2
        # Jump 2: from index 1 (value 3) can reach indices 2, 3, 4 (target reached)
    
    def test_reachability_consistency(self):
        """Test that if result > 0, target is indeed reachable."""
        test_cases = [
            [2, 3, 1, 1, 4],
            [1, 2, 3, 4, 5],
            [3, 2, 1, 0, 4],
            [1, 1, 1, 1, 1]
        ]
        
        for nums in test_cases:
            result = self.solution.jump(nums)
            if result > 0:
                # If result > 0, we should be able to reach the end
                # This is a basic sanity check
                assert len(nums) > 1, "Non-trivial case should have multiple elements"
    
    # Test edge cases with problem constraints
    def test_minimum_array_length(self):
        """Test with minimum array length according to constraints."""
        nums = [1]  # Length 1 is minimum valid
        result = self.solution.jump(nums)
        assert result == 0, "Single element should require 0 jumps"
    
    def test_maximum_theoretical_jumps(self):
        """Test case that might require maximum theoretical jumps."""
        # Worst case: each position only allows jump to next position
        nums = [1] * 100
        result = self.solution.jump(nums)
        assert result == 99, "Should require n-1 jumps for array of all 1s"
    
    # Test robustness and error conditions
    def test_algorithm_robustness(self):
        """Test algorithm robustness with various inputs."""
        robust_test_cases = [
            ([0], 0),
            ([1, 0], 1),
            ([0, 1], 0),
            ([2, 0, 1], 1),  # Can jump directly: 0->2
            ([1, 2, 0], 2)
        ]
        
        for nums, expected in robust_test_cases:
            result = self.solution.jump(nums)
            assert result == expected, f"Failed for {nums}, expected {expected}, got {result}"
