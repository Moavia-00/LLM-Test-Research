import pytest
from leetcode_problems.jump_game_ii import Solution


class TestJumpGameII:
    """Comprehensive test suite for Jump Game II solution."""
    
    def setup_method(self):
        """Setup method to initialize Solution instance for each test."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_single_element_array(self):
        """Test with single element - should return 0 steps."""
        assert self.solution.jump([0]) == 0
        assert self.solution.jump([1]) == 0
        assert self.solution.jump([5]) == 0
    
    def test_two_element_array_reachable(self):
        """Test with two elements where target is reachable."""
        assert self.solution.jump([1, 0]) == 1
        assert self.solution.jump([2, 0]) == 1
        assert self.solution.jump([5, 0]) == 1
    
    def test_two_element_array_unreachable(self):
        """Test with two elements where target is unreachable."""
        assert self.solution.jump([0, 1]) == 0
    
    def test_leetcode_example_1(self):
        """Test LeetCode example: [2,3,1,1,4] -> 2 steps."""
        assert self.solution.jump([2, 3, 1, 1, 4]) == 2
    
    def test_leetcode_example_2(self):
        """Test LeetCode example: [2,3,0,1,4] -> 2 steps."""
        assert self.solution.jump([2, 3, 0, 1, 4]) == 2
    
    def test_optimal_path_selection(self):
        """Test that algorithm selects optimal path."""
        # Can reach end in 1 jump from index 0
        assert self.solution.jump([4, 1, 1, 1, 1]) == 1
        # Must take 3 jumps (0->1->2->4 or 0->2->3->4)
        assert self.solution.jump([2, 1, 1, 1, 1]) == 3
    
    def test_greedy_choice_correctness(self):
        """Test greedy algorithm makes correct choices."""
        # Should choose path that maximizes reach
        assert self.solution.jump([1, 3, 2, 1, 4]) == 2
        # This case is unreachable due to 0 at index 3
        assert self.solution.jump([3, 2, 1, 0, 4]) == 0
    
    # Edge cases and boundary conditions
    def test_all_zeros_except_unreachable_end(self):
        """Test array with zeros that makes end unreachable."""
        assert self.solution.jump([0, 0, 0]) == 0
        assert self.solution.jump([1, 0, 0, 0]) == 0
    
    def test_minimum_jumps_required(self):
        """Test cases requiring minimum number of jumps."""
        # Each element allows exactly one step forward
        assert self.solution.jump([1, 1, 1, 1, 1]) == 4
        assert self.solution.jump([1, 1, 1]) == 2
    
    def test_maximum_jump_values(self):
        """Test with large jump values."""
        # Large values that can reach end immediately
        assert self.solution.jump([1000, 1, 1, 1]) == 1
        assert self.solution.jump([10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]) == 1
    
    def test_alternating_reachability(self):
        """Test arrays with alternating reachable/unreachable patterns."""
        assert self.solution.jump([2, 0, 2, 0, 1]) == 2
        assert self.solution.jump([3, 0, 0, 2, 0, 1]) == 2
    
    def test_barely_reachable_end(self):
        """Test cases where end is just barely reachable."""
        assert self.solution.jump([1, 1, 1, 0]) == 3
        # This case is unreachable - can't get past index 2
        assert self.solution.jump([2, 1, 0, 1]) == 0
    
    def test_multiple_optimal_paths(self):
        """Test cases with multiple paths of same length."""
        # Multiple ways to reach end in 3 steps
        assert self.solution.jump([2, 2, 1, 1, 1]) == 3
    
    # Performance and stress tests
    def test_large_array_all_ones(self):
        """Test performance with large array of ones."""
        large_array = [1] * 1000
        result = self.solution.jump(large_array)
        assert result == 999  # n-1 jumps needed
    
    def test_large_array_optimal_case(self):
        """Test performance with large array, optimal case."""
        # First element can reach end directly
        large_array = [1000] + [1] * 999
        result = self.solution.jump(large_array)
        assert result == 1
    
    def test_large_array_worst_case(self):
        """Test performance with large array, worst case scenario."""
        # Pattern that requires many jumps but is still reachable
        array = []
        for i in range(100):
            array.extend([2, 1])
        result = self.solution.jump(array)
        assert result > 0  # Should be reachable
    
    # Error handling and input validation
    def test_empty_array_handling(self):
        """Test behavior with empty array."""
        # Empty array should return 0 (no jumps needed)
        assert self.solution.jump([]) == 0
    
    def test_negative_values(self):
        """Test behavior with negative jump values."""
        # Negative values should be treated as 0 (no forward progress)
        assert self.solution.jump([-1, 2, 1]) == 0  # Can't progress from index 0
        assert self.solution.jump([2, -1, 1]) == 1   # Can skip negative value
    
    def test_zero_at_start(self):
        """Test arrays starting with zero."""
        assert self.solution.jump([0, 1, 2]) == 0  # Can't move from start
        assert self.solution.jump([0, 0, 0]) == 0  # Completely stuck
    
    # Bug detection tests
    def test_off_by_one_errors(self):
        """Test for potential off-by-one errors in implementation."""
        # Test boundary conditions around array indices
        assert self.solution.jump([1, 0]) == 1
        assert self.solution.jump([2, 1, 0]) == 1
    
    def test_maxreach_calculation(self):
        """Test maxReach calculation correctness."""
        # Verify maxReach is calculated correctly
        assert self.solution.jump([3, 1, 1, 1]) == 1  # maxReach should be 3
        assert self.solution.jump([1, 2, 1, 1]) == 2  # maxReach progression
    
    def test_step_counting_accuracy(self):
        """Test that step counting is accurate."""
        # Verify steps are incremented at correct times
        assert self.solution.jump([1, 1, 1, 1]) == 3
        assert self.solution.jump([2, 1, 1, 1]) == 2
        assert self.solution.jump([3, 1, 1, 1]) == 1
    
    def test_unreachable_detection(self):
        """Test detection of unreachable end positions."""
        # Cases where algorithm should return 0 (unreachable)
        assert self.solution.jump([1, 0, 1]) == 0
        assert self.solution.jump([2, 0, 0, 1]) == 0
        assert self.solution.jump([0, 1, 1, 1]) == 0
    
    # Specific algorithm behavior tests
    def test_lastreach_update_timing(self):
        """Test that lastReach is updated at correct times."""
        # This tests the core algorithm logic
        result = self.solution.jump([2, 3, 1, 1, 4])
        assert result == 2
    
    def test_index_boundary_conditions(self):
        """Test behavior at array boundaries."""
        # Test when index approaches array length
        assert self.solution.jump([1, 1, 0]) == 2
        assert self.solution.jump([2, 0, 0]) == 1
    
    # Regression tests for common mistakes
    def test_typo_in_variable_name(self):
        """Test that handles the typo 'lastRearch' correctly."""
        # The original code has 'lastRearch' instead of 'lastReach'
        # This test ensures the algorithm still works despite the typo
        assert self.solution.jump([2, 3, 1, 1, 4]) == 2
    
    def test_final_condition_check(self):
        """Test the final condition: maxReach == len(nums) - 1."""
        # Test cases where this condition matters
        assert self.solution.jump([1, 1, 1]) == 2  # Exactly reachable
        assert self.solution.jump([1, 1, 0]) == 2  # Exactly reachable
        assert self.solution.jump([1, 0, 1]) == 0  # Not reachable