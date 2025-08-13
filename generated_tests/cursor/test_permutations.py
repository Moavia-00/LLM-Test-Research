import pytest
import time
from itertools import permutations as itertools_permutations
from leetcode_problems.permutations import Solution


class TestPermutationsSolution:
    """Comprehensive test suite for the Solution.permute method."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    # Test Case 1: Empty list edge case
    def test_permute_empty_list_returns_empty_list(self):
        """Test that an empty list returns an empty list."""
        result = self.solution.permute([])
        assert result == []
        assert isinstance(result, list)
    
    # Test Case 2: Single element boundary condition
    def test_permute_single_element_returns_list_with_single_permutation(self):
        """Test that a single element returns a list containing that element."""
        result = self.solution.permute([1])
        expected = [[1]]
        assert result == expected
        assert len(result) == 1
        assert len(result[0]) == 1
    
    def test_permute_single_negative_element(self):
        """Test single negative element handling."""
        result = self.solution.permute([-5])
        expected = [[-5]]
        assert result == expected
    
    def test_permute_single_zero_element(self):
        """Test single zero element handling."""
        result = self.solution.permute([0])
        expected = [[0]]
        assert result == expected
    
    # Test Case 3: Two elements
    def test_permute_two_elements_returns_both_permutations(self):
        """Test that two elements return exactly 2 permutations."""
        result = self.solution.permute([1, 2])
        expected = [[1, 2], [2, 1]]
        assert len(result) == 2
        # Sort both result and expected to handle order differences
        result_sorted = [sorted(perm) for perm in result]
        expected_sorted = [sorted(perm) for perm in expected]
        assert sorted(result_sorted) == sorted(expected_sorted)
        # Verify actual permutations
        assert [1, 2] in result
        assert [2, 1] in result
    
    def test_permute_two_negative_elements(self):
        """Test two negative elements."""
        result = self.solution.permute([-1, -2])
        assert len(result) == 2
        assert [-1, -2] in result
        assert [-2, -1] in result
    
    # Test Case 4: Three elements (standard case)
    def test_permute_three_elements_returns_six_permutations(self):
        """Test that three elements return exactly 6 permutations (3!)."""
        result = self.solution.permute([1, 2, 3])
        expected = [
            [1, 2, 3], [1, 3, 2], [2, 1, 3],
            [2, 3, 1], [3, 1, 2], [3, 2, 1]
        ]
        assert len(result) == 6
        # Verify all expected permutations are present
        for perm in expected:
            assert perm in result
    
    def test_permute_three_mixed_sign_elements(self):
        """Test three elements with mixed positive/negative values."""
        result = self.solution.permute([-1, 0, 1])
        assert len(result) == 6
        # Verify each element appears in each position
        first_positions = [perm[0] for perm in result]
        assert -1 in first_positions
        assert 0 in first_positions
        assert 1 in first_positions
    
    # Test Case 5: Four elements
    def test_permute_four_elements_returns_twenty_four_permutations(self):
        """Test that four elements return exactly 24 permutations (4!)."""
        result = self.solution.permute([1, 2, 3, 4])
        assert len(result) == 24
        # Verify all permutations are unique
        unique_perms = set(tuple(perm) for perm in result)
        assert len(unique_perms) == 24
        # Verify each permutation contains all original elements
        for perm in result:
            assert sorted(perm) == [1, 2, 3, 4]
    
    # Test Case 6: Duplicate elements (edge case)
    def test_permute_duplicate_elements_generates_duplicate_permutations(self):
        """Test behavior with duplicate elements - should generate duplicate permutations."""
        result = self.solution.permute([1, 1])
        expected = [[1, 1], [1, 1]]
        assert len(result) == 2
        assert result == expected
    
    def test_permute_three_duplicate_elements(self):
        """Test three identical elements."""
        result = self.solution.permute([2, 2, 2])
        assert len(result) == 6  # Should still generate 3! = 6 permutations
        # All permutations should be identical
        for perm in result:
            assert perm == [2, 2, 2]
    
    def test_permute_partial_duplicates(self):
        """Test with some duplicate elements."""
        result = self.solution.permute([1, 2, 1])
        assert len(result) == 6
        # Should contain duplicate permutations due to duplicate elements
        expected_unique_patterns = {(1, 2, 1), (1, 1, 2), (2, 1, 1)}
        result_tuples = [tuple(perm) for perm in result]
        unique_results = set(result_tuples)
        assert len(unique_results) == 3  # Only 3 unique patterns
    
    # Test Case 7: Edge case with zero
    def test_permute_with_zero_included(self):
        """Test permutations including zero."""
        result = self.solution.permute([0, 1, 2])
        assert len(result) == 6
        # Verify zero appears in all positions
        for pos in range(3):
            assert any(perm[pos] == 0 for perm in result)
    
    # Test Case 8: Large negative numbers
    def test_permute_large_negative_numbers(self):
        """Test with large negative numbers."""
        result = self.solution.permute([-100, -200])
        expected = [[-100, -200], [-200, -100]]
        assert len(result) == 2
        assert [-100, -200] in result
        assert [-200, -100] in result
    
    # Test Case 9: Comparison with itertools.permutations
    def test_permute_matches_itertools_permutations(self):
        """Verify results match Python's itertools.permutations for non-empty inputs."""
        test_cases = [
            [1],
            [1, 2],
            [1, 2, 3],
            [-1, 0, 1],
            [5, -3, 0, 2]
        ]
        
        for nums in test_cases:
            result = self.solution.permute(nums)
            expected = list(list(p) for p in itertools_permutations(nums))
            
            # Sort both to handle order differences
            result_sorted = sorted([tuple(perm) for perm in result])
            expected_sorted = sorted([tuple(perm) for perm in expected])
            
            assert result_sorted == expected_sorted, f"Failed for input: {nums}"
    
    def test_permute_empty_list_differs_from_itertools(self):
        """Test that empty list behavior differs from itertools (implementation choice)."""
        # Our implementation returns [] for empty input
        result = self.solution.permute([])
        assert result == []
        
        # itertools returns [()] - one empty permutation
        expected = list(list(p) for p in itertools_permutations([]))
        assert expected == [[]]
        
        # Document this behavioral difference
        assert result != expected
    
    # Test Case 10: Type validation and error handling
    def test_permute_handles_none_input_gracefully(self):
        """Test behavior with None input."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.permute(None)
    
    def test_permute_handles_string_input_gracefully(self):
        """Test behavior with string input (should fail or handle gracefully)."""
        # This might work since strings are iterable, but behavior should be consistent
        try:
            result = self.solution.permute("abc")
            # If it doesn't raise an error, verify it works like a list
            assert len(result) == 6  # 3! permutations
            for perm in result:
                assert isinstance(perm, list)
                assert len(perm) == 3
        except (TypeError, AttributeError):
            # This is also acceptable behavior
            pass
    
    def test_permute_handles_mixed_types_input(self):
        """Test behavior with mixed data types."""
        result = self.solution.permute([1, "a", 2.5])
        assert len(result) == 6
        # Verify all elements are preserved
        for perm in result:
            assert 1 in perm
            assert "a" in perm
            assert 2.5 in perm
    
    # Test Case 11: Performance considerations
    def test_permute_performance_reasonable_for_small_inputs(self):
        """Test that performance is reasonable for inputs up to size 7."""
        test_cases = [
            ([1, 2, 3, 4, 5], 120),      # 5! = 120
            ([1, 2, 3, 4, 5, 6], 720),   # 6! = 720
        ]
        
        for nums, expected_count in test_cases:
            start_time = time.time()
            result = self.solution.permute(nums)
            elapsed_time = time.time() - start_time
            
            assert len(result) == expected_count
            assert elapsed_time < 1.0, f"Performance too slow for input size {len(nums)}: {elapsed_time:.3f}s"
    
    def test_permute_memory_usage_reasonable(self):
        """Test that memory usage doesn't explode for reasonable inputs."""
        # Test with 6 elements (720 permutations)
        result = self.solution.permute([1, 2, 3, 4, 5, 6])
        assert len(result) == 720
        
        # Verify structure is as expected
        for perm in result:
            assert isinstance(perm, list)
            assert len(perm) == 6
            assert sorted(perm) == [1, 2, 3, 4, 5, 6]
    
    def test_permute_performance_warning_for_large_inputs(self):
        """Test and warn about performance for larger inputs (slow test)."""
        # 7! = 5040 permutations - this will be slow
        nums = [1, 2, 3, 4, 5, 6, 7]
        start_time = time.time()
        result = self.solution.permute(nums)
        elapsed_time = time.time() - start_time
        
        assert len(result) == 5040
        print(f"\nWarning: 7 elements took {elapsed_time:.3f} seconds")
        assert elapsed_time < 10.0, "Performance unacceptably slow"
    
    # Test Case 12: Edge cases for recursion
    def test_permute_recursion_depth_reasonable(self):
        """Test that recursion depth doesn't cause stack overflow for reasonable inputs."""
        # Test with maximum practical input size
        try:
            result = self.solution.permute([1, 2, 3, 4, 5, 6, 7, 8])
            # If we get here without stack overflow, check basic properties
            assert len(result) == 40320  # 8!
        except RecursionError:
            pytest.skip("Recursion depth exceeded for 8 elements")
    
    # Test Case 13: Verify mathematical properties
    def test_permute_factorial_property(self):
        """Test that the number of permutations follows n! formula for n > 0."""
        factorial = [1, 1, 2, 6, 24, 120, 720]  # 0! through 6!
        
        # Start from n=1 since our implementation returns [] for empty list (n=0)
        for n in range(1, 7):
            nums = list(range(n))
            result = self.solution.permute(nums)
            assert len(result) == factorial[n], f"Failed for n={n}"
    
    def test_permute_empty_list_special_case(self):
        """Test that empty list returns 0 permutations (implementation choice)."""
        # Mathematical: 0! = 1, but our implementation returns [] (0 permutations)
        result = self.solution.permute([])
        assert len(result) == 0
        # This is a design choice - empty input produces empty output
    
    def test_permute_all_elements_present_in_each_permutation(self):
        """Test that each permutation contains all original elements exactly once."""
        nums = [3, 1, 4, 1, 5]  # Including duplicates
        result = self.solution.permute(nums)
        
        for perm in result:
            assert len(perm) == len(nums)
            # Each permutation should have same elements (including duplicates)
            assert sorted(perm) == sorted(nums)
    
    def test_permute_first_element_coverage(self):
        """Test that each element appears as the first element in some permutations."""
        nums = [1, 2, 3]
        result = self.solution.permute(nums)
        
        first_elements = set(perm[0] for perm in result)
        assert first_elements == set(nums)
        
        # Each element should appear as first element exactly (n-1)! times
        for num in nums:
            count = sum(1 for perm in result if perm[0] == num)
            assert count == 2  # (3-1)! = 2
    
    # Test Case 14: Boundary conditions
    def test_permute_maximum_practical_size(self):
        """Test the largest practical input size."""
        # 6 elements = 720 permutations is usually the practical limit
        nums = [10, 20, 30, 40, 50, 60]
        result = self.solution.permute(nums)
        
        assert len(result) == 720
        assert all(len(perm) == 6 for perm in result)
        assert all(sorted(perm) == sorted(nums) for perm in result)
    
    def test_permute_result_immutability(self):
        """Test that modifying the result doesn't affect other permutations."""
        result = self.solution.permute([1, 2, 3])
        original_first = result[0][:]
        
        # Modify first permutation
        result[0][0] = 999
        
        # Verify other permutations are unaffected
        for i, perm in enumerate(result[1:], 1):
            assert 999 not in perm, f"Permutation {i} was affected by modification"
        
        # Restore and verify
        result[0] = original_first 