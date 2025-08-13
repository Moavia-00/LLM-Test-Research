"""
Comprehensive pytest unit tests for permutation_sequence.py

Tests cover:
- All code paths and edge cases
- Boundary conditions
- Performance considerations
- Error handling validation
- Algorithm correctness validation
"""

import pytest
import time
from leetcode_problems.permutation_sequence import Solution


class TestPermutationSequence:
    """Test suite for permutation sequence algorithm."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_basic_examples(self):
        """Test basic examples from problem description."""
        # Example from problem: n=3, k=3 should return "213"
        assert self.solution.getPermutation(3, 3) == "213"
        
        # Test all permutations for n=3
        expected_n3 = ["123", "132", "213", "231", "312", "321"]
        for k in range(1, 7):
            result = self.solution.getPermutation(3, k)
            assert result == expected_n3[k-1], f"For n=3, k={k}, expected {expected_n3[k-1]}, got {result}"
    
    def test_edge_case_n_equals_1(self):
        """Test edge case: n=1."""
        assert self.solution.getPermutation(1, 1) == "1"
    
    def test_edge_case_n_equals_2(self):
        """Test edge case: n=2."""
        assert self.solution.getPermutation(2, 1) == "12"
        assert self.solution.getPermutation(2, 2) == "21"
    
    def test_first_permutation(self):
        """Test first permutation (k=1) for various n."""
        assert self.solution.getPermutation(1, 1) == "1"
        assert self.solution.getPermutation(2, 1) == "12"
        assert self.solution.getPermutation(3, 1) == "123"
        assert self.solution.getPermutation(4, 1) == "1234"
        assert self.solution.getPermutation(5, 1) == "12345"
    
    def test_last_permutation(self):
        """Test last permutation (k=n!) for various n."""
        # n=1: 1! = 1, last permutation is "1"
        assert self.solution.getPermutation(1, 1) == "1"
        
        # n=2: 2! = 2, last permutation is "21"
        assert self.solution.getPermutation(2, 2) == "21"
        
        # n=3: 3! = 6, last permutation is "321"
        assert self.solution.getPermutation(3, 6) == "321"
        
        # n=4: 4! = 24, last permutation is "4321"
        assert self.solution.getPermutation(4, 24) == "4321"
    
    def test_middle_permutations(self):
        """Test middle permutations for various n."""
        # n=4, test some middle values
        assert self.solution.getPermutation(4, 12) == "2431"  # Middle of 24 permutations
        assert self.solution.getPermutation(4, 13) == "3124"
        
        # n=3, test middle value
        assert self.solution.getPermutation(3, 3) == "213"
        assert self.solution.getPermutation(3, 4) == "231"
    
    def test_return_type(self):
        """Test that function returns string."""
        result = self.solution.getPermutation(3, 2)
        assert isinstance(result, str), "getPermutation should return string"
    
    def test_result_length(self):
        """Test that result has correct length."""
        for n in range(1, 6):
            result = self.solution.getPermutation(n, 1)
            assert len(result) == n, f"Result length should be {n}, got {len(result)}"
    
    def test_result_contains_all_digits(self):
        """Test that result contains all digits from 1 to n exactly once."""
        for n in range(1, 6):
            for k in [1, 2] if n >= 2 else [1]:  # Test first two permutations
                result = self.solution.getPermutation(n, k)
                
                # Check all digits from 1 to n are present
                expected_digits = set(str(i) for i in range(1, n + 1))
                actual_digits = set(result)
                assert actual_digits == expected_digits, \
                    f"For n={n}, k={k}, expected digits {expected_digits}, got {actual_digits}"
                
                # Check no duplicates
                assert len(result) == len(set(result)), \
                    f"Result should have no duplicate digits: {result}"
    
    def test_permutation_ordering(self):
        """Test that permutations are in lexicographic order."""
        # For n=3, verify all permutations are in correct order
        n = 3
        permutations = []
        for k in range(1, 7):  # 3! = 6
            permutations.append(self.solution.getPermutation(n, k))
        
        # Check they are in lexicographic order
        sorted_permutations = sorted(permutations)
        assert permutations == sorted_permutations, \
            f"Permutations not in lexicographic order: {permutations}"
    
    def test_specific_known_values(self):
        """Test specific known permutation values."""
        # Known values for n=4
        known_n4 = {
            1: "1234", 2: "1243", 3: "1324", 4: "1342", 5: "1423", 6: "1432",
            7: "2134", 8: "2143", 9: "2314", 10: "2341", 11: "2413", 12: "2431",
            13: "3124", 14: "3142", 15: "3214", 16: "3241", 17: "3412", 18: "3421",
            19: "4123", 20: "4132", 21: "4213", 22: "4231", 23: "4312", 24: "4321"
        }
        
        for k, expected in known_n4.items():
            result = self.solution.getPermutation(4, k)
            assert result == expected, f"For n=4, k={k}, expected {expected}, got {result}"
    
    def test_boundary_k_values(self):
        """Test boundary values of k."""
        # Test k=1 (first permutation)
        assert self.solution.getPermutation(3, 1) == "123"
        
        # Test k=n! (last permutation)
        assert self.solution.getPermutation(3, 6) == "321"
        
        # Test k=2 (second permutation)
        assert self.solution.getPermutation(3, 2) == "132"
        
        # Test k=n!-1 (second to last permutation)
        assert self.solution.getPermutation(3, 5) == "312"


class TestPerformance:
    """Performance tests for permutation sequence algorithm."""
    
    def setup_method(self):
        """Setup method to create Solution instance."""
        self.solution = Solution()
    
    def test_performance_small_n(self):
        """Test performance with small n values."""
        for n in range(1, 6):
            start_time = time.perf_counter()
            result = self.solution.getPermutation(n, 1)
            end_time = time.perf_counter()
            
            duration = end_time - start_time
            assert duration < 0.1, f"Small n={n} took too long: {duration:.4f}s"
            assert isinstance(result, str), "Should return string"
    
    def test_performance_medium_n(self):
        """Test performance with medium n values."""
        # Note: Current implementation generates all permutations, so it's exponential
        # Test with n=6 (6! = 720 permutations)
        n = 6
        start_time = time.perf_counter()
        result = self.solution.getPermutation(n, 1)
        end_time = time.perf_counter()
        
        duration = end_time - start_time
        # Allow more time for exponential algorithm
        assert duration < 5.0, f"Medium n={n} took too long: {duration:.4f}s"
        assert len(result) == n, "Result should have correct length"
    
    def test_performance_different_k_values(self):
        """Test that performance doesn't vary significantly with k."""
        n = 5
        k_values = [1, 60, 120]  # First, middle, last for n=5 (5! = 120)
        
        times = []
        for k in k_values:
            start_time = time.perf_counter()
            result = self.solution.getPermutation(n, k)
            end_time = time.perf_counter()
            
            times.append(end_time - start_time)
            assert isinstance(result, str), f"Should return string for k={k}"
        
        # All should complete in reasonable time
        for i, duration in enumerate(times):
            assert duration < 2.0, f"k={k_values[i]} took too long: {duration:.4f}s"
    
    def test_exponential_time_warning(self):
        """Test that algorithm completes for reasonable inputs despite exponential complexity."""
        # Current implementation is O(n! * n) which is very inefficient
        # Test that it at least works for small values
        n = 5  # 5! = 120
        
        start_time = time.perf_counter()
        result = self.solution.getPermutation(n, 60)  # Middle permutation
        end_time = time.perf_counter()
        
        duration = end_time - start_time
        # This is expected to be slow due to algorithm inefficiency
        assert duration < 10.0, f"Algorithm too slow even for n={n}: {duration:.4f}s"
        assert len(result) == n, "Result should have correct length"


