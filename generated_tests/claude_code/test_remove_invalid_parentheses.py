"""
Comprehensive test suite for remove_invalid_parentheses.py

Tests cover:
1. Basic functionality for removing invalid parentheses
2. Edge cases and boundary conditions
3. Comprehensive parentheses validation scenarios
4. Performance considerations
5. Error handling validation
6. All code paths and branches
"""

import pytest
import time
from typing import List, Set
from leetcode_problems.remove_invalid_parentheses import Solution


class TestRemoveInvalidParenthesesBasicFunctionality:
    """Test basic functionality of removeInvalidParentheses method."""
    
    def test_empty_string(self):
        """Test with empty string."""
        solution = Solution()
        result = solution.removeInvalidParentheses("")
        assert result == [""]
    
    def test_already_valid_string(self):
        """Test with already valid parentheses string."""
        solution = Solution()
        result = solution.removeInvalidParentheses("()")
        assert result == ["()"]
        
        result = solution.removeInvalidParentheses("(())")
        assert result == ["(())"]
        
        result = solution.removeInvalidParentheses("()()")
        assert result == ["()()"]
    
    def test_string_without_parentheses(self):
        """Test with string containing no parentheses."""
        solution = Solution()
        result = solution.removeInvalidParentheses("abc")
        assert result == ["abc"]
        
        result = solution.removeInvalidParentheses("hello")
        assert result == ["hello"]
    
    def test_single_invalid_opening_parenthesis(self):
        """Test with single invalid opening parenthesis."""
        solution = Solution()
        result = solution.removeInvalidParentheses("(")
        assert result == [""]
    
    def test_single_invalid_closing_parenthesis(self):
        """Test with single invalid closing parenthesis."""
        solution = Solution()
        result = solution.removeInvalidParentheses(")")
        assert result == [""]
    
    def test_multiple_invalid_opening_parentheses(self):
        """Test with multiple invalid opening parentheses."""
        solution = Solution()
        result = solution.removeInvalidParentheses("(((")
        assert result == [""]
    
    def test_multiple_invalid_closing_parentheses(self):
        """Test with multiple invalid closing parentheses."""
        solution = Solution()
        result = solution.removeInvalidParentheses(")))")
        assert result == [""]
    
    def test_mixed_valid_invalid_simple(self):
        """Test with simple mixed valid/invalid parentheses."""
        solution = Solution()
        result = solution.removeInvalidParentheses("())")
        expected = {"()"}
        assert set(result) == expected
        
        result = solution.removeInvalidParentheses("(()")
        expected = {"()"}
        assert set(result) == expected
    
    def test_string_with_letters_and_parentheses(self):
        """Test with letters mixed with parentheses."""
        solution = Solution()
        result = solution.removeInvalidParentheses("(a))")
        expected = {"(a)"}
        assert set(result) == expected
        
        result = solution.removeInvalidParentheses("((a)")
        expected = {"(a)"}
        assert set(result) == expected
    
    def test_complex_valid_after_removal(self):
        """Test complex cases that become valid after removal."""
        solution = Solution()
        result = solution.removeInvalidParentheses("(a)())")
        expected = {"(a)()", "(a())"}
        assert set(result) == expected
    
    def test_multiple_solutions_simple(self):
        """Test cases with multiple valid solutions."""
        solution = Solution()
        result = solution.removeInvalidParentheses("(())")
        # Already valid, should return as is
        expected = {"(())"}
        assert set(result) == expected
        
        # Test case with multiple solutions
        result = solution.removeInvalidParentheses("(v)())")
        expected = {"(v)()", "(v())"}
        assert set(result) == expected


class TestRemoveInvalidParenthesesEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_all_opening_parentheses(self):
        """Test with string of all opening parentheses."""
        solution = Solution()
        result = solution.removeInvalidParentheses("((((")
        assert result == [""]
    
    def test_all_closing_parentheses(self):
        """Test with string of all closing parentheses."""
        solution = Solution()
        result = solution.removeInvalidParentheses("))))")
        assert result == [""]
    
    def test_alternating_parentheses_invalid(self):
        """Test with alternating parentheses that are invalid."""
        solution = Solution()
        result = solution.removeInvalidParentheses(")()(")
        expected = {"()"}
        assert set(result) == expected
    
    def test_nested_with_extra_closing(self):
        """Test nested parentheses with extra closing."""
        solution = Solution()
        result = solution.removeInvalidParentheses("((a)))")
        expected = {"((a))"}
        assert set(result) == expected
    
    def test_nested_with_extra_opening(self):
        """Test nested parentheses with extra opening."""
        solution = Solution()
        result = solution.removeInvalidParentheses("(((a))")
        expected = {"((a))"}
        assert set(result) == expected
    
    def test_single_character_string(self):
        """Test with single character strings."""
        solution = Solution()
        
        # Single letter
        result = solution.removeInvalidParentheses("a")
        assert result == ["a"]
        
        # Single opening parenthesis
        result = solution.removeInvalidParentheses("(")
        assert result == [""]
        
        # Single closing parenthesis
        result = solution.removeInvalidParentheses(")")
        assert result == [""]
    
    def test_two_character_combinations(self):
        """Test with two character combinations."""
        solution = Solution()
        
        # Valid pair
        result = solution.removeInvalidParentheses("()")
        assert result == ["()"]
        
        # Invalid pairs
        result = solution.removeInvalidParentheses("((")
        assert result == [""]
        
        result = solution.removeInvalidParentheses("))")
        assert result == [""]
        
        result = solution.removeInvalidParentheses(")(")
        assert result == [""]
    
    def test_long_string_with_letters(self):
        """Test with longer strings containing letters."""
        solution = Solution()
        result = solution.removeInvalidParentheses("(a)b(c)d)")
        
        # Should return multiple valid solutions
        expected_solutions = {"(a)b(c)d", "(ab(c)d)", "(a)b(cd)"}
        assert set(result) == expected_solutions
        
        # All results should be valid
        for res in result:
            assert self._is_valid_parentheses(res)
    
    def test_balanced_but_wrong_order(self):
        """Test with balanced count but wrong order."""
        solution = Solution()
        result = solution.removeInvalidParentheses(")(")
        assert result == [""]
        
        result = solution.removeInvalidParentheses(")())(((")
        # This requires removing multiple characters
        expected_results = set(result)
        # Should contain valid combinations
        assert len(expected_results) > 0
        for res in expected_results:
            assert self._is_valid_parentheses(res)
    
    @staticmethod
    def _is_valid_parentheses(s: str) -> bool:
        """Helper function to validate parentheses."""
        count = 0
        for char in s:
            if char == '(':
                count += 1
            elif char == ')':
                count -= 1
            if count < 0:
                return False
        return count == 0


class TestParenthesesValidationLogic:
    """Test the internal parentheses validation logic."""
    
    def test_valid_parentheses_patterns(self):
        """Test various valid parentheses patterns."""
        solution = Solution()
        
        valid_cases = [
            "",
            "()",
            "(())",
            "()()",
            "((()))",
            "(()())",
            "()()())",
        ]
        
        for case in valid_cases[:-1]:  # Exclude the last invalid one
            result = solution.removeInvalidParentheses(case)
            assert case in result
    
    def test_minimum_removals_principle(self):
        """Test that minimum number of characters are removed."""
        solution = Solution()
        
        # Test case where only one character needs to be removed
        original = "())"
        result = solution.removeInvalidParentheses(original)
        expected_length = len(original) - 1
        
        for res in result:
            assert len(res) == expected_length
            assert self._is_valid_parentheses(res)
    
    def test_all_results_have_same_length(self):
        """Test that all results have the same length (minimum removal)."""
        solution = Solution()
        
        test_cases = [
            "())",
            "(()",
            "()())",
            "(())",
        ]
        
        for test_case in test_cases:
            result = solution.removeInvalidParentheses(test_case)
            if len(result) > 1:
                lengths = [len(res) for res in result]
                assert len(set(lengths)) == 1  # All should have same length
    
    def test_all_results_are_valid(self):
        """Test that all returned results are valid parentheses strings."""
        solution = Solution()
        
        test_cases = [
            "())",
            "(()",
            "(())",
            "()())",
            "(a)())",
            "((a))",
        ]
        
        for test_case in test_cases:
            result = solution.removeInvalidParentheses(test_case)
            for res in result:
                assert self._is_valid_parentheses(res), f"Result '{res}' is not valid"
    
    def test_no_duplicates_in_results(self):
        """Test that results contain no duplicates."""
        solution = Solution()
        
        test_cases = [
            "())",
            "(()",
            "(())",
            "()())",
        ]
        
        for test_case in test_cases:
            result = solution.removeInvalidParentheses(test_case)
            assert len(result) == len(set(result)), f"Duplicates found in result for '{test_case}'"
    
    @staticmethod
    def _is_valid_parentheses(s: str) -> bool:
        """Helper function to validate parentheses."""
        count = 0
        for char in s:
            if char == '(':
                count += 1
            elif char == ')':
                count -= 1
            if count < 0:
                return False
        return count == 0


