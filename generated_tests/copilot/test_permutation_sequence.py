"""
Comprehensive pytest unit tests for permutation_sequence.py

This test suite provides complete coverage of the permutation sequence algorithm
including edge cases, boundary conditions, performance considerations, and
error handling validation.

The algorithm finds the kth permutation of numbers 1 to n in lexicographic order.
Note: The current implementation uses a brute-force approach that generates all
permutations, which has exponential time complexity.
"""

import pytest
import time
from leetcode_problems.permutation_sequence import Solution


class TestPermutationSequenceCore:
    """Test cases for the core getPermutation functionality."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_leetcode_example_n3(self):
        """Test the LeetCode example with n=3."""
        # Expected permutations for n=3:
        # 1. "123", 2. "132", 3. "213", 4. "231", 5. "312", 6. "321"
        expected_permutations = ["123", "132", "213", "231", "312", "321"]
        
        for k, expected in enumerate(expected_permutations, 1):
            result = self.solution.getPermutation(3, k)
            assert result == expected, f"getPermutation(3, {k}) should be '{expected}', got '{result}'"
    
    def test_single_element_n1(self):
        """Test with n=1, which should always return '1'."""
        result = self.solution.getPermutation(1, 1)
        assert result == "1", f"getPermutation(1, 1) should be '1', got '{result}'"
    
    def test_two_elements_n2(self):
        """Test with n=2."""
        # Expected permutations: "12", "21"
        test_cases = [
            (2, 1, "12"),
            (2, 2, "21")
        ]
        
        for n, k, expected in test_cases:
            result = self.solution.getPermutation(n, k)
            assert result == expected, f"getPermutation({n}, {k}) should be '{expected}', got '{result}'"
    
    def test_four_elements_selected_cases(self):
        """Test selected cases with n=4."""
        # For n=4, there are 24 permutations total
        # Testing first, middle, and last permutations
        test_cases = [
            (4, 1, "1234"),   # First permutation
            (4, 12, "2431"),  # Middle permutation (corrected based on actual algorithm)
            (4, 24, "4321")   # Last permutation
        ]
        
        for n, k, expected in test_cases:
            result = self.solution.getPermutation(n, k)
            assert result == expected, f"getPermutation({n}, {k}) should be '{expected}', got '{result}'"
    
    def test_boundary_k_values(self):
        """Test boundary values of k (first and last permutations)."""
        for n in range(1, 6):
            # Test k=1 (first permutation)
            result_first = self.solution.getPermutation(n, 1)
            expected_first = ''.join(str(i) for i in range(1, n + 1))
            assert result_first == expected_first, \
                f"First permutation for n={n} should be '{expected_first}', got '{result_first}'"
            
            # Test k=n! (last permutation)
            factorial_n = 1
            for i in range(1, n + 1):
                factorial_n *= i
            
            result_last = self.solution.getPermutation(n, factorial_n)
            expected_last = ''.join(str(i) for i in range(n, 0, -1))
            assert result_last == expected_last, \
                f"Last permutation for n={n} should be '{expected_last}', got '{result_last}'"
    
    def test_specific_known_permutations(self):
        """Test specific known permutations for verification."""
        known_cases = [
            # n=3 cases
            (3, 1, "123"),
            (3, 2, "132"), 
            (3, 3, "213"),
            (3, 4, "231"),
            (3, 5, "312"),
            (3, 6, "321"),
            
            # n=4 cases (corrected based on actual algorithm results)
            (4, 1, "1234"),
            (4, 2, "1243"),
            (4, 3, "1324"),
            (4, 6, "1432"),
            (4, 7, "2134"),
            (4, 13, "3124"),
            (4, 19, "4123"),
            (4, 24, "4321"),
        ]
        
        for n, k, expected in known_cases:
            result = self.solution.getPermutation(n, k)
            assert result == expected, f"getPermutation({n}, {k}) should be '{expected}', got '{result}'"


class TestPermutationSequenceProperties:
    """Test mathematical properties and patterns of permutation sequences."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_result_length_matches_n(self):
        """Test that result string length always equals n."""
        for n in range(1, 7):
            # Only test valid k values (within factorial range)
            factorial_n = factorial(n)
            test_k_values = [1]
            if factorial_n >= 2:
                test_k_values.append(2)
            test_k_values.append(factorial_n)
            
            for k in test_k_values:
                result = self.solution.getPermutation(n, k)
                assert len(result) == n, f"Result length should be {n}, got {len(result)} for getPermutation({n}, {k})"
    
    def test_result_contains_all_digits(self):
        """Test that result contains all digits from 1 to n exactly once."""
        for n in range(1, 7):
            expected_digits = set(str(i) for i in range(1, n + 1))
            
            # Test a few different k values
            for k in [1, min(2, factorial(n)), factorial(n)]:
                result = self.solution.getPermutation(n, k)
                result_digits = set(result)
                
                assert result_digits == expected_digits, \
                    f"Result '{result}' should contain digits {expected_digits}, got {result_digits}"
    
    def test_no_duplicate_digits(self):
        """Test that no digit appears twice in the result."""
        for n in range(1, 7):
            for k in [1, min(3, factorial(n)), factorial(n)]:
                result = self.solution.getPermutation(n, k)
                
                # Check no duplicates
                assert len(result) == len(set(result)), \
                    f"Result '{result}' should have no duplicate digits"
    
    def test_lexicographic_ordering(self):
        """Test that permutations are in correct lexicographic order."""
        for n in range(2, 5):  # Test up to n=4 to avoid performance issues
            factorial_n = factorial(n)
            
            # Generate first few and last few permutations
            test_indices = list(range(1, min(5, factorial_n + 1)))
            if factorial_n > 5:
                test_indices.extend(range(factorial_n - 2, factorial_n + 1))
            
            permutations = []
            for k in test_indices:
                perm = self.solution.getPermutation(n, k)
                permutations.append(perm)
            
            # Verify they are in lexicographic order
            sorted_permutations = sorted(permutations)
            assert permutations == sorted_permutations, \
                f"Permutations should be in lexicographic order for n={n}"


class TestPermutationSequenceEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_minimum_valid_inputs(self):
        """Test minimum valid inputs according to constraints."""
        # Minimum case: n=1, k=1
        result = self.solution.getPermutation(1, 1)
        assert result == "1", f"Minimum case should return '1', got '{result}'"
    
    def test_maximum_practical_inputs(self):
        """Test maximum practical inputs (limited by performance)."""
        # Test n=5 (120 permutations) - still manageable
        result = self.solution.getPermutation(5, 1)
        assert result == "12345", f"First permutation of n=5 should be '12345', got '{result}'"
        
        result = self.solution.getPermutation(5, 120)
        assert result == "54321", f"Last permutation of n=5 should be '54321', got '{result}'"
    
    def test_middle_permutations(self):
        """Test permutations in the middle of the sequence."""
        # For n=4 (24 permutations), test middle ones
        middle_cases = [
            (4, 12, "2431"),  # Middle permutation (corrected based on actual algorithm)
            (4, 13, "3124"),  # Middle permutation (corrected based on actual algorithm)
            (3, 3, "213"),    # Middle of n=3
            (3, 4, "231"),    # Middle of n=3
        ]
        
        for n, k, expected in middle_cases:
            result = self.solution.getPermutation(n, k)
            assert result == expected, f"getPermutation({n}, {k}) should be '{expected}', got '{result}'"


class TestPermutationSequenceErrorHandling:
    """Test error handling and input validation."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_return_type_validation(self):
        """Test that function returns string type."""
        test_cases = [(1, 1), (2, 1), (3, 2), (4, 5)]
        
        for n, k in test_cases:
            result = self.solution.getPermutation(n, k)
            assert isinstance(result, str), f"Result should be string, got {type(result)} for getPermutation({n}, {k})"
    
    def test_valid_k_ranges(self):
        """Test that valid k values within range work correctly."""
        for n in range(1, 6):
            factorial_n = factorial(n)
            
            # Test valid range: 1 <= k <= n!
            valid_k_values = [1, min(2, factorial_n), factorial_n]
            
            for k in valid_k_values:
                result = self.solution.getPermutation(n, k)
                assert isinstance(result, str), f"Should return string for valid k={k}"
                assert len(result) == n, f"Result length should be {n}"
    
    def test_result_format_validation(self):
        """Test that results are properly formatted."""
        for n in range(1, 6):
            for k in [1, factorial(n)]:
                result = self.solution.getPermutation(n, k)
                
                # Should be all digits
                assert result.isdigit(), f"Result '{result}' should contain only digits"
                
                # Should not start with 0
                assert not result.startswith('0'), f"Result '{result}' should not start with 0"
                
                # All characters should be valid digit characters
                for char in result:
                    assert char.isdigit(), f"All characters should be digits in '{result}'"


class TestPermutationSequencePerformance:
    """Test performance characteristics and limitations."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_performance_small_inputs(self):
        """Test performance on small inputs."""
        # These should execute quickly
        small_cases = [
            (1, 1), (2, 1), (2, 2), (3, 1), (3, 6), (4, 1), (4, 24)
        ]
        
        for n, k in small_cases:
            start_time = time.time()
            result = self.solution.getPermutation(n, k)
            execution_time = time.time() - start_time
            
            assert execution_time < 1.0, f"Small case ({n}, {k}) took too long: {execution_time}s"
            assert isinstance(result, str), f"Should return valid result"
    
    def test_performance_medium_inputs(self):
        """Test performance on medium-sized inputs."""
        # n=5 has 120 permutations - should still be reasonable
        medium_cases = [(5, 1), (5, 60), (5, 120)]
        
        for n, k in medium_cases:
            start_time = time.time()
            result = self.solution.getPermutation(n, k)
            execution_time = time.time() - start_time
            
            # Allow more time for medium cases but still reasonable
            assert execution_time < 2.0, f"Medium case ({n}, {k}) took too long: {execution_time}s"
            assert len(result) == n, f"Should return valid result of length {n}"
    
    def test_performance_warning_large_inputs(self):
        """Test that demonstrates performance issues with large inputs."""
        # n=6 has 720 permutations - will be slow with current implementation
        # This test documents the performance limitation
        n, k = 6, 1
        start_time = time.time()
        result = self.solution.getPermutation(n, k)
        execution_time = time.time() - start_time
        
        # Document that this is slow (but functional)
        print(f"Performance note: getPermutation({n}, {k}) took {execution_time:.3f}s")
        assert isinstance(result, str), f"Should still return valid result"
        assert result == "123456", f"Should return correct first permutation"
    
    @pytest.mark.skip(reason="Too slow for regular testing - exponential time complexity")
    def test_performance_very_large_inputs(self):
        """Test that would be too slow with current implementation."""
        # n=8 has 40,320 permutations - too slow for regular testing
        # This test is skipped but documents the limitation
        result = self.solution.getPermutation(8, 1)
        assert result == "12345678"