class TestErrorHandling:
    """Error handling and edge case tests."""
    
    def setup_method(self):
        """Setup method to create Solution instance."""
        self.solution = Solution()
    
    def test_invalid_n_values(self):
        """Test handling of invalid n values."""
        invalid_n_values = [0, -1, -5]
        
        for n in invalid_n_values:
            try:
                result = self.solution.getPermutation(n, 1)
                # If no exception, result should be reasonable
                assert isinstance(result, str), f"Should return string for n={n}"
            except (ValueError, IndexError, RecursionError):
                # Expected behavior for invalid inputs
                pass
    
    def test_invalid_k_values(self):
        """Test handling of invalid k values."""
        n = 3
        invalid_k_values = [0, -1, 7, 10]  # 0, negative, > n!, much > n!
        
        for k in invalid_k_values:
            try:
                result = self.solution.getPermutation(n, k)
                # If no exception, result should be reasonable
                assert isinstance(result, str), f"Should return string for k={k}"
            except (ValueError, IndexError):
                # Expected behavior for invalid k values
                pass
    
    def test_none_input_handling(self):
        """Test handling of None inputs."""
        try:
            result = self.solution.getPermutation(None, 1)
            assert isinstance(result, str) or result is None
        except (TypeError, AttributeError):
            # Expected behavior for None input
            pass
        
        try:
            result = self.solution.getPermutation(3, None)
            assert isinstance(result, str) or result is None
        except (TypeError, AttributeError):
            # Expected behavior for None input
            pass
    
    def test_float_input_handling(self):
        """Test handling of float inputs."""
        try:
            result = self.solution.getPermutation(3.5, 2)
            assert isinstance(result, str), "Should handle float n gracefully"
        except (TypeError, ValueError):
            # Expected behavior for float input
            pass
        
        try:
            result = self.solution.getPermutation(3, 2.5)
            assert isinstance(result, str), "Should handle float k gracefully"
        except (TypeError, ValueError):
            # Expected behavior for float input
            pass
    
    def test_string_input_handling(self):
        """Test handling of string inputs."""
        try:
            result = self.solution.getPermutation("3", 2)
            assert isinstance(result, str), "Should handle string n gracefully"
        except (TypeError, ValueError):
            # Expected behavior for string input
            pass
        
        try:
            result = self.solution.getPermutation(3, "2")
            assert isinstance(result, str), "Should handle string k gracefully"
        except (TypeError, ValueError):
            # Expected behavior for string input
            pass


