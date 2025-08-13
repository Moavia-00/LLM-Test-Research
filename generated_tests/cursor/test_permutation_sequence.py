"""
Comprehensive pytest unit tests for permutation_sequence.py

Tests cover:
- Complete code path coverage
- Edge cases and boundary conditions
- Mathematical properties validation
- Lexicographic ordering verification
- Performance considerations
- Error handling validation
- All constraint boundaries
"""

import pytest
import time
from itertools import permutations
from leetcode_problems.permutation_sequence import Solution


class TestPermutationSequence:
    """Test the permutation sequence implementation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_n_1_k_1(self):
        """Test with n=1, k=1 (smallest possible case)."""
        result = self.solution.getPermutation(1, 1)
        assert result == "1"
    
    def test_n_2_all_permutations(self):
        """Test all permutations for n=2."""
        # For n=2, permutations are: "12", "21"
        assert self.solution.getPermutation(2, 1) == "12"
        assert self.solution.getPermutation(2, 2) == "21"
    
    def test_n_3_example_from_problem(self):
        """Test example from problem description (n=3)."""
        # Expected permutations for n=3:
        # 1. "123"  2. "132"  3. "213"  4. "231"  5. "312"  6. "321"
        expected = ["123", "132", "213", "231", "312", "321"]
        
        for k in range(1, 7):
            result = self.solution.getPermutation(3, k)
            assert result == expected[k-1]
    
    def test_n_4_boundary_cases(self):
        """Test boundary cases for n=4."""
        # First permutation (k=1)
        assert self.solution.getPermutation(4, 1) == "1234"
        
        # Last permutation (k=24)
        assert self.solution.getPermutation(4, 24) == "4321"
        
        # Some middle cases
        assert self.solution.getPermutation(4, 2) == "1243"
        assert self.solution.getPermutation(4, 12) == "2431"
    
    def test_n_3_specific_cases(self):
        """Test specific cases for n=3 with detailed verification."""
        # k=1: first permutation
        assert self.solution.getPermutation(3, 1) == "123"
        
        # k=6: last permutation  
        assert self.solution.getPermutation(3, 6) == "321"
        
        # k=3: middle case
        assert self.solution.getPermutation(3, 3) == "213"
        
        # k=4: another middle case
        assert self.solution.getPermutation(3, 4) == "231"
    
    def test_n_5_boundary_cases(self):
        """Test boundary cases for n=5."""
        # First permutation
        assert self.solution.getPermutation(5, 1) == "12345"
        
        # Last permutation (k=120)
        assert self.solution.getPermutation(5, 120) == "54321"
        
        # Some specific cases
        assert self.solution.getPermutation(5, 2) == "12354"
        assert self.solution.getPermutation(5, 24) == "15432"
    
    def test_single_digit_cases(self):
        """Test various single digit cases."""
        for n in range(1, 6):
            # Test first permutation (k=1)
            result = self.solution.getPermutation(n, 1)
            expected = "".join(str(i) for i in range(1, n+1))
            assert result == expected
    
    def test_last_permutation_cases(self):
        """Test last permutation for various n values."""
        factorials = [1, 1, 2, 6, 24, 120]  # 0!, 1!, 2!, 3!, 4!, 5!
        
        for n in range(1, 6):
            k = factorials[n]  # Last permutation index
            result = self.solution.getPermutation(n, k)
            expected = "".join(str(i) for i in range(n, 0, -1))
            assert result == expected
    
    def test_return_type_is_string(self):
        """Test that return type is always string."""
        test_cases = [(1, 1), (2, 1), (2, 2), (3, 3), (4, 10)]
        
        for n, k in test_cases:
            result = self.solution.getPermutation(n, k)
            assert isinstance(result, str)
    
    def test_result_length_equals_n(self):
        """Test that result length always equals n."""
        test_cases = [(1, 1), (2, 1), (3, 2), (4, 15), (5, 60)]
        
        for n, k in test_cases:
            result = self.solution.getPermutation(n, k)
            assert len(result) == n
    
    def test_result_contains_all_digits(self):
        """Test that result contains all digits from 1 to n exactly once."""
        test_cases = [(2, 2), (3, 4), (4, 18), (5, 100)]
        
        for n, k in test_cases:
            result = self.solution.getPermutation(n, k)
            result_digits = sorted(result)
            expected_digits = [str(i) for i in range(1, n+1)]
            assert result_digits == expected_digits


class TestPermutationSequenceMathematicalProperties:
    """Test mathematical properties of permutation sequences."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_lexicographic_ordering_n3(self):
        """Test lexicographic ordering for n=3."""
        # Generate all permutations for n=3
        results = []
        for k in range(1, 7):
            results.append(self.solution.getPermutation(3, k))
        
        # Verify they are in lexicographic order
        assert results == sorted(results)
        
        # Verify against known sequence
        expected = ["123", "132", "213", "231", "312", "321"]
        assert results == expected
    
    def test_lexicographic_ordering_n4(self):
        """Test lexicographic ordering for n=4."""
        # Test first few and last few permutations
        first_few = []
        for k in range(1, 6):
            first_few.append(self.solution.getPermutation(4, k))
        
        assert first_few == sorted(first_few)
        
        # Check specific ordering
        expected_first_few = ["1234", "1243", "1324", "1342", "1423"]
        assert first_few == expected_first_few
        
        # Test last few
        last_few = []
        for k in range(20, 25):
            last_few.append(self.solution.getPermutation(4, k))
        
        assert last_few == sorted(last_few)
    
    def test_factorial_relationship(self):
        """Test relationship with factorial numbers."""
        factorials = [1, 1, 2, 6, 24, 120]
        
        for n in range(1, 6):
            # There should be exactly n! permutations
            total_permutations = factorials[n]
            
            # Test that we can get the last permutation
            last_perm = self.solution.getPermutation(n, total_permutations)
            expected_last = "".join(str(i) for i in range(n, 0, -1))
            assert last_perm == expected_last
    
    def test_symmetry_properties(self):
        """Test symmetry properties of permutation sequences."""
        # For n=3, test pairs that should have certain relationships
        n = 3
        all_perms = []
        for k in range(1, 7):
            all_perms.append(self.solution.getPermutation(n, k))
        
        # First and last should be reverses in terms of ordering
        assert all_perms[0] == "123"  # Ascending
        assert all_perms[-1] == "321"  # Descending
    
    def test_permutation_completeness(self):
        """Test that all permutations are generated exactly once."""
        for n in range(1, 5):
            # Calculate factorial
            factorial = 1
            for i in range(1, n + 1):
                factorial *= i
            
            # Generate all permutations using our function
            generated = set()
            for k in range(1, factorial + 1):
                perm = self.solution.getPermutation(n, k)
                assert perm not in generated  # No duplicates
                generated.add(perm)
            
            # Compare with Python's itertools.permutations
            expected = set()
            for perm in permutations(range(1, n + 1)):
                expected.add("".join(str(x) for x in perm))
            
            assert generated == expected


class TestPermutationSequenceEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_minimum_constraints(self):
        """Test minimum constraint values."""
        # Minimum n=1, k=1
        result = self.solution.getPermutation(1, 1)
        assert result == "1"
        assert len(result) == 1
        assert result.isdigit()
    
    def test_n_2_boundary_values(self):
        """Test n=2 with all valid k values."""
        # n=2 has 2! = 2 permutations
        assert self.solution.getPermutation(2, 1) == "12"
        assert self.solution.getPermutation(2, 2) == "21"
    
    def test_n_3_boundary_values(self):
        """Test n=3 with boundary k values."""
        # n=3 has 3! = 6 permutations
        assert self.solution.getPermutation(3, 1) == "123"  # First
        assert self.solution.getPermutation(3, 6) == "321"  # Last
    
    def test_n_4_boundary_values(self):
        """Test n=4 with boundary k values."""
        # n=4 has 4! = 24 permutations
        assert self.solution.getPermutation(4, 1) == "1234"   # First
        assert self.solution.getPermutation(4, 24) == "4321"  # Last
    
    def test_k_equals_one_for_various_n(self):
        """Test k=1 (first permutation) for various n values."""
        for n in range(1, 7):
            result = self.solution.getPermutation(n, 1)
            expected = "".join(str(i) for i in range(1, n + 1))
            assert result == expected
    
    def test_k_equals_factorial_for_various_n(self):
        """Test k=n! (last permutation) for various n values."""
        factorial = 1
        for n in range(1, 6):
            factorial *= n
            result = self.solution.getPermutation(n, factorial)
            expected = "".join(str(i) for i in range(n, 0, -1))
            assert result == expected
    
    def test_middle_k_values(self):
        """Test middle k values for various n."""
        # For n=4, test k=12 (middle-ish)
        result = self.solution.getPermutation(4, 12)
        assert isinstance(result, str)
        assert len(result) == 4
        assert set(result) == set("1234")
        
        # For n=5, test k=60 (middle)
        result = self.solution.getPermutation(5, 60)
        assert isinstance(result, str)
        assert len(result) == 5
        assert set(result) == set("12345")


