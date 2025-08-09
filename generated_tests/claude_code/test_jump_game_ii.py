import pytest
import time
import random
from leetcode_problems.jump_game_ii import Solution


class TestJumpGameII:
    """
    Test suite for the Jump Game II implementation using the corrected greedy algorithm.
    
    This tests the minimum number of jumps required to reach the last index
    in an array where each element represents the maximum jump length from that position.
    """
    
    def setup_method(self):
        self.solution = Solution()

    def test_single_element(self):
        """Test with single element array"""
        assert self.solution.jump([0]) == 0
        assert self.solution.jump([5]) == 0
        assert self.solution.jump([1]) == 0

    def test_two_elements(self):
        """Test with two element arrays"""
        assert self.solution.jump([1, 0]) == 1
        assert self.solution.jump([2, 0]) == 1
        assert self.solution.jump([5, 0]) == 1
        assert self.solution.jump([0, 1]) == 0  # Can't move from start

    def test_basic_examples_from_problem(self):
        """Test basic examples from the problem description"""
        assert self.solution.jump([2, 3, 1, 1, 4]) == 2
        assert self.solution.jump([2, 3, 0, 1, 4]) == 2

    def test_minimum_jumps_required(self):
        """Test cases requiring minimum number of jumps"""
        assert self.solution.jump([1, 1, 1, 1]) == 3
        assert self.solution.jump([1, 2, 1, 1, 1]) == 3

    def test_optimal_path_selection(self):
        """Test that algorithm selects optimal path"""
        assert self.solution.jump([2, 1, 1, 1, 1]) == 3
        assert self.solution.jump([3, 2, 1, 1, 1]) == 2
        assert self.solution.jump([4, 1, 1, 1, 1]) == 1  # Can reach end in one jump

    def test_large_jumps(self):
        """Test with large jump values"""
        assert self.solution.jump([10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]) == 1
        assert self.solution.jump([5, 1, 1, 1, 1]) == 1  # First jump reaches end

    def test_unreachable_target(self):
        """Test cases where target is unreachable"""
        assert self.solution.jump([1, 0, 0]) == 0
        assert self.solution.jump([2, 0, 0, 0]) == 0
        assert self.solution.jump([1, 2, 0, 0]) == 2  # Can reach: 0->1->2->3

    def test_zero_at_start(self):
        """Test arrays starting with zero"""
        assert self.solution.jump([0]) == 0
        assert self.solution.jump([0, 1, 2]) == 0
        assert self.solution.jump([0, 0, 0]) == 0

    def test_can_reach_exactly(self):
        """Test cases where we can reach exactly the last index"""
        assert self.solution.jump([1, 1, 1]) == 2
        assert self.solution.jump([2, 0, 0]) == 1
        assert self.solution.jump([3, 0, 0, 0]) == 1

    def test_multiple_optimal_paths(self):
        """Test cases with multiple optimal paths"""
        assert self.solution.jump([2, 2, 1, 1, 1]) == 3
        assert self.solution.jump([1, 3, 1, 1, 1]) == 2
        assert self.solution.jump([3, 1, 2, 1, 1]) == 2

    def test_greedy_choice_validation(self):
        """Test that greedy algorithm makes correct choices"""
        # Should choose the jump that allows reaching furthest
        assert self.solution.jump([5, 6, 4, 4, 6, 9, 4, 4, 7, 4, 4, 8, 2, 6, 8, 1, 5, 9, 6, 5, 2, 7, 9, 7, 9, 6, 9, 4, 1, 6, 8, 8, 4, 4, 2, 0, 3, 8, 5]) == 5

    def test_edge_case_boundaries(self):
        """Test boundary conditions"""
        assert self.solution.jump([1]) == 0
        assert self.solution.jump([2, 1]) == 1
        assert self.solution.jump([1, 1, 1]) == 2

    def test_maximum_jump_at_start(self):
        """Test when first element can reach the end directly"""
        assert self.solution.jump([4, 1, 1, 1, 1]) == 1
        assert self.solution.jump([10, 1, 1, 1]) == 1

    def test_decreasing_values(self):
        """Test array with decreasing values"""
        assert self.solution.jump([5, 4, 3, 2, 1]) == 1  # First jump reaches end
        assert self.solution.jump([4, 3, 2, 1, 0]) == 1  # First jump reaches end

    def test_all_ones(self):
        """Test array with all ones"""
        assert self.solution.jump([1, 1, 1, 1, 1]) == 4
        assert self.solution.jump([1, 1, 1]) == 2

    def test_early_termination_possible(self):
        """Test cases where we can reach end early"""
        assert self.solution.jump([3, 2, 1, 0, 4]) == 0  # Gap at index 3
        assert self.solution.jump([4, 1, 1, 0]) == 1

    def test_complex_reachability(self):
        """Test complex reachability scenarios"""
        assert self.solution.jump([1, 3, 2]) == 2
        assert self.solution.jump([2, 3, 1, 4]) == 2
        assert self.solution.jump([7, 0, 9, 6, 9, 6, 1, 7, 9, 0, 1, 2, 9, 0, 3]) == 2

    def test_alternating_pattern(self):
        """Test alternating high-low jump values"""
        assert self.solution.jump([1, 3, 1, 2, 1]) == 2
        assert self.solution.jump([2, 1, 3, 1, 1]) == 2

    def test_algorithm_correctness_validation(self):
        """Test algorithm correctness with specific cases"""
        # Case where greedy choice needs validation
        assert self.solution.jump([2, 3, 1, 4]) == 2
        # Case with multiple optimal paths
        assert self.solution.jump([3, 1, 2, 4]) == 1  # First jump reaches end
        # Case where early positions have better reach
        assert self.solution.jump([1, 4, 1, 1, 1]) == 2