class TestAlgorithmInternals:
    """Test algorithm internal logic and helper functions."""
    
    def setup_method(self):
        """Setup method to create Solution instance."""
        self.solution = Solution()
    
    def test_nums_array_generation(self):
        """Test that nums array is generated correctly."""
        # We can't directly test the internal nums array, but we can verify
        # the behavior that depends on it
        
        # For n=1, should use [1]
        result = self.solution.getPermutation(1, 1)
        assert result == "1"
        
        # For n=3, should use [1, 2, 3]
        result = self.solution.getPermutation(3, 1)
        assert result == "123"
        
        # For n=5, should use [1, 2, 3, 4, 5]
        result = self.solution.getPermutation(5, 1)
        assert result == "12345"
    
    def test_permute_function_behavior(self):
        """Test behavior that depends on the internal permute function."""
        # Test that permute generates correct number of permutations
        # We can verify this by checking that all k values from 1 to n! work
        
        n = 3
        factorial_n = 6  # 3! = 6
        
        results = set()
        for k in range(1, factorial_n + 1):
            result = self.solution.getPermutation(n, k)
            results.add(result)
        
        # Should have exactly n! unique permutations
        assert len(results) == factorial_n, f"Should have {factorial_n} unique permutations"
        
        # Each should be a valid permutation of digits 1 to n
        expected_digits = set(str(i) for i in range(1, n + 1))
        for result in results:
            assert set(result) == expected_digits, f"Invalid permutation: {result}"
    
    def test_result_string_construction(self):
        """Test that result string is constructed correctly."""
        # Test that result contains only digits 1 to n
        for n in range(1, 5):
            result = self.solution.getPermutation(n, 1)
            
            # Should contain only digits
            assert result.isdigit(), f"Result should contain only digits: {result}"
            
            # Should contain digits 1 to n
            for i in range(1, n + 1):
                assert str(i) in result, f"Result should contain digit {i}: {result}"
    
    def test_edge_cases_in_permute_function(self):
        """Test edge cases that exercise the permute function."""
        # Test cases that would exercise different branches in permute
        
        # Empty case (n=0) - though this might not be valid input
        try:
            result = self.solution.getPermutation(0, 1)
            # If it works, should return empty string or handle gracefully
            assert isinstance(result, str), "Should return string for n=0"
        except (ValueError, IndexError, RecursionError):
            # Expected for invalid input
            pass
        
        # Single element case (n=1)
        result = self.solution.getPermutation(1, 1)
        assert result == "1", "Single element case should return '1'"