class TestCodePathCoverage:
    """Test specific code paths and branch coverage."""
    
    def test_empty_string_early_return(self):
        """Test early return path for empty string."""
        solution = Solution()
        result = solution.removeInvalidParentheses("")
        assert result == [""]
    
    def test_isValid_function_paths(self):
        """Test all paths in the isValid nested function."""
        solution = Solution()
        
        # Test path where count goes negative
        result = solution.removeInvalidParentheses(")")
        assert result == [""]
        
        # Test path where count ends positive
        result = solution.removeInvalidParentheses("(")
        assert result == [""]
        
        # Test path where count ends zero
        result = solution.removeInvalidParentheses("()")
        assert result == ["()"]
    
    def test_queue_processing_paths(self):
        """Test different queue processing paths."""
        solution = Solution()
        
        # Test path where valid string is found immediately
        result = solution.removeInvalidParentheses("()")
        assert result == ["()"]
        
        # Test path where level flag prevents further processing
        result = solution.removeInvalidParentheses("())")
        # After finding valid result, should not process more
        expected = {"()"}
        assert set(result) == expected
    
    def test_character_iteration_paths(self):
        """Test character iteration and filtering paths."""
        solution = Solution()
        
        # Test string with non-parentheses characters
        result = solution.removeInvalidParentheses("a(b)c")
        assert result == ["a(b)c"]
        
        # Test string with mixed characters and parentheses
        result = solution.removeInvalidParentheses("a())")
        expected = {"a()"}
        assert set(result) == expected
    
    def test_visited_set_functionality(self):
        """Test that visited set prevents duplicate processing."""
        solution = Solution()
        
        # Test case that could generate duplicates
        result = solution.removeInvalidParentheses("(())")
        # Should only return unique results
        assert len(result) == len(set(result))
    
    def test_partition_string_creation(self):
        """Test string partitioning logic."""
        solution = Solution()
        
        # Test removal from different positions
        result = solution.removeInvalidParentheses("())")
        # Should remove the last parenthesis
        expected = {"()"}
        assert set(result) == expected
    
    def test_level_flag_behavior(self):
        """Test the level flag behavior in BFS."""
        solution = Solution()
        
        # Test case where level flag should be set
        result = solution.removeInvalidParentheses("()")
        assert "()" in result
        
        # Test case requiring multiple levels
        result = solution.removeInvalidParentheses("((()))")
        assert "((()))" in result  # Already valid


class TestPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def test_performance_short_strings(self):
        """Test performance with short strings."""
        solution = Solution()
        
        test_cases = ["()", "())", "(()", "(())", "()()"]
        
        start_time = time.time()
        for case in test_cases:
            result = solution.removeInvalidParentheses(case)
            assert len(result) > 0
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 0.1  # Should be very fast
    
    def test_performance_medium_strings(self):
        """Test performance with medium-length strings."""
        solution = Solution()
        
        # Create medium-length test cases
        test_string = "(" * 10 + ")" * 8  # Some invalid
        
        start_time = time.time()
        result = solution.removeInvalidParentheses(test_string)
        elapsed_time = time.time() - start_time
        
        assert len(result) > 0
        assert elapsed_time < 1.0  # Should be reasonable
    
    def test_worst_case_complexity(self):
        """Test worst-case complexity scenarios."""
        solution = Solution()
        
        # Worst case: many possible combinations
        test_string = "((()))"  # Already valid - should be fast
        
        start_time = time.time()
        result = solution.removeInvalidParentheses(test_string)
        elapsed_time = time.time() - start_time
        
        assert result == ["((()))"]
        assert elapsed_time < 0.1
    
    def test_memory_usage_with_large_inputs(self):
        """Test memory usage with relatively large inputs."""
        solution = Solution()
        
        # Test with string that has many possibilities
        test_string = "()()()"
        
        result = solution.removeInvalidParentheses(test_string)
        
        # Should not cause memory issues
        assert len(result) > 0
        for res in result:
            assert self._is_valid_parentheses(res)
    
    def test_bfs_level_efficiency(self):
        """Test that BFS level processing is efficient."""
        solution = Solution()
        
        # Test case that should terminate early due to level flag
        test_string = "()abc"
        
        start_time = time.time()
        result = solution.removeInvalidParentheses(test_string)
        elapsed_time = time.time() - start_time
        
        assert result == ["()abc"]
        assert elapsed_time < 0.01  # Should terminate quickly
    
    @staticmethod
    def _is_valid_parentheses(s: str) -> bool:
        """Helper function to validate parentheses."""
        count = 0
        for char in s:
            if char == '(':
                count += 1
            elif char == ')':
                count -= 1
            if count < 0:
                return False
        return count == 0


class TestErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def test_none_input(self):
        """Test behavior with None input."""
        solution = Solution()
        
        try:
            result = solution.removeInvalidParentheses(None)
            # If it doesn't crash, check behavior
            assert result == [""]  # Empty string behavior
        except (TypeError, AttributeError):
            # Expected for None input
            pass
    
    def test_non_string_input(self):
        """Test behavior with non-string inputs."""
        solution = Solution()
        
        try:
            result = solution.removeInvalidParentheses(123)
        except (TypeError, AttributeError):
            # Expected for non-string input
            pass
        
        try:
            result = solution.removeInvalidParentheses(['(', ')'])
        except (TypeError, AttributeError):
            pass
    
    def test_unicode_characters(self):
        """Test with Unicode characters."""
        solution = Solution()
        
        # Test with Unicode letters
        result = solution.removeInvalidParentheses("(α)β")
        assert result == ["(α)β"]
        
        # Test with Unicode and invalid parentheses
        result = solution.removeInvalidParentheses("(α)β)")
        expected = {"(α)β", "(αβ)"}
        assert set(result) == expected
    
    def test_special_characters(self):
        """Test with special characters."""
        solution = Solution()
        
        # Test with numbers
        result = solution.removeInvalidParentheses("(123)")
        assert result == ["(123)"]
        
        # Test with symbols
        result = solution.removeInvalidParentheses("(@#$)")
        assert result == ["(@#$)"]
    
    def test_whitespace_characters(self):
        """Test with whitespace characters."""
        solution = Solution()
        
        # Test with spaces
        result = solution.removeInvalidParentheses("( )")
        assert result == ["( )"]
        
        # Test with tabs and newlines
        result = solution.removeInvalidParentheses("(\t\n)")
        assert result == ["(\t\n)"]
    
    def test_very_long_strings(self):
        """Test with very long strings (within reason)."""
        solution = Solution()
        
        # Test with long valid string
        long_valid = "(" + "a" * 100 + ")"
        result = solution.removeInvalidParentheses(long_valid)
        assert result == [long_valid]
        
        # Test with long invalid string
        long_invalid = "(" + "a" * 50 + "))"
        result = solution.removeInvalidParentheses(long_invalid)
        expected_result = "(" + "a" * 50 + ")"
        assert expected_result in result
    
    def test_only_parentheses_strings(self):
        """Test with strings containing only parentheses."""
        solution = Solution()
        
        # All valid
        result = solution.removeInvalidParentheses("()()()")
        assert result == ["()()()"]
        
        # All invalid opening
        result = solution.removeInvalidParentheses("((((")
        assert result == [""]
        
        # All invalid closing
        result = solution.removeInvalidParentheses("))))")
        assert result == [""]
        
        # Mixed invalid
        result = solution.removeInvalidParentheses("(((())))")
        assert result == ["(((())))"]