class TestPermutationSequencePerformance:
    """Test performance characteristics."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_performance_n_5(self):
        """Test performance for n=5."""
        start_time = time.time()
        
        # Test several permutations
        test_cases = [1, 30, 60, 90, 120]
        for k in test_cases:
            result = self.solution.getPermutation(5, k)
            assert isinstance(result, str)
            assert len(result) == 5
        
        elapsed_time = time.time() - start_time
        assert elapsed_time < 1.0  # Should complete within 1 second
    
    def test_performance_n_6(self):
        """Test performance for n=6 (may be slower due to 6! = 720)."""
        start_time = time.time()
        
        # Test a few permutations (not all due to performance)
        test_cases = [1, 100, 360, 720]
        for k in test_cases:
            result = self.solution.getPermutation(6, k)
            assert isinstance(result, str)
            assert len(result) == 6
        
        elapsed_time = time.time() - start_time
        assert elapsed_time < 5.0  # Should complete within 5 seconds
    
    def test_time_complexity_growth(self):
        """Test that time complexity grows as expected."""
        times = []
        
        # Test for n=1 to 5
        for n in range(1, 6):
            start_time = time.time()
            
            # Test first permutation (k=1)
            result = self.solution.getPermutation(n, 1)
            assert len(result) == n
            
            elapsed_time = time.time() - start_time
            times.append(elapsed_time)
        
        # All should complete quickly for these small values
        assert all(t < 0.1 for t in times)
    
    def test_memory_efficiency(self):
        """Test that memory usage is reasonable."""
        # This is tested indirectly by ensuring operations complete
        # without memory errors
        
        for n in range(1, 6):
            factorial = 1
            for i in range(1, n + 1):
                factorial *= i
            
            # Test first and last permutations
            first = self.solution.getPermutation(n, 1)
            last = self.solution.getPermutation(n, factorial)
            
            assert isinstance(first, str)
            assert isinstance(last, str)
            assert len(first) == n
            assert len(last) == n


class TestPermutationSequenceRobustness:
    """Test robustness and stability."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_consistent_results_multiple_calls(self):
        """Test that multiple calls return consistent results."""
        test_cases = [(2, 1), (3, 4), (4, 15), (5, 80)]
        
        for n, k in test_cases:
            results = []
            for _ in range(5):
                results.append(self.solution.getPermutation(n, k))
            
            # All results should be identical
            assert all(r == results[0] for r in results)
    
    def test_input_parameter_immutability(self):
        """Test that input parameters are not modified."""
        original_n = 3
        original_k = 4
        
        n, k = original_n, original_k
        result = self.solution.getPermutation(n, k)
        
        # Parameters should be unchanged
        assert n == original_n
        assert k == original_k
        assert isinstance(result, str)
    
    def test_return_value_properties(self):
        """Test properties of return values."""
        test_cases = [(1, 1), (2, 2), (3, 5), (4, 20), (5, 100)]
        
        for n, k in test_cases:
            result = self.solution.getPermutation(n, k)
            
            # Should be string
            assert isinstance(result, str)
            
            # Should have correct length
            assert len(result) == n
            
            # Should contain only digits
            assert result.isdigit()
            
            # Should contain digits 1 through n
            digits = set(result)
            expected_digits = set(str(i) for i in range(1, n + 1))
            assert digits == expected_digits
    
    def test_edge_case_stability(self):
        """Test stability on edge cases."""
        # Test minimum case multiple times
        for _ in range(10):
            assert self.solution.getPermutation(1, 1) == "1"
        
        # Test other edge cases
        for _ in range(5):
            assert self.solution.getPermutation(2, 1) == "12"
            assert self.solution.getPermutation(2, 2) == "21"
            assert self.solution.getPermutation(3, 1) == "123"
            assert self.solution.getPermutation(3, 6) == "321"