class TestJumpGameIIPerformance:
    """Test suite for performance characteristics and optimization validation."""
    
    def setup_method(self):
        self.solution = Solution()

    def test_large_array_reachable(self):
        """Test performance with large reachable array"""
        large_array = [1] * 1000
        result = self.solution.jump(large_array)
        assert result == 999

    def test_large_array_optimal(self):
        """Test performance with large array requiring few jumps"""
        large_array = [999] + [1] * 999
        result = self.solution.jump(large_array)
        assert result == 1

    def test_worst_case_scenario(self):
        """Test worst case performance scenario"""
        # Array where each position can only reach the next position
        worst_case = [1] * 100
        result = self.solution.jump(worst_case)
        assert result == 99

    def test_performance_timing(self):
        """Test that algorithm completes in reasonable time"""
        # Test with moderately large array
        test_array = [2] * 1000
        
        start_time = time.time()
        result = self.solution.jump(test_array)
        duration = time.time() - start_time
        
        assert result > 0  # Should find a path
        assert duration < 1.0, f"Algorithm took too long: {duration} seconds"

    def test_early_termination_performance(self):
        """Test that algorithm terminates early when possible"""
        # Create array where we can reach end quickly
        early_term_array = [1000] + [1] * 500
        
        start_time = time.time()
        result = self.solution.jump(early_term_array)
        duration = time.time() - start_time
        
        assert result == 1
        assert duration < 0.1, f"Early termination too slow: {duration} seconds"


class TestJumpGameIIEdgeCases:
    """Test suite for edge cases and boundary conditions."""
    
    def setup_method(self):
        self.solution = Solution()

    def test_empty_array_handling(self):
        """Test behavior with empty array"""
        # Note: Based on problem constraints, empty array shouldn't occur
        # but testing robustness
        try:
            result = self.solution.jump([])
            assert result == 0
        except (IndexError, ValueError):
            # Expected behavior for empty array
            pass

    def test_maximum_value_boundaries(self):
        """Test with maximum possible values"""
        assert self.solution.jump([1000, 0]) == 1
        assert self.solution.jump([0, 1000]) == 0

    def test_negative_values_handling(self):
        """Test behavior with negative values"""
        # Negative values should be treated as 0 (can't jump backwards)
        assert self.solution.jump([-1, 2, 3]) == 0  # Can't move from start
        assert self.solution.jump([1, -1, 3]) == 0  # Can't pass negative value

    def test_zero_values_mixed(self):
        """Test arrays with zero values mixed in"""
        assert self.solution.jump([2, 0, 0, 1, 4]) == 2
        assert self.solution.jump([3, 0, 0, 0, 4]) == 0  # Can't reach past zeros
        assert self.solution.jump([1, 0, 2]) == 0  # Can't pass the zero

    def test_just_reachable_scenarios(self):
        """Test scenarios where target is just barely reachable"""
        assert self.solution.jump([1, 1, 0]) == 2
        assert self.solution.jump([2, 0, 0]) == 1
        assert self.solution.jump([1, 2, 0, 0]) == 2

    def test_large_single_jump(self):
        """Test with very large single jump values"""
        assert self.solution.jump([10000, 1, 1, 1]) == 1
        assert self.solution.jump([1, 10000, 1]) == 2


