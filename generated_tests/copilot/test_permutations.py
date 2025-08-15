"""
Comprehensive pytest unit tests for permutations.py

This test suite provides complete coverage of the permutations algorithm
including edge cases, boundary conditions, performance considerations, and
error handling validation.

The algorithm generates all possible permutations of a list of distinct integers
using a recursive approach that systematically explores all arrangements.
"""

import pytest
import time
from leetcode_problems.permutations import Solution


class TestPermutationsCore:
    """Test cases for the core permute functionality."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_empty_list(self):
        """Test permutation of empty list."""
        result = self.solution.permute([])
        expected = []
        assert result == expected, f"permute([]) should return {expected}, got {result}"
    
    def test_single_element(self):
        """Test permutation of single element list."""
        result = self.solution.permute([1])
        expected = [[1]]
        assert result == expected, f"permute([1]) should return {expected}, got {result}"
    
    def test_two_elements(self):
        """Test permutation of two elements."""
        result = self.solution.permute([1, 2])
        expected = [[1, 2], [2, 1]]
        
        # Sort both lists of lists for comparison since order may vary
        result_sorted = sorted(result)
        expected_sorted = sorted(expected)
        assert result_sorted == expected_sorted, f"permute([1, 2]) should return {expected_sorted}, got {result_sorted}"
        assert len(result) == 2, f"Should return 2 permutations, got {len(result)}"
    
    def test_three_elements(self):
        """Test permutation of three elements - classic case."""
        result = self.solution.permute([1, 2, 3])
        expected = [
            [1, 2, 3], [1, 3, 2], [2, 1, 3], 
            [2, 3, 1], [3, 1, 2], [3, 2, 1]
        ]
        
        # Check we have correct number of permutations (3! = 6)
        assert len(result) == 6, f"Should return 6 permutations for 3 elements, got {len(result)}"
        
        # Sort for comparison
        result_sorted = sorted([sorted(perm) for perm in result])
        expected_sorted = sorted([sorted(perm) for perm in expected])
        
        # Check all expected permutations are present
        for perm in expected:
            assert perm in result, f"Missing permutation {perm} in result {result}"
    
    def test_four_elements(self):
        """Test permutation of four elements."""
        result = self.solution.permute([1, 2, 3, 4])
        
        # Check factorial property: 4! = 24 permutations
        assert len(result) == 24, f"Should return 24 permutations for 4 elements, got {len(result)}"
        
        # Check all permutations are unique
        unique_perms = [tuple(perm) for perm in result]
        assert len(set(unique_perms)) == 24, f"All 24 permutations should be unique"
        
        # Verify each permutation contains all original elements
        original_set = set([1, 2, 3, 4])
        for perm in result:
            assert set(perm) == original_set, f"Permutation {perm} should contain all original elements"
    
    def test_negative_numbers(self):
        """Test permutation with negative numbers."""
        result = self.solution.permute([-1, 0, 1])
        
        assert len(result) == 6, f"Should return 6 permutations, got {len(result)}"
        
        # Check that all permutations contain the same elements
        original_set = set([-1, 0, 1])
        for perm in result:
            assert set(perm) == original_set, f"Permutation {perm} should contain {original_set}"
    
    def test_duplicate_handling(self):
        """Test behavior with duplicate elements (though problem assumes distinct)."""
        # The algorithm treats duplicates as distinct elements
        result = self.solution.permute([1, 1])
        
        # Should still generate 2! = 2 permutations treating duplicates as distinct
        assert len(result) == 2, f"Should return 2 permutations even with duplicates, got {len(result)}"
        
        expected_perms = [[1, 1], [1, 1]]  # Both are identical but algorithm generates 2
        # Check that we get valid permutations structure
        for perm in result:
            assert len(perm) == 2, f"Each permutation should have length 2"
            assert all(x == 1 for x in perm), f"All elements should be 1 in {perm}"


class TestPermutationsProperties:
    """Test mathematical properties and invariants of permutations."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_factorial_count_property(self):
        """Test that number of permutations equals n! for n distinct elements."""
        # Note: The algorithm returns [] for empty input, so we handle n=0 as special case
        factorial_values = [0, 1, 2, 6, 24, 120]  # Algorithm behavior: 0 for n=0, then n! for n>0
        
        for n in range(6):
            test_list = list(range(n))  # [], [0], [0,1], [0,1,2], etc.
            result = self.solution.permute(test_list)
            
            expected_count = factorial_values[n]
            assert len(result) == expected_count, \
                f"permute({test_list}) should return {expected_count} permutations, got {len(result)}"
    
    def test_permutation_length_invariant(self):
        """Test that all permutations have the same length as input."""
        test_cases = [[], [1], [1, 2], [1, 2, 3], [1, 2, 3, 4]]
        
        for test_list in test_cases:
            result = self.solution.permute(test_list)
            input_length = len(test_list)
            
            for perm in result:
                assert len(perm) == input_length, \
                    f"Permutation {perm} should have length {input_length}"
    
    def test_element_preservation(self):
        """Test that all permutations contain exactly the same elements."""
        test_cases = [
            [1, 2, 3],
            [-1, 0, 1],
            [5, 10, 15, 20],
            [100]
        ]
        
        for test_list in test_cases:
            result = self.solution.permute(test_list)
            original_set = set(test_list)
            
            for perm in result:
                perm_set = set(perm)
                assert perm_set == original_set, \
                    f"Permutation {perm} should contain same elements as {test_list}"
    
    def test_uniqueness_property(self):
        """Test that all generated permutations are unique."""
        test_cases = [
            [1, 2, 3],
            [1, 2, 3, 4],
            [-1, 0, 1, 2]
        ]
        
        for test_list in test_cases:
            result = self.solution.permute(test_list)
            
            # Convert to tuples for hashability
            result_tuples = [tuple(perm) for perm in result]
            unique_tuples = set(result_tuples)
            
            assert len(result_tuples) == len(unique_tuples), \
                f"All permutations should be unique for {test_list}"
    
    def test_completeness_property(self):
        """Test that all possible permutations are generated."""
        # For small inputs, verify we get all expected permutations
        
        # Test case: [1, 2]
        result = self.solution.permute([1, 2])
        expected_set = {(1, 2), (2, 1)}
        result_set = {tuple(perm) for perm in result}
        assert result_set == expected_set, f"Should generate all permutations of [1, 2]"
        
        # Test case: [1, 2, 3]  
        result = self.solution.permute([1, 2, 3])
        expected_set = {
            (1, 2, 3), (1, 3, 2), (2, 1, 3), 
            (2, 3, 1), (3, 1, 2), (3, 2, 1)
        }
        result_set = {tuple(perm) for perm in result}
        assert result_set == expected_set, f"Should generate all permutations of [1, 2, 3]"


class TestPermutationsEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_large_numbers(self):
        """Test permutation with large integer values."""
        large_nums = [1000000, 2000000, 3000000]
        result = self.solution.permute(large_nums)
        
        assert len(result) == 6, f"Should handle large numbers correctly"
        
        # Verify all permutations contain the large numbers
        original_set = set(large_nums)
        for perm in result:
            assert set(perm) == original_set, f"Should preserve large numbers in {perm}"
    
    def test_zero_handling(self):
        """Test permutation including zero."""
        result = self.solution.permute([0, 1, 2])
        
        assert len(result) == 6, f"Should handle zero correctly"
        
        # Check that zero appears in correct positions
        zero_positions = []
        for perm in result:
            if 0 in perm:
                zero_positions.append(perm.index(0))
        
        # Zero should appear in all possible positions (0, 1, 2)
        assert set(zero_positions) == {0, 1, 2}, f"Zero should appear in all positions"
    
    def test_single_negative(self):
        """Test single negative number."""
        result = self.solution.permute([-5])
        expected = [[-5]]
        assert result == expected, f"Should handle single negative correctly"
    
    def test_mixed_positive_negative(self):
        """Test mix of positive and negative numbers."""
        result = self.solution.permute([-1, 2])
        
        assert len(result) == 2, f"Should generate 2 permutations"
        
        # Check both permutations are present
        result_set = {tuple(perm) for perm in result}
        expected_set = {(-1, 2), (2, -1)}
        assert result_set == expected_set, f"Should generate correct mixed permutations"
    
    def test_consecutive_integers(self):
        """Test consecutive integer sequences."""
        test_cases = [
            [1, 2, 3, 4, 5],
            [0, 1, 2, 3],
            [-2, -1, 0, 1]
        ]
        
        for test_list in test_cases:
            result = self.solution.permute(test_list)
            n = len(test_list)
            factorial_n = 1
            for i in range(1, n + 1):
                factorial_n *= i
            
            assert len(result) == factorial_n, \
                f"Should generate {factorial_n} permutations for {test_list}"


