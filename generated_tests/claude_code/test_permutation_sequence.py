"""
Comprehensive pytest unit tests for permutation sequence implementation.
Tests the recursive algorithm that generates the kth permutation sequence.

Problem: The set [1, 2, 3, ..., n] contains a total of n! unique permutations.
Given n and k, return the kth permutation sequence.
"""

import pytest
import time
from typing import List, Callable
from leetcode_problems.permutation_sequence import Solution


class TestSolutionInitialization:
    """Test the Solution class initialization."""
    
    def test_solution_creation(self):
        """Test Solution class can be instantiated."""
        solution = Solution()
        assert hasattr(solution, 'getPermutation')
        assert callable(solution.getPermutation)


class TestGetPermutationBasicCases:
    """Test basic functionality of getPermutation method."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_n_1_k_1(self):
        """Test smallest possible case n=1, k=1."""
        assert self.solution.getPermutation(1, 1) == "1"
    
    def test_n_2_k_1(self):
        """Test n=2, k=1 (first permutation)."""
        assert self.solution.getPermutation(2, 1) == "12"
    
    def test_n_2_k_2(self):
        """Test n=2, k=2 (second permutation)."""
        assert self.solution.getPermutation(2, 2) == "21"
    
    def test_n_3_example_cases(self):
        """Test all n=3 cases from problem description."""
        expected_permutations = {
            1: "123",
            2: "132",
            3: "213",
            4: "231",
            5: "312",
            6: "321"
        }
        
        for k, expected in expected_permutations.items():
            result = self.solution.getPermutation(3, k)
            assert result == expected, f"getPermutation(3, {k}) should return '{expected}', got '{result}'"
    
    def test_n_4_first_permutation(self):
        """Test first permutation for n=4."""
        assert self.solution.getPermutation(4, 1) == "1234"
    
    def test_n_4_last_permutation(self):
        """Test last permutation for n=4."""
        assert self.solution.getPermutation(4, 24) == "4321"  # 4! = 24
    
    def test_n_4_middle_permutations(self):
        """Test some middle permutations for n=4."""
        # Test a few specific cases
        assert self.solution.getPermutation(4, 12) == "2431"  # Middle-ish permutation
        assert self.solution.getPermutation(4, 6) == "1432"   # Another test case
    
    def test_n_5_boundary_cases(self):
        """Test boundary cases for n=5."""
        assert self.solution.getPermutation(5, 1) == "12345"    # First
        assert self.solution.getPermutation(5, 120) == "54321"  # Last (5! = 120)


class TestGetPermutationCorrectnessValidation:
    """Test correctness by validating permutation properties."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_permutation_length(self):
        """Test that returned permutations have correct length."""
        for n in range(1, 6):
            for k in [1, 2]:  # Test first two permutations
                if k <= self.factorial(n):
                    result = self.solution.getPermutation(n, k)
                    assert len(result) == n, f"Permutation for n={n} should have length {n}, got {len(result)}"
    
    def test_permutation_contains_all_digits(self):
        """Test that permutations contain all expected digits."""
        for n in range(1, 6):
            expected_digits = set(str(i) for i in range(1, n + 1))
            result = self.solution.getPermutation(n, 1)
            actual_digits = set(result)
            assert actual_digits == expected_digits, f"Permutation should contain digits {expected_digits}, got {actual_digits}"
    
    def test_permutation_no_duplicate_digits(self):
        """Test that permutations have no duplicate digits."""
        for n in range(1, 6):
            result = self.solution.getPermutation(n, 1)
            assert len(result) == len(set(result)), f"Permutation '{result}' should have no duplicate digits"
    
    def test_permutation_digits_in_range(self):
        """Test that all digits are in the expected range [1, n]."""
        for n in range(1, 6):
            result = self.solution.getPermutation(n, 1)
            for digit in result:
                digit_val = int(digit)
                assert 1 <= digit_val <= n, f"Digit {digit_val} should be in range [1, {n}]"
    
    def factorial(self, n: int) -> int:
        """Helper method to calculate factorial."""
        if n <= 1:
            return 1
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    
    def test_all_permutations_unique(self):
        """Test that all permutations for small n are unique."""
        for n in range(1, 5):  # Test up to n=4 to keep it manageable
            factorial_n = self.factorial(n)
            permutations = set()
            
            for k in range(1, factorial_n + 1):
                perm = self.solution.getPermutation(n, k)
                assert perm not in permutations, f"Duplicate permutation '{perm}' found for n={n}"
                permutations.add(perm)
            
            assert len(permutations) == factorial_n, f"Should generate {factorial_n} unique permutations for n={n}"