class TestJumpGameIIErrorHandling:
    """Test suite for error handling and robustness."""
    
    def setup_method(self):
        self.solution = Solution()

    def test_none_input_handling(self):
        """Test behavior with None input"""
        try:
            result = self.solution.jump(None)
            # If it doesn't raise an exception, should handle gracefully
            assert result == 0
        except (TypeError, AttributeError):
            # Expected behavior for None input
            pass

    def test_input_validation_robustness(self):
        """Test robustness against various input types"""
        # Test with valid inputs that are at boundary conditions
        valid_inputs = [
            [0],
            [1],
            [1, 0],
            [2, 1],
            [0, 1, 2]
        ]
        
        for test_input in valid_inputs:
            result = self.solution.jump(test_input)
            assert isinstance(result, int), f"Should return integer for {test_input}"
            assert result >= 0, f"Should return non-negative result for {test_input}"

    def test_malformed_input_robustness(self):
        """Test robustness with potentially malformed inputs"""
        # These should not crash the algorithm
        test_cases = [
            [0, 0, 0, 0],  # All zeros
            [1, 0, 0, 0],  # Can't reach end
            [-1, -2, -3],  # All negative
        ]
        
        for test_case in test_cases:
            try:
                result = self.solution.jump(test_case)
                assert isinstance(result, int)
                assert result >= 0
            except Exception as e:
                # Some exceptions might be acceptable for invalid input
                assert isinstance(e, (TypeError, ValueError, IndexError))


class TestJumpGameIIBugDetection:
    """Test suite designed to catch common bugs and implementation issues."""
    
    def setup_method(self):
        self.solution = Solution()

    def test_index_boundary_bugs(self):
        """Test for index out of bounds bugs"""
        assert self.solution.jump([1, 2]) == 1
        assert self.solution.jump([2, 1]) == 1

    def test_infinite_loop_prevention(self):
        """Test cases that could cause infinite loops"""
        # These should terminate and return appropriate results
        assert self.solution.jump([0, 0, 0]) == 0
        assert self.solution.jump([1, 0, 0]) == 0

    def test_return_value_correctness(self):
        """Test return value correctness"""
        # Should return actual minimum steps when reachable
        assert self.solution.jump([2, 3, 1, 1, 4]) == 2
        # Should return 0 when unreachable
        assert self.solution.jump([3, 2, 1, 0, 4]) == 0

    def test_algorithm_state_management(self):
        """Test that algorithm manages state variables correctly"""
        # Test cases that might expose state management bugs
        test_cases = [
            ([2, 3, 1, 1, 4], 2),
            ([2, 3, 0, 1, 4], 2),
            ([1, 1, 1, 1], 3),
            ([1], 0),
            ([0], 0)
        ]
        
        for nums, expected in test_cases:
            assert self.solution.jump(nums) == expected

    def test_greedy_algorithm_correctness(self):
        """Test greedy algorithm makes optimal choices"""
        # Cases where greedy choice needs to be validated
        test_cases = [
            ([2, 3, 1, 1, 4], 2),  # Choose 3 over 1 at second position
            ([5, 4, 3, 2, 1, 0], 1),  # Choose 5 initially (reaches end)
            ([1, 4, 1, 1, 1], 2),  # Choose 4 at second position
        ]
        
        for nums, expected in test_cases:
            result = self.solution.jump(nums)
            assert result == expected, f"Failed greedy test for {nums}: expected {expected}, got {result}"

    def test_edge_case_off_by_one(self):
        """Test for off-by-one errors"""
        # These are common sources of off-by-one errors
        assert self.solution.jump([1, 2, 3]) == 2
        assert self.solution.jump([3, 2, 1]) == 1
        assert self.solution.jump([2, 1, 3]) == 1  # First jump can reach end

    def test_loop_termination_conditions(self):
        """Test loop termination conditions"""
        # Test cases that verify proper loop termination
        assert self.solution.jump([4, 1, 1, 1, 1]) == 1  # Should break early
        assert self.solution.jump([1, 1, 1, 1]) == 3     # Should complete full loop


