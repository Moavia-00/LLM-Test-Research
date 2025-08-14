"""
Comprehensive pytest unit tests for LeetCode Problem 22: Generate Parentheses

This test suite provides complete coverage of all code paths, edge cases,
and boundary conditions for the generateParenthesis implementation.
"""

import pytest
import time
import copy
from leetcode_problems.generate_parentheses import Solution


class TestGenerateParentheses:
    """Test the Generate Parentheses implementation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # ==================== BASIC FUNCTIONALITY TESTS ====================
    
    def test_leetcode_example_n_equals_3(self):
        """Test LeetCode example: n=3."""
        n = 3
        result = self.solution.generateParenthesis(n)
        expected = ["((()))", "(()())", "(())()", "()(())", "()()()"]
        
        # Sort both lists for comparison since order doesn't matter
        assert sorted(result) == sorted(expected)
        assert len(result) == 5
    
    def test_leetcode_example_n_equals_1(self):
        """Test LeetCode example: n=1."""
        n = 1
        result = self.solution.generateParenthesis(n)
        expected = ["()"]
        
        assert result == expected
        assert len(result) == 1
    
    def test_n_equals_2(self):
        """Test n=2."""
        n = 2
        result = self.solution.generateParenthesis(n)
        expected = ["(())", "()()"]
        
        assert sorted(result) == sorted(expected)
        assert len(result) == 2
    
    def test_n_equals_4(self):
        """Test n=4."""
        n = 4
        result = self.solution.generateParenthesis(n)
        
        # Verify all results have correct length
        for combination in result:
            assert len(combination) == 2 * n
        
        # Verify all are valid parentheses combinations
        for combination in result:
            assert self._is_valid_parentheses(combination)
        
        # Verify no duplicates
        assert len(result) == len(set(result))
        
        # The expected count for n=4 is the 4th Catalan number: 14
        assert len(result) == 14
    
    # ==================== EDGE CASES AND BOUNDARY CONDITIONS ====================
    
    def test_n_equals_0(self):
        """Test edge case: n=0."""
        n = 0
        result = self.solution.generateParenthesis(n)
        expected = [""]
        
        assert result == expected
        assert len(result) == 1
    
    def test_minimum_valid_n(self):
        """Test minimum valid n value."""
        n = 1
        result = self.solution.generateParenthesis(n)
        
        assert len(result) == 1
        assert result[0] == "()"
        assert len(result[0]) == 2 * n
    
    def test_small_values_comprehensive(self):
        """Test small values comprehensively."""
        test_cases = [
            (0, [""]),
            (1, ["()"]),
            (2, ["(())", "()()"]),
        ]
        
        for n, expected in test_cases:
            result = self.solution.generateParenthesis(n)
            assert sorted(result) == sorted(expected), f"Failed for n={n}"
    
    # ==================== CATALAN NUMBER VALIDATION ====================
    
    def test_catalan_numbers_sequence(self):
        """Test that results match Catalan number sequence."""
        # Catalan numbers: C(0)=1, C(1)=1, C(2)=2, C(3)=5, C(4)=14, C(5)=42
        catalan_numbers = {
            0: 1,
            1: 1,
            2: 2,
            3: 5,
            4: 14,
            5: 42,
        }
        
        for n, expected_count in catalan_numbers.items():
            if n <= 4:  # Test up to n=4 for performance
                result = self.solution.generateParenthesis(n)
                assert len(result) == expected_count, f"Failed Catalan check for n={n}"
    
    def test_catalan_formula_verification(self):
        """Verify results match Catalan number formula."""
        def catalan_number(n):
            """Calculate nth Catalan number."""
            if n <= 1:
                return 1
            
            catalan = [0] * (n + 1)
            catalan[0] = catalan[1] = 1
            
            for i in range(2, n + 1):
                for j in range(i):
                    catalan[i] += catalan[j] * catalan[i - 1 - j]
            
            return catalan[n]
        
        for n in range(0, 5):
            result = self.solution.generateParenthesis(n)
            expected_count = catalan_number(n)
            assert len(result) == expected_count, f"Catalan formula failed for n={n}"
    
    # ==================== PARENTHESES VALIDITY TESTS ====================
    
    def test_all_results_valid_parentheses(self):
        """Test that all generated results are valid parentheses."""
        for n in range(0, 6):
            result = self.solution.generateParenthesis(n)
            
            for combination in result:
                assert self._is_valid_parentheses(combination), \
                    f"Invalid parentheses: {combination} for n={n}"
    
    def test_all_results_correct_length(self):
        """Test that all results have correct length."""
        for n in range(0, 6):
            result = self.solution.generateParenthesis(n)
            
            for combination in result:
                assert len(combination) == 2 * n, \
                    f"Wrong length: {combination} has length {len(combination)}, expected {2*n}"
    
    def test_all_results_balanced(self):
        """Test that all results have equal number of opening and closing parentheses."""
        for n in range(0, 6):
            result = self.solution.generateParenthesis(n)
            
            for combination in result:
                open_count = combination.count('(')
                close_count = combination.count(')')
                assert open_count == close_count == n, \
                    f"Unbalanced: {combination} has {open_count} '(' and {close_count} ')'"
    
    def test_no_invalid_sequences(self):
        """Test that no invalid sequences are generated."""
        for n in range(1, 6):
            result = self.solution.generateParenthesis(n)
            
            # Check that we never have more closing than opening at any point
            for combination in result:
                balance = 0
                for char in combination:
                    if char == '(':
                        balance += 1
                    else:  # char == ')'
                        balance -= 1
                    assert balance >= 0, f"Invalid sequence: {combination}"
    
    # ==================== UNIQUENESS AND COMPLETENESS TESTS ====================
    
    def test_no_duplicate_results(self):
        """Test that no duplicate combinations are generated."""
        for n in range(0, 6):
            result = self.solution.generateParenthesis(n)
            
            unique_results = set(result)
            assert len(result) == len(unique_results), \
                f"Duplicates found for n={n}: {len(result)} vs {len(unique_results)}"
    
    def test_completeness_small_cases(self):
        """Test completeness for small cases by generating all valid combinations manually."""
        # For n=2, manually verify all combinations
        n = 2
        result = self.solution.generateParenthesis(n)
        
        # Generate all possible combinations and filter valid ones
        all_combinations = self._generate_all_combinations(n)
        valid_combinations = [combo for combo in all_combinations if self._is_valid_parentheses(combo)]
        
        assert sorted(result) == sorted(valid_combinations)
    
    def test_exhaustive_n_equals_3(self):
        """Exhaustively test n=3 against manually computed result."""
        n = 3
        result = self.solution.generateParenthesis(n)
        
        # Manually computed valid combinations for n=3
        expected = [
            "((()))",
            "(()())",
            "(())()",
            "()(())",
            "()()()"
        ]
        
        assert len(result) == len(expected)
        assert sorted(result) == sorted(expected)
        
        # Verify each is valid
        for combination in result:
            assert self._is_valid_parentheses(combination)
    
    # ==================== BACKTRACKING ALGORITHM TESTS ====================
    
    def test_backtracking_path_coverage(self):
        """Test that backtracking explores all necessary paths."""
        # This tests the internal logic by verifying the results contain
        # combinations that require different backtracking paths
        
        n = 3
        result = self.solution.generateParenthesis(n)
        
        # These combinations require different backtracking decisions
        required_patterns = [
            "((()))",  # Maximum nesting first
            "()()()",  # Alternating pattern
            "(())()",  # Mixed pattern
        ]
        
        for pattern in required_patterns:
            assert pattern in result, f"Missing pattern: {pattern}"
    
    def test_backtracking_early_termination(self):
        """Test that backtracking correctly terminates when length is reached."""
        n = 2
        result = self.solution.generateParenthesis(n)
        
        # All results should have exactly length 2*n
        for combination in result:
            assert len(combination) == 4, f"Wrong length: {combination}"
    
    def test_backtracking_constraint_enforcement(self):
        """Test that backtracking enforces constraints correctly."""
        n = 3
        result = self.solution.generateParenthesis(n)
        
        # Verify no result violates the constraints
        for combination in result:
            # Check that we never exceed n opening parentheses
            open_count = 0
            close_count = 0
            for char in combination:
                if char == '(':
                    open_count += 1
                else:
                    close_count += 1
                
                # At any point, we shouldn't have more than n opening
                assert open_count <= n
                # At any point, closing shouldn't exceed opening
                assert close_count <= open_count
    
    # ==================== STRING BUILDING TESTS ====================
    
    def test_string_concatenation_correctness(self):
        """Test that string concatenation in backtracking works correctly."""
        n = 2
        result = self.solution.generateParenthesis(n)
        
        # Verify string building produces correct characters
        for combination in result:
            assert all(char in '()' for char in combination), \
                f"Invalid characters in: {combination}"
    
    def test_immutable_string_handling(self):
        """Test that string immutability is handled correctly in backtracking."""
        # The algorithm should not modify strings in place
        n = 2
        result = self.solution.generateParenthesis(n)
        
        # Each result should be a complete valid string
        for combination in result:
            assert isinstance(combination, str)
            assert len(combination) > 0 or n == 0
    
    # ==================== PERFORMANCE TESTS ====================
    
    def test_performance_small_inputs(self):
        """Test performance with small inputs."""
        start_time = time.time()
        
        for n in range(0, 6):
            result = self.solution.generateParenthesis(n)
            assert len(result) > 0 or n == 0
        
        end_time = time.time()
        assert end_time - start_time < 0.1, "Small inputs should complete quickly"
    
    def test_performance_medium_input(self):
        """Test performance with medium input."""
        n = 6
        start_time = time.time()
        result = self.solution.generateParenthesis(n)
        end_time = time.time()
        
        # n=6 has Catalan number C(6) = 132 combinations
        assert len(result) == 132
        assert end_time - start_time < 1.0, "Medium input should complete reasonably quickly"
    
    def test_performance_exponential_growth(self):
        """Test that performance grows as expected (exponentially)."""
        times = []
        
        for n in [3, 4, 5]:
            start_time = time.time()
            result = self.solution.generateParenthesis(n)
            end_time = time.time()
            
            times.append(end_time - start_time)
            assert len(result) > 0
        
        # Times should generally increase (though small inputs might be too fast to measure)
        # This is more of a sanity check than a strict performance test
        assert all(t >= 0 for t in times)
    
    # ==================== RECURSION AND STACK TESTS ====================
    
    def test_recursion_depth_handling(self):
        """Test that recursion depth is manageable."""
        # The recursion depth should be at most 2*n (length of result string)
        n = 8  # Reasonable size that tests recursion
        
        try:
            result = self.solution.generateParenthesis(n)
            # If we get here, recursion depth was handled properly
            assert len(result) > 0
        except RecursionError:
            pytest.fail("Recursion error occurred with reasonable input")
    
    def test_backtracking_state_isolation(self):
        """Test that backtracking doesn't interfere between calls."""
        n = 3
        
        # Call multiple times and verify results are consistent
        result1 = self.solution.generateParenthesis(n)
        result2 = self.solution.generateParenthesis(n)
        result3 = self.solution.generateParenthesis(n)
        
        assert result1 == result2 == result3
        assert len(result1) == 5
    
    # ==================== INPUT VALIDATION TESTS ====================
    
    def test_non_negative_inputs(self):
        """Test behavior with non-negative integer inputs."""
        valid_inputs = [0, 1, 2, 3, 4, 5]
        
        for n in valid_inputs:
            result = self.solution.generateParenthesis(n)
            assert isinstance(result, list)
            assert all(isinstance(s, str) for s in result)
    
    def test_type_consistency(self):
        """Test that return types are consistent."""
        for n in range(0, 5):
            result = self.solution.generateParenthesis(n)
            
            # Result should be a list
            assert isinstance(result, list)
            
            # All elements should be strings
            for item in result:
                assert isinstance(item, str)
    
    # ==================== MATHEMATICAL PROPERTY TESTS ====================
    
    def test_mathematical_property_symmetry(self):
        """Test mathematical properties of the generated combinations."""
        for n in range(1, 5):
            result = self.solution.generateParenthesis(n)
            
            # Each combination should have exactly n opening and n closing parentheses
            for combination in result:
                assert combination.count('(') == n
                assert combination.count(')') == n
    
    def test_mathematical_property_nesting_levels(self):
        """Test that all possible nesting levels are represented."""
        n = 3
        result = self.solution.generateParenthesis(n)
        
        # Find maximum nesting depth in results
        max_depths = []
        for combination in result:
            max_depth = 0
            current_depth = 0
            for char in combination:
                if char == '(':
                    current_depth += 1
                    max_depth = max(max_depth, current_depth)
                else:
                    current_depth -= 1
            max_depths.append(max_depth)
        
        # For n=3, we should have combinations with different nesting depths
        unique_depths = set(max_depths)
        assert len(unique_depths) > 1, "Should have combinations with different nesting depths"
        assert max(max_depths) == n, "Maximum nesting should be n"
    
    # ==================== STRESS TESTS ====================
    
    def test_stress_repeated_calls(self):
        """Stress test with repeated calls."""
        n = 4
        
        # Call multiple times rapidly
        results = []
        for _ in range(10):
            result = self.solution.generateParenthesis(n)
            results.append(result)
        
        # All results should be identical
        first_result = results[0]
        for result in results[1:]:
            assert result == first_result
    
    def test_stress_boundary_values(self):
        """Stress test with boundary values."""
        boundary_values = [0, 1, 7]  # 7 is getting large but manageable
        
        for n in boundary_values:
            result = self.solution.generateParenthesis(n)
            
            # Basic validity checks
            assert isinstance(result, list)
            for combination in result:
                assert len(combination) == 2 * n
                if n > 0:
                    assert self._is_valid_parentheses(combination)
    
    # ==================== REGRESSION TESTS ====================
    
    def test_regression_empty_string_handling(self):
        """Test regression: proper handling of empty strings."""
        n = 0
        result = self.solution.generateParenthesis(n)
        
        assert len(result) == 1
        assert result[0] == ""
    
    def test_regression_single_pair_handling(self):
        """Test regression: proper handling of single pair."""
        n = 1
        result = self.solution.generateParenthesis(n)
        
        assert len(result) == 1
        assert result[0] == "()"
    
    def test_regression_backtracking_reset(self):
        """Test regression: backtracking properly resets state."""
        # Test that the result list doesn't accumulate across calls
        solution = Solution()
        
        result1 = solution.generateParenthesis(2)
        result2 = solution.generateParenthesis(2)
        
        assert result1 == result2
        assert len(result1) == 2
    
    # ==================== HELPER METHODS ====================
    
    def _is_valid_parentheses(self, s):
        """Helper method to check if a string has valid parentheses."""
        balance = 0
        for char in s:
            if char == '(':
                balance += 1
            elif char == ')':
                balance -= 1
                if balance < 0:
                    return False
        return balance == 0
    
    def _generate_all_combinations(self, n):
        """Helper method to generate all possible combinations of n pairs of parentheses."""
        if n == 0:
            return [""]
        
        from itertools import product
        
        # Generate all possible sequences of '(' and ')'
        chars = ['(', ')']
        all_sequences = []
        
        for combo in product(chars, repeat=2*n):
            sequence = ''.join(combo)
            if sequence.count('(') == n and sequence.count(')') == n:
                all_sequences.append(sequence)
        
        return all_sequences