class TestBoundaryConditions:
    """Boundary condition tests."""
    
    def setup_method(self):
        """Setup method to create Solution instance."""
        self.solution = Solution()
    
    def test_minimum_valid_inputs(self):
        """Test minimum valid inputs."""
        # Minimum valid case: n=1, k=1
        result = self.solution.getPermutation(1, 1)
        assert result == "1"
        assert len(result) == 1
        assert result.isdigit()
    
    def test_small_n_all_k_values(self):
        """Test all valid k values for small n."""
        # Test n=2 with all valid k values
        n = 2
        expected = ["12", "21"]
        for k in range(1, 3):  # k = 1, 2
            result = self.solution.getPermutation(n, k)
            assert result == expected[k-1], f"For n={n}, k={k}, expected {expected[k-1]}"
        
        # Test n=3 with all valid k values
        n = 3
        expected = ["123", "132", "213", "231", "312", "321"]
        for k in range(1, 7):  # k = 1 to 6
            result = self.solution.getPermutation(n, k)
            assert result == expected[k-1], f"For n={n}, k={k}, expected {expected[k-1]}"
    
    def test_maximum_practical_inputs(self):
        """Test with maximum practical inputs given algorithm complexity."""
        # Due to exponential complexity, test with reasonable maximum
        n = 6  # 6! = 720
        
        # Test first and last permutations
        first = self.solution.getPermutation(n, 1)
        assert first == "123456"
        
        last = self.solution.getPermutation(n, 720)
        assert last == "654321"
        
        # Test middle permutation
        middle = self.solution.getPermutation(n, 360)
        assert len(middle) == n
        assert set(middle) == set("123456")
    
    def test_k_boundary_values(self):
        """Test k at boundary values."""
        n = 4  # 4! = 24
        
        # Test k=1 (first)
        result = self.solution.getPermutation(n, 1)
        assert result == "1234"
        
        # Test k=24 (last)
        result = self.solution.getPermutation(n, 24)
        assert result == "4321"
        
        # Test k=2 (second)
        result = self.solution.getPermutation(n, 2)
        assert result == "1243"
        
        # Test k=23 (second to last)
        result = self.solution.getPermutation(n, 23)
        assert result == "4312"


class TestMathematicalProperties:
    """Test mathematical properties of permutations."""
    
    def setup_method(self):
        """Setup method to create Solution instance."""
        self.solution = Solution()
    
    def test_factorial_property(self):
        """Test that n! permutations are generated."""
        # For small n, verify we can get all n! permutations
        factorials = {1: 1, 2: 2, 3: 6, 4: 24}
        
        for n, factorial in factorials.items():
            if n <= 3:  # Only test small values due to performance
                permutations = set()
                for k in range(1, factorial + 1):
                    result = self.solution.getPermutation(n, k)
                    permutations.add(result)
                
                assert len(permutations) == factorial, \
                    f"Should generate {factorial} unique permutations for n={n}"
    
    def test_lexicographic_ordering_property(self):
        """Test that permutations follow lexicographic ordering."""
        n = 3
        permutations = []
        
        for k in range(1, 7):  # 3! = 6
            permutations.append(self.solution.getPermutation(n, k))
        
        # Check lexicographic ordering
        for i in range(len(permutations) - 1):
            assert permutations[i] < permutations[i + 1], \
                f"Permutations not in lexicographic order: {permutations[i]} >= {permutations[i+1]}"
    
    def test_permutation_completeness(self):
        """Test that all possible permutations are covered."""
        n = 3
        generated_perms = set()
        
        for k in range(1, 7):  # 3! = 6
            perm = self.solution.getPermutation(n, k)
            generated_perms.add(perm)
        
        # Generate all expected permutations manually
        import itertools
        expected_perms = set()
        for perm in itertools.permutations("123"):
            expected_perms.add("".join(perm))
        
        assert generated_perms == expected_perms, \
            f"Generated permutations don't match expected: {generated_perms} vs {expected_perms}"
    
    def test_digit_uniqueness_property(self):
        """Test that each permutation uses each digit exactly once."""
        for n in range(1, 5):
            for k in [1, 2] if n > 1 else [1]:
                result = self.solution.getPermutation(n, k)
                
                # Check each digit 1 to n appears exactly once
                for digit in range(1, n + 1):
                    count = result.count(str(digit))
                    assert count == 1, \
                        f"Digit {digit} appears {count} times in {result}, should be 1"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])