class TestComplexScenarios:
    """Test complex scenarios and edge combinations."""
    
    def test_multiple_nested_levels(self):
        """Test with multiple levels of nesting."""
        solution = Solution()
        
        result = solution.removeInvalidParentheses("((()))")
        assert result == ["((()))"]
        
        result = solution.removeInvalidParentheses("(((()))")
        expected = {"((()))"}
        assert set(result) == expected
    
    def test_interleaved_letters_and_parentheses(self):
        """Test with letters interleaved with parentheses."""
        solution = Solution()
        
        result = solution.removeInvalidParentheses("(a(b)c)")
        assert result == ["(a(b)c)"]
        
        result = solution.removeInvalidParentheses("(a(b)c))")
        expected = {"(a(b)c)", "(a(bc))"}
        assert set(result) == expected
    
    def test_consecutive_invalid_parentheses(self):
        """Test with consecutive invalid parentheses."""
        solution = Solution()
        
        result = solution.removeInvalidParentheses("()))")
        expected = {"()"}
        assert set(result) == expected
        
        result = solution.removeInvalidParentheses("((((")
        assert result == [""]
    
    def test_alternating_valid_invalid_sections(self):
        """Test with alternating valid and invalid sections."""
        solution = Solution()
        
        result = solution.removeInvalidParentheses("()()")
        assert result == ["()()"]
        
        result = solution.removeInvalidParentheses("()())")
        expected = {"(())", "()()"}
        assert set(result) == expected
    
    def test_complex_mixed_scenarios(self):
        """Test complex scenarios with mixed patterns."""
        solution = Solution()
        
        # Complex case with letters and multiple issues
        result = solution.removeInvalidParentheses("((a)b(c))")
        assert result == ["((a)b(c))"]
        
        # Complex invalid case
        result = solution.removeInvalidParentheses("((a)b(c)))")
        expected = {"((a)b(c))", "((ab(c)))"}
        assert set(result) == expected
    
    def test_edge_combinations(self):
        """Test edge combinations of different scenarios."""
        solution = Solution()
        
        test_cases = [
            ("", [""]),
            ("abc", ["abc"]),
            ("(", [""]),
            (")", [""]),
            ("()", ["()"]),
            ("())", ["()"]),
            ("(()", ["()"]),
            (")(", [""]),
        ]
        
        for input_str, expected in test_cases:
            result = solution.removeInvalidParentheses(input_str)
            if len(expected) == 1:
                assert expected[0] in result
            else:
                assert set(result) == set(expected)


class TestRegressionScenarios:
    """Test regression scenarios and specific edge cases."""
    
    def test_single_parenthesis_scenarios(self):
        """Test all single parenthesis scenarios."""
        solution = Solution()
        
        # Single opening
        assert solution.removeInvalidParentheses("(") == [""]
        
        # Single closing
        assert solution.removeInvalidParentheses(")") == [""]
    
    def test_balanced_count_wrong_order(self):
        """Test balanced count but wrong order scenarios."""
        solution = Solution()
        
        # Simple wrong order
        result = solution.removeInvalidParentheses(")(")
        assert result == [""]
        
        # Complex wrong order
        result = solution.removeInvalidParentheses(")()(")
        expected = {"()"}
        assert set(result) == expected
    
    def test_minimum_removal_validation(self):
        """Test that minimum removals are performed."""
        solution = Solution()
        
        test_cases = [
            ("())", 1),  # Remove 1 character
            ("(()", 1),  # Remove 1 character
            ("))))", 4),  # Remove all 4 characters
            ("(((", 3),  # Remove all 3 characters
        ]
        
        for input_str, expected_removals in test_cases:
            result = solution.removeInvalidParentheses(input_str)
            expected_length = len(input_str) - expected_removals
            
            for res in result:
                assert len(res) == expected_length
    
    def test_result_uniqueness(self):
        """Test that all results are unique."""
        solution = Solution()
        
        test_cases = [
            "())",
            "(()",
            "(())",
            "()())",
            "(a)())",
        ]
        
        for test_case in test_cases:
            result = solution.removeInvalidParentheses(test_case)
            assert len(result) == len(set(result))
    
    def test_bfs_correctness(self):
        """Test that BFS finds minimum removals correctly."""
        solution = Solution()
        
        # BFS should find shortest path (minimum removals)
        result = solution.removeInvalidParentheses("((()))")
        assert "((()))" in result  # Already valid, no removal needed
        
        result = solution.removeInvalidParentheses("(((())))")
        # Should find minimum removal solutions
        for res in result:
            assert self._is_valid_parentheses(res)
    
    @staticmethod
    def _is_valid_parentheses(s: str) -> bool:
        """Helper function to validate parentheses."""
        count = 0
        for char in s:
            if char == '(':
                count += 1
            elif char == ')':
                count -= 1
            if count < 0:
                return False
        return count == 0