class TestPermutationsRecursiveStructure:
    """Test the recursive structure and internal logic of the algorithm."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_base_case_empty(self):
        """Test base case handling for empty list."""
        result = self.solution.permute([])
        assert result == [], f"Base case: empty list should return empty list"
    
    def test_base_case_single(self):
        """Test base case handling for single element."""
        result = self.solution.permute([42])
        assert result == [[42]], f"Base case: single element should return list containing that element"
    
    def test_recursive_reduction(self):
        """Test that recursive calls properly reduce problem size."""
        # This indirectly tests the recursive structure by checking results
        test_list = [1, 2, 3]
        result = self.solution.permute(test_list)
        
        # Each element should appear as first element in factorial(n-1) permutations
        first_elements = [perm[0] for perm in result]
        
        # Count occurrences of each element as first element
        for element in test_list:
            count = first_elements.count(element)
            assert count == 2, f"Element {element} should appear as first element 2 times, got {count}"
    
    def test_slicing_correctness(self):
        """Test that list slicing in recursive calls works correctly."""
        # The algorithm uses nums[0:index] + nums[index+1:] for slicing
        # This test verifies this works by checking smaller cases
        
        result = self.solution.permute([1, 2, 3])
        
        # Verify that when we pick first element (1), remaining permutations
        # are permutations of [2, 3]
        perms_starting_with_1 = [perm[1:] for perm in result if perm[0] == 1]
        expected_sub_perms = [[2, 3], [3, 2]]
        
        assert sorted(perms_starting_with_1) == sorted(expected_sub_perms), \
            f"Sub-permutations should be correct"
    
    def test_element_positioning(self):
        """Test that each element appears in every possible position."""
        test_list = [1, 2, 3]
        result = self.solution.permute(test_list)
        
        # Check each position
        for pos in range(len(test_list)):
            elements_at_pos = [perm[pos] for perm in result]
            
            # Each original element should appear at this position
            for element in test_list:
                count = elements_at_pos.count(element)
                expected_count = len(result) // len(test_list)  # Should be factorial(n-1)
                assert count == expected_count, \
                    f"Element {element} should appear {expected_count} times at position {pos}, got {count}"


class TestPermutationsErrorHandling:
    """Test error handling and input validation."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_return_type_validation(self):
        """Test that function returns correct types."""
        test_cases = [[], [1], [1, 2, 3]]
        
        for test_list in test_cases:
            result = self.solution.permute(test_list)
            
            # Result should be a list
            assert isinstance(result, list), f"Result should be list, got {type(result)}"
            
            # Each permutation should be a list
            for perm in result:
                assert isinstance(perm, list), f"Each permutation should be list, got {type(perm)}"
                
                # Each element should maintain original type
                for element in perm:
                    assert element in test_list, f"Element {element} should be from original list"
    
    def test_input_preservation(self):
        """Test that original input list is not modified."""
        original = [1, 2, 3]
        original_copy = original.copy()
        
        result = self.solution.permute(original)
        
        # Original list should be unchanged
        assert original == original_copy, f"Original list should not be modified"
        
        # Result should not share references with original
        for perm in result:
            assert perm is not original, f"Permutations should not share reference with original"
    
    def test_empty_result_structure(self):
        """Test structure of result when input is empty."""
        result = self.solution.permute([])
        
        assert isinstance(result, list), f"Should return list even for empty input"
        assert len(result) == 0, f"Should return empty list for empty input"
    
    def test_memory_safety(self):
        """Test that permutations are independent objects."""
        result = self.solution.permute([1, 2])
        
        if len(result) >= 2:
            # Modify one permutation
            result[0][0] = 999
            
            # Other permutations should be unaffected
            for i in range(1, len(result)):
                assert 999 not in result[i], f"Modifying one permutation should not affect others"


