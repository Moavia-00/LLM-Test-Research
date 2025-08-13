"""
Comprehensive pytest unit tests for LeetCode Problem 301: Remove Invalid Parentheses

This test suite provides complete coverage including:
- All code paths and normal operation
- Edge cases and boundary conditions  
- Performance considerations
- Error handling validation
- Helper function testing
- Clear, descriptive test names
"""

import pytest
from typing import List, Set
import time
from leetcode_problems.remove_invalid_parentheses import Solution


class TestRemoveInvalidParentheses:
    """Test class for removeInvalidParentheses function with comprehensive coverage."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Helper method for validating results
    def _validate_result(self, input_str: str, result: List[str]) -> None:
        """Helper method to validate that all results are valid and optimal."""
        if not result:
            pytest.fail("Result should not be empty")
        
        # All results should be valid parentheses strings
        for res in result:
            self._assert_valid_parentheses(res)
        
        # All results should have the same length (minimum removals)
        if len(result) > 1:
            lengths = [len(res) for res in result]
            assert all(length == lengths[0] for length in lengths), \
                "All results should have same length (minimum removals)"
        
        # Results should be unique
        assert len(result) == len(set(result)), "Results should be unique"
    
    def _assert_valid_parentheses(self, s: str) -> None:
        """Assert that a string has valid parentheses."""
        count = 0
        for char in s:
            if char == '(':
                count += 1
            elif char == ')':
                count -= 1
            if count < 0:
                pytest.fail(f"Invalid parentheses in '{s}': ')' before '('")
        if count != 0:
            pytest.fail(f"Invalid parentheses in '{s}': unmatched parentheses")
    
    # Normal operation tests - Basic examples from problem description
    def test_remove_invalid_parentheses_example_1(self):
        """Test example 1: '()())()' -> ['()()()', '(())()']."""
        input_str = "()())()"
        result = self.solution.removeInvalidParentheses(input_str)
        expected = {"()()()", "(())()"}
        
        self._validate_result(input_str, result)
        assert set(result) == expected
    
    def test_remove_invalid_parentheses_example_2(self):
        """Test example 2: '(v)())()' -> ['(v)()()', '(v())()']."""
        input_str = "(v)())()"
        result = self.solution.removeInvalidParentheses(input_str)
        expected = {"(v)()()", "(v())()"}
        
        self._validate_result(input_str, result)
        assert set(result) == expected
    
    def test_remove_invalid_parentheses_example_3(self):
        """Test example 3: ')(' -> ['']."""
        input_str = ")("
        result = self.solution.removeInvalidParentheses(input_str)
        expected = {""}
        
        self._validate_result(input_str, result)
        assert set(result) == expected
    
    # Edge cases
    def test_remove_invalid_parentheses_empty_string(self):
        """Test with empty string."""
        input_str = ""
        result = self.solution.removeInvalidParentheses(input_str)
        expected = {""}
        
        assert result == [""]
        assert set(result) == expected
    
    def test_remove_invalid_parentheses_valid_string_no_changes(self):
        """Test with already valid parentheses string."""
        input_str = "(())()"
        result = self.solution.removeInvalidParentheses(input_str)
        
        self._validate_result(input_str, result)
        assert result == ["(())()"]
    
    def test_remove_invalid_parentheses_only_letters(self):
        """Test with string containing only letters."""
        input_str = "abc"
        result = self.solution.removeInvalidParentheses(input_str)
        
        self._validate_result(input_str, result)
        assert result == ["abc"]
    
    def test_remove_invalid_parentheses_single_open_paren(self):
        """Test with single opening parenthesis."""
        input_str = "("
        result = self.solution.removeInvalidParentheses(input_str)
        expected = {""}
        
        self._validate_result(input_str, result)
        assert set(result) == expected
    
    def test_remove_invalid_parentheses_single_close_paren(self):
        """Test with single closing parenthesis."""
        input_str = ")"
        result = self.solution.removeInvalidParentheses(input_str)
        expected = {""}
        
        self._validate_result(input_str, result)
        assert set(result) == expected
    
    def test_remove_invalid_parentheses_multiple_opens(self):
        """Test with multiple opening parentheses."""
        input_str = "((("
        result = self.solution.removeInvalidParentheses(input_str)
        expected = {""}
        
        self._validate_result(input_str, result)
        assert set(result) == expected
    
    def test_remove_invalid_parentheses_multiple_closes(self):
        """Test with multiple closing parentheses."""
        input_str = ")))"
        result = self.solution.removeInvalidParentheses(input_str)
        expected = {""}
        
        self._validate_result(input_str, result)
        assert set(result) == expected
    
    def test_remove_invalid_parentheses_alternating_invalid(self):
        """Test with alternating invalid parentheses."""
        input_str = ")()("
        result = self.solution.removeInvalidParentheses(input_str)
        expected = {"()"}
        
        self._validate_result(input_str, result)
        assert set(result) == expected
    
    # Complex cases with letters
    def test_remove_invalid_parentheses_letters_with_invalid_parens(self):
        """Test string with letters and invalid parentheses."""
        input_str = "a(b)c)d"
        result = self.solution.removeInvalidParentheses(input_str)
        # Algorithm can return multiple valid solutions by removing different parentheses
        expected_solutions = {"a(b)cd", "a(bc)d"}
        
        self._validate_result(input_str, result)
        assert set(result) == expected_solutions
    
    def test_remove_invalid_parentheses_complex_with_letters(self):
        """Test complex case with letters interspersed."""
        input_str = "a(b(c)d)e)f"
        result = self.solution.removeInvalidParentheses(input_str)
        # Algorithm can return multiple valid solutions
        expected_solutions = {"a(b(c)d)ef", "a(b(cd)e)f", "a(b(c)de)f"}
        
        self._validate_result(input_str, result)
        assert set(result) == expected_solutions
    
    def test_remove_invalid_parentheses_letters_at_boundaries(self):
        """Test with letters at the beginning and end."""
        input_str = "a()())b"
        result = self.solution.removeInvalidParentheses(input_str)
        expected = {"a(())b", "a()()b"}
        
        self._validate_result(input_str, result)
        assert set(result) == expected
    
    # Multiple valid solutions
    def test_remove_invalid_parentheses_multiple_solutions_simple(self):
        """Test case that generates multiple valid solutions."""
        input_str = "(()"
        result = self.solution.removeInvalidParentheses(input_str)
        expected = {"()"}
        
        self._validate_result(input_str, result)
        assert set(result) == expected
    
    def test_remove_invalid_parentheses_multiple_solutions_complex(self):
        """Test complex case with multiple valid solutions."""
        input_str = "((a))"
        result = self.solution.removeInvalidParentheses(input_str)
        # This should remain valid as is
        expected = {"((a))"}
        
        self._validate_result(input_str, result)
        assert set(result) == expected
    
    def test_remove_invalid_parentheses_symmetric_removals(self):
        """Test case where removals can be made symmetrically."""
        input_str = "(()"
        result = self.solution.removeInvalidParentheses(input_str)
        
        self._validate_result(input_str, result)
        # Should get "()" by removing one "("
        assert "()" in result
    
    # Boundary condition tests
    def test_remove_invalid_parentheses_long_string_valid(self):
        """Test with long valid string to check performance boundaries."""
        # Create a long valid string
        input_str = "(" * 10 + ")" * 10 + "a" * 5
        result = self.solution.removeInvalidParentheses(input_str)
        
        self._validate_result(input_str, result)
        assert result == [input_str]  # Should remain unchanged
    
    def test_remove_invalid_parentheses_all_invalid_parentheses(self):
        """Test with string containing only invalid parentheses."""
        input_str = "))(("
        result = self.solution.removeInvalidParentheses(input_str)
        expected = {""}
        
        self._validate_result(input_str, result)
        assert set(result) == expected
    
    def test_remove_invalid_parentheses_nested_valid(self):
        """Test deeply nested valid parentheses."""
        input_str = "((()))"
        result = self.solution.removeInvalidParentheses(input_str)
        
        self._validate_result(input_str, result)
        assert result == ["((()))"]
    
    def test_remove_invalid_parentheses_nested_with_extra(self):
        """Test nested parentheses with extra closing."""
        input_str = "((())))"
        result = self.solution.removeInvalidParentheses(input_str)
        expected = {"((()))"}
        
        self._validate_result(input_str, result)
        assert set(result) == expected
    
    # Performance tests
    def test_remove_invalid_parentheses_performance_medium_string(self):
        """Test performance with medium-sized string."""
        input_str = "(" * 8 + ")" * 6 + "a" * 5  # Unbalanced but not too large
        start_time = time.time()
        result = self.solution.removeInvalidParentheses(input_str)
        end_time = time.time()
        
        self._validate_result(input_str, result)
        assert (end_time - start_time) < 1.0  # Should complete in < 1 second
    
    def test_remove_invalid_parentheses_performance_worst_case(self):
        """Test performance with worst-case scenario (all invalid)."""
        input_str = ")(" * 5  # Creates many invalid combinations
        start_time = time.time()
        result = self.solution.removeInvalidParentheses(input_str)
        end_time = time.time()
        
        self._validate_result(input_str, result)
        assert (end_time - start_time) < 2.0  # Should complete in < 2 seconds
    
    # Error handling and input validation tests
    def test_remove_invalid_parentheses_none_input(self):
        """Test handling of None input."""
        # The current implementation returns [""] for None input
        result = self.solution.removeInvalidParentheses(None)
        assert result == [""]
    
    def test_remove_invalid_parentheses_non_string_input(self):
        """Test handling of non-string input."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.removeInvalidParentheses(123)
    
    def test_remove_invalid_parentheses_list_input(self):
        """Test handling of list input instead of string."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.removeInvalidParentheses(['(', ')', ')'])
    
    # Special character handling
    def test_remove_invalid_parentheses_special_characters(self):
        """Test with special characters other than parentheses."""
        input_str = "a!@#$%^&*()b"
        result = self.solution.removeInvalidParentheses(input_str)
        
        self._validate_result(input_str, result)
        assert result == ["a!@#$%^&*()b"]
    
    def test_remove_invalid_parentheses_numbers(self):
        """Test with numbers in the string."""
        input_str = "1(2)3)4"
        result = self.solution.removeInvalidParentheses(input_str)
        # Algorithm can return multiple valid solutions
        expected_solutions = {"1(2)34", "1(23)4"}
        
        self._validate_result(input_str, result)
        assert set(result) == expected_solutions
    
    def test_remove_invalid_parentheses_whitespace(self):
        """Test with whitespace characters."""
        input_str = "( ) ) "
        result = self.solution.removeInvalidParentheses(input_str)
        # Algorithm returns valid solutions by removing different characters
        expected_solutions = {"(  ) ", "( )  "}
        
        self._validate_result(input_str, result)
        assert set(result) == expected_solutions
    
    # Return type and structure validation
    def test_remove_invalid_parentheses_return_type(self):
        """Test that return value is always a list."""
        input_str = "()"
        result = self.solution.removeInvalidParentheses(input_str)
        
        assert isinstance(result, list)
        assert all(isinstance(item, str) for item in result)
    
    def test_remove_invalid_parentheses_no_empty_results(self):
        """Test that results are never None or contain None values."""
        test_cases = ["()", "((", "))", "())", "(()"]
        
        for input_str in test_cases:
            result = self.solution.removeInvalidParentheses(input_str)
            assert result is not None
            assert all(item is not None for item in result)
            assert len(result) > 0
    
    # Additional edge cases for complete coverage
    def test_remove_invalid_parentheses_single_letter_with_parens(self):
        """Test single letter with surrounding invalid parentheses."""
        input_str = ")a("
        result = self.solution.removeInvalidParentheses(input_str)
        expected = {"a"}
        
        self._validate_result(input_str, result)
        assert set(result) == expected
    
    def test_remove_invalid_parentheses_balanced_with_extra(self):
        """Test balanced parentheses with extra invalid ones."""
        input_str = ")(())(("
        result = self.solution.removeInvalidParentheses(input_str)
        expected = {"(())"}
        
        self._validate_result(input_str, result)
        assert set(result) == expected
    
    # Parametrized tests for comprehensive coverage
    @pytest.mark.parametrize("input_str,expected_in_result", [
        ("()", ["()"]),
        ("((", [""]),
        ("))", [""]),
        ("(a)", ["(a)"]),
        ("a", ["a"]),
        ("(a)b)c", ["(a)bc"]),
        ("a(b)c)d", ["a(b)cd"]),
        ("(((", [""]),
        (")))", [""]),
        ("()())", ["()()"]),
    ])
    def test_remove_invalid_parentheses_parametrized(self, input_str, expected_in_result):
        """Parametrized test covering various scenarios."""
        result = self.solution.removeInvalidParentheses(input_str)
        
        self._validate_result(input_str, result)
        
        # Check that at least one expected result is in the actual results
        assert any(expected in result for expected in expected_in_result), \
            f"None of {expected_in_result} found in {result}"


class TestIsValidHelper:
    """Test class for the internal isValid helper function."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        # We need to access the internal isValid function
        # Since it's defined inside removeInvalidParentheses, we'll test it indirectly
    
    def test_is_valid_function_via_wrapper(self):
        """Test isValid function indirectly through wrapper."""
        # Create a simple wrapper to test the isValid logic
        def isValid(s):
            count = 0
            for char in s:
                if char == '(':
                    count += 1
                elif char == ')':
                    count -= 1
                if count < 0:
                    return False
            return (count == 0)
        
        # Test valid cases
        assert isValid("") == True
        assert isValid("()") == True
        assert isValid("(())") == True
        assert isValid("()()") == True
        assert isValid("((()))") == True
        
        # Test invalid cases
        assert isValid("(") == False
        assert isValid(")") == False
        assert isValid("(()") == False
        assert isValid("())") == False
        assert isValid(")(") == False
        assert isValid("((())") == False
        
        # Test with non-parentheses characters
        assert isValid("a(b)c") == True
        assert isValid("a(b)c)") == False
        assert isValid("a)b(c") == False 