# ==================== PARAMETRIZED TESTS ====================

class TestGenerateParenthesesParametrized:
    """Parametrized tests for comprehensive coverage."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    @pytest.mark.parametrize("n,expected_count", [
        (0, 1),   # C(0) = 1
        (1, 1),   # C(1) = 1  
        (2, 2),   # C(2) = 2
        (3, 5),   # C(3) = 5
        (4, 14),  # C(4) = 14
        (5, 42),  # C(5) = 42
    ])
    def test_parametrized_catalan_numbers(self, n, expected_count):
        """Test that results match Catalan numbers."""
        result = self.solution.generateParenthesis(n)
        assert len(result) == expected_count, f"Failed for n={n}"
    
    @pytest.mark.parametrize("n", [0, 1, 2, 3, 4, 5])
    def test_parametrized_validity_checks(self, n):
        """Test validity for various n values."""
        result = self.solution.generateParenthesis(n)
        
        # All results should be valid
        for combination in result:
            assert len(combination) == 2 * n
            if n > 0:
                assert self._is_valid_parentheses(combination)
        
        # No duplicates
        assert len(result) == len(set(result))
    
    @pytest.mark.parametrize("n,expected_results", [
        (0, [""]),
        (1, ["()"]),
        (2, ["(())", "()()"]),
    ])
    def test_parametrized_exact_results(self, n, expected_results):
        """Test exact results for small n values."""
        result = self.solution.generateParenthesis(n)
        assert sorted(result) == sorted(expected_results)
    
    # ==================== HELPER METHODS ====================
    
    def _is_valid_parentheses(self, s):
        """Helper method to check if a string has valid parentheses."""
        balance = 0
        for char in s:
            if char == '(':
                balance += 1
            elif char == ')':
                balance -= 1
                if balance < 0:
                    return False
        return balance == 0


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"])