class TestJumpGameIIIntegration:
    """Integration test suite for comprehensive validation."""
    
    def setup_method(self):
        self.solution = Solution()

    def test_comprehensive_algorithm_validation(self):
        """Comprehensive test covering many scenarios"""
        test_scenarios = [
            # (input, expected_output, description)
            ([0], 0, "Single zero"),
            ([1], 0, "Single one"),
            ([2, 1], 1, "Two elements"),
            ([1, 1, 1], 2, "All ones"),
            ([2, 3, 1, 1, 4], 2, "LeetCode example 1"),
            ([2, 3, 0, 1, 4], 2, "LeetCode example 2"),
            ([1, 0, 0], 0, "Unreachable"),
            ([3, 2, 1, 0, 4], 0, "Gap in path"),
            ([5, 1, 1, 1, 1], 1, "Large first jump"),
            ([1, 4, 1, 1, 1], 2, "Large middle jump"),
        ]
        
        for nums, expected, description in test_scenarios:
            result = self.solution.jump(nums)
            assert result == expected, f"Failed for {description}: input={nums}, expected={expected}, got={result}"

    def test_random_case_validation(self):
        """Test with randomly generated valid cases"""
        random.seed(42)  # For reproducible tests
        
        for _ in range(20):
            # Generate random array
            size = random.randint(1, 20)
            nums = [random.randint(0, size) for _ in range(size)]
            
            # Execute algorithm
            result = self.solution.jump(nums)
            
            # Basic validation
            assert isinstance(result, int)
            assert result >= 0
            
            # If result > 0, verify it's plausible
            if result > 0:
                assert result < size, f"Result {result} too large for array size {size}"

    def test_algorithm_consistency(self):
        """Test algorithm consistency across multiple runs"""
        test_arrays = [
            [2, 3, 1, 1, 4],
            [2, 3, 0, 1, 4],
            [1, 1, 1, 1, 1],
            [5, 4, 3, 2, 1, 0]
        ]
        
        for nums in test_arrays:
            # Run multiple times to ensure consistency
            results = [self.solution.jump(nums.copy()) for _ in range(5)]
            
            # All results should be identical
            assert all(r == results[0] for r in results), f"Inconsistent results for {nums}: {results}"

    def test_mathematical_properties(self):
        """Test mathematical properties of the solution"""
        # Test consistency property: same reachable patterns should have consistent behavior
        base_case = [2, 3, 1, 1, 4]
        similar_case = [2, 3, 2, 1, 4]  # Similar pattern
        
        base_result = self.solution.jump(base_case)
        similar_result = self.solution.jump(similar_case)
        
        # Both should be solvable with similar number of jumps
        assert base_result > 0 and similar_result > 0, "Both cases should be solvable"

    def test_optimization_validation(self):
        """Test that the solution is actually optimal"""
        # Create cases where suboptimal algorithms might fail
        test_cases = [
            # Array where greedy local choice leads to global optimum
            ([2, 3, 1, 1, 4], 2),
            # Array where we need to choose longer jump early
            ([1, 4, 1, 1, 1], 2),
            # Array with multiple reasonable paths
            ([3, 2, 2, 1, 4], 2),
        ]
        
        for nums, expected_min in test_cases:
            result = self.solution.jump(nums)
            assert result <= expected_min, f"Solution not optimal for {nums}: got {result}, expected ≤ {expected_min}"

    def test_real_world_scenarios(self):
        """Test with realistic real-world scenarios"""
        # Scenario 1: Gaming level progression (easy start, harder later)
        game_levels = [3, 3, 2, 2, 1, 1, 1, 1]
        result = self.solution.jump(game_levels)
        assert result > 0, "Should be able to complete game levels"
        
        # Scenario 2: Transportation network (some routes longer than others)
        transport_routes = [2, 1, 3, 1, 2, 1, 4]
        result = self.solution.jump(transport_routes)
        assert result > 0, "Should be able to navigate transport network"
        
        # Scenario 3: Resource collection (diminishing resources)
        resources = [5, 4, 3, 2, 1, 0]
        result = self.solution.jump(resources)
        assert result == 1, "Should optimally collect resources"  # First jump reaches end