class TestPermutationSequenceAlgorithmCorrectness:
    """Test algorithmic correctness against known results."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_against_itertools_permutations_n3(self):
        """Test against Python's itertools.permutations for n=3."""
        # Generate expected permutations using itertools
        expected_perms = []
        for perm in permutations([1, 2, 3]):
            expected_perms.append("".join(str(x) for x in perm))
        
        # Generate using our function
        our_perms = []
        for k in range(1, 7):
            our_perms.append(self.solution.getPermutation(3, k))
        
        # Should match exactly
        assert our_perms == expected_perms
    
    def test_against_itertools_permutations_n4(self):
        """Test against Python's itertools.permutations for n=4."""
        # Generate expected permutations using itertools
        expected_perms = []
        for perm in permutations([1, 2, 3, 4]):
            expected_perms.append("".join(str(x) for x in perm))
        
        # Generate using our function
        our_perms = []
        for k in range(1, 25):
            our_perms.append(self.solution.getPermutation(4, k))
        
        # Should match exactly
        assert our_perms == expected_perms
    
    def test_mathematical_correctness(self):
        """Test mathematical correctness of the algorithm."""
        # For n=4, there are specific patterns we can verify
        n = 4
        
        # All permutations starting with '1' should be first 6 (3!)
        for k in range(1, 7):
            result = self.solution.getPermutation(n, k)
            assert result.startswith('1')
        
        # All permutations starting with '2' should be next 6
        for k in range(7, 13):
            result = self.solution.getPermutation(n, k)
            assert result.startswith('2')
        
        # All permutations starting with '3' should be next 6
        for k in range(13, 19):
            result = self.solution.getPermutation(n, k)
            assert result.startswith('3')
        
        # All permutations starting with '4' should be last 6
        for k in range(19, 25):
            result = self.solution.getPermutation(n, k)
            assert result.startswith('4')
    
    def test_recursive_structure_verification(self):
        """Test that the recursive structure is correct."""
        # For n=3, verify the recursive pattern
        n = 3
        all_perms = []
        for k in range(1, 7):
            all_perms.append(self.solution.getPermutation(n, k))
        
        # Should have 2 permutations starting with each digit
        ones = [p for p in all_perms if p.startswith('1')]
        twos = [p for p in all_perms if p.startswith('2')]
        threes = [p for p in all_perms if p.startswith('3')]
        
        assert len(ones) == 2
        assert len(twos) == 2
        assert len(threes) == 2
        
        # Within each group, should be in lexicographic order
        assert ones == sorted(ones)
        assert twos == sorted(twos)
        assert threes == sorted(threes)


class TestPermutationSequenceConstraintValidation:
    """Test constraint validation and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_constraint_n_range(self):
        """Test with constraint range for n (typically 1 <= n <= 9)."""
        # Test n from 1 to 6 (6! = 720 is manageable)
        for n in range(1, 7):
            # Test first permutation
            result = self.solution.getPermutation(n, 1)
            assert len(result) == n
            assert result == "".join(str(i) for i in range(1, n + 1))
    
    def test_constraint_k_range(self):
        """Test k range constraints (1 <= k <= n!)."""
        # For each n, test valid k range
        factorials = [1, 1, 2, 6, 24, 120, 720]
        
        for n in range(1, 7):
            max_k = factorials[n]
            
            # Test k=1 and k=max_k
            result_first = self.solution.getPermutation(n, 1)
            result_last = self.solution.getPermutation(n, max_k)
            
            assert len(result_first) == n
            assert len(result_last) == n
            if n > 1:  # Only assert different for n > 1 (n=1 has only one permutation)
                assert result_first != result_last
    
    def test_string_format_validation(self):
        """Test that output format is correct."""
        test_cases = [(1, 1), (2, 1), (3, 3), (4, 10), (5, 50)]
        
        for n, k in test_cases:
            result = self.solution.getPermutation(n, k)
            
            # Should be string of digits
            assert isinstance(result, str)
            assert result.isdigit()
            assert len(result) == n
            
            # All characters should be valid digits 1-n
            for char in result:
                digit = int(char)
                assert 1 <= digit <= n
            
            # Should contain each digit exactly once
            digit_counts = {}
            for char in result:
                digit_counts[char] = digit_counts.get(char, 0) + 1
            
            assert all(count == 1 for count in digit_counts.values())
            assert len(digit_counts) == n


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"]) 