class TestPermutationsPerformance:
    """Test performance characteristics and limitations."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_performance_small_inputs(self):
        """Test performance on small inputs."""
        small_cases = [
            [],
            [1],
            [1, 2],
            [1, 2, 3]
        ]
        
        for test_list in small_cases:
            start_time = time.time()
            result = self.solution.permute(test_list)
            execution_time = time.time() - start_time
            
            assert execution_time < 0.1, f"Small case {test_list} took too long: {execution_time}s"
            assert isinstance(result, list), f"Should return valid result"
    
    def test_performance_medium_inputs(self):
        """Test performance on medium-sized inputs."""
        medium_cases = [
            [1, 2, 3, 4],
            [1, 2, 3, 4, 5]
        ]
        
        for test_list in medium_cases:
            start_time = time.time()
            result = self.solution.permute(test_list)
            execution_time = time.time() - start_time
            
            # Allow reasonable time for medium cases
            assert execution_time < 1.0, f"Medium case {test_list} took too long: {execution_time}s"
            
            # Verify correctness
            n = len(test_list)
            factorial_n = 1
            for i in range(1, n + 1):
                factorial_n *= i
            assert len(result) == factorial_n, f"Should return correct number of permutations"
    
    def test_exponential_growth_awareness(self):
        """Test awareness of exponential complexity growth."""
        # Test n=6, which has 720 permutations - still manageable
        test_list = [1, 2, 3, 4, 5, 6]
        start_time = time.time()
        result = self.solution.permute(test_list)
        execution_time = time.time() - start_time
        
        # Should complete but may take longer
        assert len(result) == 720, f"Should generate 720 permutations for 6 elements"
        
        # Document performance characteristics
        print(f"Performance note: permute({test_list}) took {execution_time:.3f}s for 720 permutations")
        
        # Should still be reasonable for n=6
        assert execution_time < 5.0, f"n=6 case should complete within reasonable time"
    
    @pytest.mark.skip(reason="Too slow for regular testing - factorial growth")
    def test_large_input_limitation(self):
        """Test that documents exponential complexity limitation."""
        # n=8 would have 40,320 permutations - too slow for regular testing
        large_list = list(range(8))
        result = self.solution.permute(large_list)
        assert len(result) == 40320, f"Would generate 40,320 permutations (if not skipped)"
    
    def test_space_complexity_awareness(self):
        """Test space usage grows with factorial complexity."""
        for n in range(1, 6):
            test_list = list(range(n))
            result = self.solution.permute(test_list)
            
            factorial_n = 1
            for i in range(1, n + 1):
                factorial_n *= i
            
            # Space usage should grow as O(n! * n)
            expected_elements = factorial_n * n
            actual_elements = sum(len(perm) for perm in result)
            
            assert actual_elements == expected_elements, \
                f"Space usage should match factorial growth pattern"


class TestPermutationsAlgorithmCorrectness:
    """Test algorithmic correctness and completeness."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_lexicographic_coverage(self):
        """Test that all lexicographic permutations are covered."""
        # Generate all permutations manually for small case and compare
        import itertools
        
        test_list = [1, 2, 3]
        algorithm_result = self.solution.permute(test_list)
        library_result = list(itertools.permutations(test_list))
        
        # Convert to sets of tuples for comparison
        algorithm_set = {tuple(perm) for perm in algorithm_result}
        library_set = set(library_result)
        
        assert algorithm_set == library_set, \
            f"Algorithm should generate same permutations as itertools.permutations"
    
    def test_mathematical_correctness(self):
        """Test mathematical properties of permutation generation."""
        for n in range(1, 6):
            test_list = list(range(1, n + 1))
            result = self.solution.permute(test_list)
            
            # Property 1: Count should be n!
            factorial_n = 1
            for i in range(1, n + 1):
                factorial_n *= i
            assert len(result) == factorial_n, f"Should generate n! permutations"
            
            # Property 2: Each element should appear in each position exactly (n-1)! times
            if n > 1:
                factorial_n_minus_1 = factorial_n // n
                for pos in range(n):
                    for element in test_list:
                        count = sum(1 for perm in result if perm[pos] == element)
                        assert count == factorial_n_minus_1, \
                            f"Element {element} should appear {factorial_n_minus_1} times at position {pos}"
    
    def test_recursive_consistency(self):
        """Test that recursive structure produces consistent results."""
        # The algorithm should produce same results regardless of input order
        # (though this specific implementation may vary due to element selection order)
        
        # Test that swapping input elements produces permutations of swapped elements
        result1 = self.solution.permute([1, 2, 3])
        result2 = self.solution.permute([3, 2, 1])
        
        # Both should have same length
        assert len(result1) == len(result2), f"Should generate same number of permutations"
        
        # Both should cover same set of elements
        set1 = {tuple(sorted(perm)) for perm in result1}
        set2 = {tuple(sorted(perm)) for perm in result2}
        assert set1 == set2, f"Should generate permutations of same element set"
    
    def test_algorithm_termination(self):
        """Test that algorithm terminates for all valid inputs."""
        # Test various inputs to ensure no infinite recursion
        test_cases = [
            [],
            [1],
            [1, 2],
            [1, 2, 3],
            [-1, 0, 1],
            [100, 200, 300, 400]
        ]
        
        for test_list in test_cases:
            # Should complete without hanging
            result = self.solution.permute(test_list)
            assert isinstance(result, list), f"Should terminate and return list for {test_list}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