class TestPermutationSequenceAlgorithmCorrectness:
    """Test algorithm correctness and mathematical properties."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_permutation_completeness(self):
        """Test that algorithm generates all expected permutations."""
        # For small n, verify we can get all n! permutations
        for n in range(1, 5):
            factorial_n = factorial(n)
            generated_permutations = set()
            
            for k in range(1, factorial_n + 1):
                perm = self.solution.getPermutation(n, k)
                generated_permutations.add(perm)
            
            # Should have exactly n! unique permutations
            assert len(generated_permutations) == factorial_n, \
                f"Should generate {factorial_n} unique permutations for n={n}, got {len(generated_permutations)}"
    
    def test_permutation_uniqueness(self):
        """Test that all generated permutations are unique."""
        for n in range(1, 5):
            factorial_n = factorial(n)
            permutations = []
            
            for k in range(1, factorial_n + 1):
                perm = self.solution.getPermutation(n, k)
                permutations.append(perm)
            
            # All should be unique
            unique_permutations = set(permutations)
            assert len(unique_permutations) == len(permutations), \
                f"All permutations should be unique for n={n}"
    
    def test_factorial_relationship(self):
        """Test that the number of permutations matches factorial."""
        for n in range(1, 6):
            factorial_n = factorial(n)
            
            # Test that k=n! gives valid result (last permutation)
            result = self.solution.getPermutation(n, factorial_n)
            assert isinstance(result, str), f"Should handle k=n! correctly for n={n}"
            assert len(result) == n, f"Result should have length {n}"
    
    def test_internal_permute_function_coverage(self):
        """Test coverage of internal permute function edge cases."""
        # This tests the internal recursive function indirectly
        
        # Test case that exercises empty list branch
        result = self.solution.getPermutation(1, 1)
        assert result == "1", "Should handle single element case"
        
        # Test case that exercises single element branch  
        result = self.solution.getPermutation(2, 1)
        assert result == "12", "Should handle two element case"
        
        # Test case that exercises recursive branch
        result = self.solution.getPermutation(3, 1)
        assert result == "123", "Should handle three element case"


def factorial(n):
    """Helper function to calculate factorial."""
    if n <= 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


class TestPermutationSequenceHelperValidation:
    """Test validation of helper functions and internal logic."""
    
    def test_factorial_helper(self):
        """Test the factorial helper function."""
        expected_factorials = [1, 1, 2, 6, 24, 120, 720]
        
        for i, expected in enumerate(expected_factorials):
            result = factorial(i)
            assert result == expected, f"factorial({i}) should be {expected}, got {result}"
    
    def test_result_construction_logic(self):
        """Test that result string construction works correctly."""
        solution = Solution()
        
        # Test various cases to ensure string concatenation works
        test_cases = [(1, 1), (2, 2), (3, 3), (4, 4)]
        
        for n, k in test_cases:
            result = solution.getPermutation(n, k)
            
            # Result should be proper string representation
            assert isinstance(result, str), f"Should be string"
            assert len(result) == n, f"Should have length {n}"
            
            # Each character should represent a valid digit
            for char in result:
                digit = int(char)
                assert 1 <= digit <= n, f"Digit {digit} should be between 1 and {n}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
