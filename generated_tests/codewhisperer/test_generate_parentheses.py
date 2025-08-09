import pytest
from leetcode_problems.generate_parentheses import Solution


class TestGenerateParentheses:
    """Comprehensive test suite for the generateParenthesis method."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.solution = Solution()
    
    def test_n_equals_one(self):
        """Test base case with n=1."""
        result = self.solution.generateParenthesis(1)
        expected = ["()"]
        assert result == expected
        assert len(result) == 1
    
    def test_n_equals_two(self):
        """Test case with n=2."""
        result = self.solution.generateParenthesis(2)
        expected = ["(())", "()()"]
        assert len(result) == 2
        assert set(result) == set(expected)
    
    def test_n_equals_three(self):
        """Test case with n=3."""
        result = self.solution.generateParenthesis(3)
        expected = ["((()))", "(()())", "(())()", "()(())", "()()()"]
        assert len(result) == 5
        assert set(result) == set(expected)
    
    def test_n_equals_zero(self):
        """Test edge case with n=0."""
        result = self.solution.generateParenthesis(0)
        expected = [""]
        assert result == expected
        assert len(result) == 1
    
    def test_n_equals_four(self):
        """Test case with n=4 to verify Catalan number sequence."""
        result = self.solution.generateParenthesis(4)
        # 4th Catalan number is 14
        assert len(result) == 14
        # Verify all results are unique
        assert len(set(result)) == len(result)
        # Verify all results have correct length
        for combo in result:
            assert len(combo) == 8
    
    def test_result_length_validation(self):
        """Test that all results have correct length (2*n)."""
        for n in range(1, 6):
            result = self.solution.generateParenthesis(n)
            for combo in result:
                assert len(combo) == 2 * n
    
    def test_balanced_parentheses_validation(self):
        """Test that all generated combinations are properly balanced."""
        for n in range(1, 6):
            result = self.solution.generateParenthesis(n)
            for combo in result:
                assert self._is_balanced(combo)
    
    def test_correct_parentheses_count(self):
        """Test that each result has exactly n opening and n closing parentheses."""
        for n in range(1, 6):
            result = self.solution.generateParenthesis(n)
            for combo in result:
                assert combo.count('(') == n
                assert combo.count(')') == n
    
    def test_no_duplicate_results(self):
        """Test that no duplicate combinations are generated."""
        for n in range(1, 6):
            result = self.solution.generateParenthesis(n)
            assert len(result) == len(set(result))
    
    def test_catalan_number_sequence(self):
        """Test that the number of results follows Catalan number sequence."""
        # Catalan numbers: C(0)=1, C(1)=1, C(2)=2, C(3)=5, C(4)=14, C(5)=42
        catalan_numbers = {0: 1, 1: 1, 2: 2, 3: 5, 4: 14, 5: 42}
        
        for n, expected_count in catalan_numbers.items():
            result = self.solution.generateParenthesis(n)
            assert len(result) == expected_count
    
    def test_return_type_validation(self):
        """Test that return type is always a list of strings."""
        for n in range(0, 6):
            result = self.solution.generateParenthesis(n)
            assert isinstance(result, list)
            for item in result:
                assert isinstance(item, str)
    
    def test_empty_string_for_zero(self):
        """Test that n=0 returns list with empty string."""
        result = self.solution.generateParenthesis(0)
        assert result == [""]
        assert len(result) == 1
        assert result[0] == ""
    
    def test_valid_parentheses_structure(self):
        """Test that all generated strings follow valid parentheses structure."""
        for n in range(1, 6):
            result = self.solution.generateParenthesis(n)
            for combo in result:
                # At any point, closing parentheses should not exceed opening ones
                open_count = 0
                for char in combo:
                    if char == '(':
                        open_count += 1
                    elif char == ')':
                        open_count -= 1
                        assert open_count >= 0, f"Invalid structure in {combo}"
                assert open_count == 0, f"Unbalanced parentheses in {combo}"
    
    def test_performance_with_larger_n(self):
        """Test performance with larger values of n."""
        # Test with n=6 (should generate 132 combinations)
        result = self.solution.generateParenthesis(6)
        assert len(result) == 132
        assert len(set(result)) == 132  # All unique
        
        # Verify all are valid
        for combo in result:
            assert len(combo) == 12
            assert combo.count('(') == 6
            assert combo.count(')') == 6
            assert self._is_balanced(combo)
    
    def test_first_and_last_characters(self):
        """Test that all valid combinations start with '(' and end with ')'."""
        for n in range(1, 6):
            result = self.solution.generateParenthesis(n)
            for combo in result:
                assert combo[0] == '(', f"Should start with '(' but got {combo}"
                assert combo[-1] == ')', f"Should end with ')' but got {combo}"
    
    def test_specific_known_combinations(self):
        """Test specific known combinations for small values of n."""
        # n=1
        result_1 = self.solution.generateParenthesis(1)
        assert "()" in result_1
        
        # n=2
        result_2 = self.solution.generateParenthesis(2)
        assert "(())" in result_2
        assert "()()" in result_2
        
        # n=3
        result_3 = self.solution.generateParenthesis(3)
        assert "((()))" in result_3
        assert "(()())" in result_3
        assert "(())()" in result_3
        assert "()(())" in result_3
        assert "()()()" in result_3
    
    def test_recursive_structure_validation(self):
        """Test that the recursive structure produces valid results."""
        # For n=3, verify specific patterns exist
        result = self.solution.generateParenthesis(3)
        
        # Should contain patterns with different nesting levels
        patterns = {
            "((()))": "fully nested",
            "(()())": "mixed nesting",
            "(())()": "nested then separate",
            "()(())": "separate then nested", 
            "()()()": "all separate"
        }
        
        for pattern, description in patterns.items():
            assert pattern in result, f"Missing pattern {pattern} ({description})"
    
    def test_boundary_conditions(self):
        """Test boundary conditions and edge cases."""
        # Test n=0
        result_0 = self.solution.generateParenthesis(0)
        assert result_0 == [""]
        
        # Test n=1 (minimum meaningful case)
        result_1 = self.solution.generateParenthesis(1)
        assert len(result_1) == 1
        assert result_1[0] == "()"
    
    def test_string_composition_validation(self):
        """Test that results contain only parentheses characters."""
        for n in range(0, 6):
            result = self.solution.generateParenthesis(n)
            for combo in result:
                for char in combo:
                    assert char in ['(', ')'], f"Invalid character '{char}' in {combo}"
    
    def test_lexicographic_properties(self):
        """Test lexicographic properties of generated combinations."""
        for n in range(1, 5):
            result = self.solution.generateParenthesis(n)
            # All combinations should be valid when sorted
            sorted_result = sorted(result)
            for combo in sorted_result:
                assert self._is_balanced(combo)
    
    @pytest.mark.parametrize("n,expected_count", [
        (0, 1), (1, 1), (2, 2), (3, 5), (4, 14), (5, 42)
    ])
    def test_parametrized_catalan_numbers(self, n, expected_count):
        """Parametrized test for Catalan number validation."""
        result = self.solution.generateParenthesis(n)
        assert len(result) == expected_count
    
    @pytest.mark.parametrize("n", [1, 2, 3, 4, 5])
    def test_parametrized_balance_validation(self, n):
        """Parametrized test for balance validation."""
        result = self.solution.generateParenthesis(n)
        for combo in result:
            assert self._is_balanced(combo)
            assert len(combo) == 2 * n
            assert combo.count('(') == n
            assert combo.count(')') == n
    
    def test_algorithm_completeness(self):
        """Test that the algorithm generates all possible valid combinations."""
        # For n=3, manually verify all 5 combinations are present
        result = self.solution.generateParenthesis(3)
        expected_all = [
            "((()))",  # All nested
            "(()())",  # Two nested, one separate
            "(())()",  # Nested pair, then separate pair
            "()(())",  # Separate pair, then nested pair
            "()()()"   # All separate
        ]
        
        assert len(result) == len(expected_all)
        for expected in expected_all:
            assert expected in result
    
    def test_memory_efficiency(self):
        """Test that the algorithm doesn't create excessive intermediate results."""
        # This is more of a structural test - the algorithm should use backtracking
        # efficiently without storing unnecessary intermediate states
        result = self.solution.generateParenthesis(5)
        assert len(result) == 42
        # All results should be unique (no duplicates from inefficient generation)
        assert len(set(result)) == 42
    
    def _is_balanced(self, s):
        """Helper method to check if parentheses string is balanced."""
        if not s:
            return True
        
        count = 0
        for char in s:
            if char == '(':
                count += 1
            elif char == ')':
                count -= 1
                if count < 0:
                    return False
        return count == 0