class TestGetPermutationSequenceOrdering:
    """Test that permutations are generated in lexicographic order."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_lexicographic_ordering_n_3(self):
        """Test lexicographic ordering for n=3."""
        expected_sequence = ["123", "132", "213", "231", "312", "321"]
        
        for k, expected in enumerate(expected_sequence, 1):
            result = self.solution.getPermutation(3, k)
            assert result == expected, f"Permutation {k} should be '{expected}', got '{result}'"
    
    def test_lexicographic_ordering_comparison(self):
        """Test that consecutive permutations are in lexicographic order."""
        for n in range(2, 5):  # Test n=2, 3, 4
            factorial_n = self.factorial(n)
            
            for k in range(1, min(factorial_n, 10)):  # Test first 10 permutations or all if fewer
                perm1 = self.solution.getPermutation(n, k)
                if k < factorial_n:
                    perm2 = self.solution.getPermutation(n, k + 1)
                    assert perm1 < perm2, f"Permutation {k} ('{perm1}') should be lexicographically less than {k+1} ('{perm2}')"
    
    def factorial(self, n: int) -> int:
        """Helper method to calculate factorial."""
        if n <= 1:
            return 1
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    
    def test_first_permutation_property(self):
        """Test that first permutation is always ascending sequence."""
        for n in range(1, 8):
            result = self.solution.getPermutation(n, 1)
            expected = ''.join(str(i) for i in range(1, n + 1))
            assert result == expected, f"First permutation for n={n} should be '{expected}', got '{result}'"
    
    def test_last_permutation_property(self):
        """Test that last permutation is always descending sequence."""
        for n in range(1, 6):  # Keep it small due to factorial growth
            factorial_n = self.factorial(n)
            result = self.solution.getPermutation(n, factorial_n)
            expected = ''.join(str(i) for i in range(n, 0, -1))
            assert result == expected, f"Last permutation for n={n} should be '{expected}', got '{result}'"


class TestGetPermutationEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_minimum_n_and_k(self):
        """Test minimum values n=1, k=1."""
        assert self.solution.getPermutation(1, 1) == "1"
    
    def test_n_2_all_cases(self):
        """Test all cases for n=2."""
        assert self.solution.getPermutation(2, 1) == "12"
        assert self.solution.getPermutation(2, 2) == "21"
    
    def test_n_3_all_cases(self):
        """Test all cases for n=3."""
        expected = ["123", "132", "213", "231", "312", "321"]
        for k, exp in enumerate(expected, 1):
            assert self.solution.getPermutation(3, k) == exp
    
    def factorial(self, n: int) -> int:
        """Helper method to calculate factorial."""
        if n <= 1:
            return 1
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    
    def test_k_equals_factorial(self):
        """Test when k equals n! (last permutation)."""
        for n in range(1, 6):
            factorial_n = self.factorial(n)
            result = self.solution.getPermutation(n, factorial_n)
            expected = ''.join(str(i) for i in range(n, 0, -1))  # Descending
            assert result == expected, f"getPermutation({n}, {factorial_n}) should return '{expected}'"
    
    def test_k_equals_one(self):
        """Test when k=1 (first permutation)."""
        for n in range(1, 8):
            result = self.solution.getPermutation(n, 1)
            expected = ''.join(str(i) for i in range(1, n + 1))  # Ascending
            assert result == expected, f"getPermutation({n}, 1) should return '{expected}'"
    
    def test_single_digit_permutations(self):
        """Test single digit permutations thoroughly."""
        assert self.solution.getPermutation(1, 1) == "1"
    
    def test_two_digit_permutations_exhaustive(self):
        """Test all two-digit permutations exhaustively."""
        expected_permutations = ["12", "21"]
        for k, expected in enumerate(expected_permutations, 1):
            result = self.solution.getPermutation(2, k)
            assert result == expected, f"getPermutation(2, {k}) should return '{expected}', got '{result}'"


class TestGetPermutationPerformanceAndScalability:
    """Test performance characteristics and scalability limitations."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def benchmark_implementation(self, n: int, k: int) -> tuple[str, float]:
        """Benchmark the implementation and return result and execution time."""
        start_time = time.time()
        result = self.solution.getPermutation(n, k)
        end_time = time.time()
        return result, end_time - start_time
    
    def test_small_n_performance(self):
        """Test performance with small n values."""
        for n in range(1, 6):
            result, exec_time = self.benchmark_implementation(n, 1)
            assert exec_time < 1.0, f"getPermutation({n}, 1) took too long: {exec_time}s"
            assert isinstance(result, str), f"Result should be string for n={n}"
            assert len(result) == n, f"Result length should be {n} for n={n}"
    
    def test_factorial_growth_awareness(self):
        """Test awareness of factorial growth limitations."""
        # This algorithm generates all permutations, so it's limited by factorial growth
        factorials = {
            1: 1,
            2: 2, 
            3: 6,
            4: 24,
            5: 120,
            6: 720,
            7: 5040,
            8: 40320
        }
        
        for n in range(1, 7):  # Test up to n=6 to keep execution time reasonable
            factorial_n = factorials[n]
            result, exec_time = self.benchmark_implementation(n, 1)
            
            # Execution time should be reasonable for small n
            time_limit = min(5.0, factorial_n * 0.01)  # Generous time limit based on factorial
            assert exec_time < time_limit, f"getPermutation({n}, 1) took {exec_time}s, limit was {time_limit}s"
    
    def test_k_variation_performance(self):
        """Test performance with different k values."""
        n = 4
        k_values = [1, 6, 12, 18, 24]  # Various positions in the permutation sequence
        
        for k in k_values:
            result, exec_time = self.benchmark_implementation(n, k)
            assert exec_time < 2.0, f"getPermutation({n}, {k}) took too long: {exec_time}s"
            assert isinstance(result, str)
            assert len(result) == n
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenarios."""
        # For this algorithm, all permutations are generated regardless of k,
        # so performance is mainly dependent on n, not k
        test_cases = [
            (1, 1),
            (2, 2),
            (3, 6),
            (4, 24),
            (5, 120)
        ]
        
        for n, k in test_cases:
            result, exec_time = self.benchmark_implementation(n, k)
            
            # Set reasonable time limits based on factorial growth
            if n <= 3:
                time_limit = 0.1
            elif n <= 5:
                time_limit = 1.0
            else:
                time_limit = 10.0
            
            assert exec_time < time_limit, f"getPermutation({n}, {k}) took {exec_time}s, limit was {time_limit}s"
    
    @pytest.mark.parametrize("n", [1, 2, 3, 4, 5])
    def test_scalability_by_n(self, n):
        """Test scalability as n increases."""
        result, exec_time = self.benchmark_implementation(n, 1)
        
        # Verify correctness
        expected_length = n
        assert len(result) == expected_length, f"Result should have length {expected_length}"
        
        # Verify performance scales reasonably (though exponentially)
        factorial_approx = 1
        for i in range(1, n + 1):
            factorial_approx *= i
        
        # Very generous time limit due to exponential nature
        time_limit = min(10.0, factorial_approx * 0.001)
        assert exec_time < time_limit, f"Performance test failed for n={n}: {exec_time}s > {time_limit}s"


class TestGetPermutationErrorHandlingAndRobustness:
    """Test error handling and robustness."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def factorial(self, n: int) -> int:
        """Helper method to calculate factorial."""
        if n <= 1:
            return 1
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    
    def test_valid_input_ranges(self):
        """Test that function handles valid input ranges correctly."""
        # Test various valid combinations
        valid_cases = [
            (1, 1),
            (2, 1), (2, 2),
            (3, 1), (3, 3), (3, 6),
            (4, 1), (4, 12), (4, 24)
        ]
        
        for n, k in valid_cases:
            try:
                result = self.solution.getPermutation(n, k)
                assert isinstance(result, str), f"Result should be string for ({n}, {k})"
                assert len(result) == n, f"Result should have length {n} for ({n}, {k})"
            except Exception as e:
                pytest.fail(f"Valid case ({n}, {k}) raised exception: {e}")
    
    def test_return_type_consistency(self):
        """Test that return type is always string."""
        test_cases = [(1, 1), (2, 1), (3, 2), (4, 5)]
        
        for n, k in test_cases:
            result = self.solution.getPermutation(n, k)
            assert isinstance(result, str), f"Result should be string for ({n}, {k}), got {type(result)}"
    
    def test_result_format_consistency(self):
        """Test that results are properly formatted."""
        test_cases = [(1, 1), (2, 2), (3, 4), (4, 10)]
        
        for n, k in test_cases:
            result = self.solution.getPermutation(n, k)
            
            # Should be string of digits
            assert result.isdigit(), f"Result '{result}' should contain only digits"
            
            # Should have correct length
            assert len(result) == n, f"Result '{result}' should have length {n}"
            
            # All characters should be valid digits in range [1, n]
            for char in result:
                digit = int(char)
                assert 1 <= digit <= n, f"Digit {digit} should be in range [1, {n}]"
    
    def test_repeated_calls_consistency(self):
        """Test that repeated calls give consistent results."""
        test_cases = [(1, 1), (2, 2), (3, 3), (4, 8)]
        
        for n, k in test_cases:
            results = [self.solution.getPermutation(n, k) for _ in range(5)]
            
            # All results should be identical
            assert len(set(results)) == 1, f"Inconsistent results for ({n}, {k}): {results}"
    
    def test_boundary_k_values(self):
        """Test boundary k values (k=1 and k=n!)."""
        for n in range(1, 6):
            factorial_n = self.factorial(n)
            
            # Test k=1 (first permutation)
            result_first = self.solution.getPermutation(n, 1)
            expected_first = ''.join(str(i) for i in range(1, n + 1))
            assert result_first == expected_first, f"First permutation for n={n} should be '{expected_first}'"
            
            # Test k=n! (last permutation)
            result_last = self.solution.getPermutation(n, factorial_n)
            expected_last = ''.join(str(i) for i in range(n, 0, -1))
            assert result_last == expected_last, f"Last permutation for n={n} should be '{expected_last}'"
    
    def test_input_immutability(self):
        """Test that function doesn't modify any global state."""
        # This is more of a design test - the function should be stateless
        original_n, original_k = 3, 2
        result1 = self.solution.getPermutation(original_n, original_k)
        
        # Call with different parameters
        self.solution.getPermutation(4, 5)
        
        # Original call should still work the same
        result2 = self.solution.getPermutation(original_n, original_k)
        assert result1 == result2, "Function should be stateless"


class TestGetPermutationMathematicalProperties:
    """Test mathematical properties of the permutation sequence."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def factorial(self, n: int) -> int:
        """Helper method to calculate factorial."""
        if n <= 1:
            return 1
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    
    def test_total_permutation_count(self):
        """Test that the algorithm can generate n! permutations."""
        for n in range(1, 5):  # Keep it small for performance
            factorial_n = self.factorial(n)
            permutations = set()
            
            for k in range(1, factorial_n + 1):
                perm = self.solution.getPermutation(n, k)
                permutations.add(perm)
            
            assert len(permutations) == factorial_n, f"Should generate exactly {factorial_n} permutations for n={n}"
    
    def test_permutation_completeness(self):
        """Test that all possible permutations are generated."""
        for n in range(1, 4):  # Small n to keep test manageable
            factorial_n = self.factorial(n)
            generated_perms = set()
            
            for k in range(1, factorial_n + 1):
                perm = self.solution.getPermutation(n, k)
                generated_perms.add(perm)
            
            # Generate all possible permutations manually for comparison
            from itertools import permutations
            digits = [str(i) for i in range(1, n + 1)]
            expected_perms = set(''.join(p) for p in permutations(digits))
            
            assert generated_perms == expected_perms, f"Generated permutations don't match expected for n={n}"
    
    def test_lexicographic_ordering_property(self):
        """Test that permutations are in lexicographic order."""
        for n in range(2, 5):  # Test n=2, 3, 4
            factorial_n = self.factorial(n)
            permutations = []
            
            for k in range(1, factorial_n + 1):
                perm = self.solution.getPermutation(n, k)
                permutations.append(perm)
            
            # Check that list is sorted (lexicographic order)
            sorted_perms = sorted(permutations)
            assert permutations == sorted_perms, f"Permutations not in lexicographic order for n={n}"
    
    def test_symmetry_properties(self):
        """Test symmetry properties of permutation sequences."""
        for n in range(2, 5):
            factorial_n = self.factorial(n)
            
            # Test that first and last permutations are reverses (for digits)
            first_perm = self.solution.getPermutation(n, 1)
            last_perm = self.solution.getPermutation(n, factorial_n)
            
            expected_first = ''.join(str(i) for i in range(1, n + 1))
            expected_last = ''.join(str(i) for i in range(n, 0, -1))
            
            assert first_perm == expected_first, f"First permutation should be '{expected_first}'"
            assert last_perm == expected_last, f"Last permutation should be '{expected_last}'"
    
    def test_digit_frequency_property(self):
        """Test that each digit appears equally often across all permutations."""
        n = 3  # Keep it small for performance
        factorial_n = self.factorial(n)
        digit_counts = {str(i): 0 for i in range(1, n + 1)}
        
        for k in range(1, factorial_n + 1):
            perm = self.solution.getPermutation(n, k)
            for digit in perm:
                digit_counts[digit] += 1
        
        # Each digit should appear factorial_n times (once per permutation)
        expected_count = factorial_n
        for digit, count in digit_counts.items():
            assert count == expected_count, f"Digit {digit} appeared {count} times, expected {expected_count}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])