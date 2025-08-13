import pytest
import time
from typing import List, Set
from leetcode_problems.remove_invalid_parentheses import Solution


class TestRemoveInvalidParentheses:
    """Comprehensive test suite for LeetCode Problem 301: Remove Invalid Parentheses"""
    
    def setup_method(self):
        """Setup method to initialize Solution instance for each test"""
        self.solution = Solution()
    
    def _validate_results(self, results: List[str], original: str) -> None:
        """Helper method to validate that all results are valid parentheses strings"""
        for result in results:
            assert self._is_valid_parentheses(result), f"Result '{result}' has invalid parentheses"
            assert self._contains_only_valid_chars(result, original), f"Result '{result}' contains invalid characters"
    
    def _is_valid_parentheses(self, s: str) -> bool:
        """Helper method to check if a string has valid parentheses"""
        count = 0
        for char in s:
            if char == '(':
                count += 1
            elif char == ')':
                count -= 1
            if count < 0:
                return False
        return count == 0
    
    def _contains_only_valid_chars(self, result: str, original: str) -> bool:
        """Helper method to verify result only contains characters from original"""
        from collections import Counter
        result_count = Counter(result)
        original_count = Counter(original)
        
        for char, count in result_count.items():
            if count > original_count.get(char, 0):
                return False
        return True
    
    def _get_min_removals_needed(self, s: str) -> int:
        """Helper method to calculate minimum number of removals needed"""
        open_count = 0
        close_needed = 0
        
        for char in s:
            if char == '(':
                open_count += 1
            elif char == ')':
                if open_count > 0:
                    open_count -= 1
                else:
                    close_needed += 1
        
        return open_count + close_needed
    
    # ==================== BASIC FUNCTIONALITY TESTS ====================
    
    def test_empty_string(self):
        """Test removeInvalidParentheses with empty string"""
        result = self.solution.removeInvalidParentheses("")
        assert result == [""], "Empty string should return empty string"
    
    def test_valid_parentheses_no_removal(self):
        """Test removeInvalidParentheses with already valid parentheses"""
        test_cases = [
            "()",
            "(())",
            "()()",
            "((()))",
            "(()())",
            "(()(()))"
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            assert test_case in result, f"Valid string '{test_case}' should be in result"
            assert len(result) == 1, f"Valid string '{test_case}' should have only one result"
            self._validate_results(result, test_case)
    
    def test_valid_string_with_letters_no_removal(self):
        """Test removeInvalidParentheses with valid strings containing letters"""
        test_cases = [
            "a",
            "abc",
            "(a)",
            "(a)b",
            "a(b)c",
            "(a(b)c)",
            "a(b(c)d)e"
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            assert test_case in result, f"Valid string '{test_case}' should be in result"
            self._validate_results(result, test_case)
    
    def test_only_letters_no_parentheses(self):
        """Test removeInvalidParentheses with strings containing only letters"""
        test_cases = [
            "a",
            "ab",
            "abc",
            "abcdef"
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            assert result == [test_case], f"String with only letters '{test_case}' should return itself"
            self._validate_results(result, test_case)
    
    # ==================== SINGLE PARENTHESIS REMOVAL TESTS ====================
    
    def test_single_invalid_open_parenthesis(self):
        """Test removeInvalidParentheses with single invalid opening parenthesis"""
        test_cases = [
            ("(", [""]),
            ("((", [""]),
            ("(((", [""]),
            ("a(", ["a"]),
            ("(a", ["a"]),
            ("a(b", ["ab"]),
        ]
        
        for input_str, expected_patterns in test_cases:
            result = self.solution.removeInvalidParentheses(input_str)
            self._validate_results(result, input_str)
            
            # Check that result has expected pattern
            for pattern in expected_patterns:
                assert pattern in result, f"Expected '{pattern}' in result for input '{input_str}'"
    
    def test_single_invalid_close_parenthesis(self):
        """Test removeInvalidParentheses with single invalid closing parenthesis"""
        test_cases = [
            (")", [""]),
            ("))", [""]),
            (")))", [""]),
            ("a)", ["a"]),
            (")a", ["a"]),
            ("a)b", ["ab"]),
        ]
        
        for input_str, expected_patterns in test_cases:
            result = self.solution.removeInvalidParentheses(input_str)
            self._validate_results(result, input_str)
            
            # Check that result has expected pattern
            for pattern in expected_patterns:
                assert pattern in result, f"Expected '{pattern}' in result for input '{input_str}'"
    
    def test_mixed_invalid_parentheses(self):
        """Test removeInvalidParentheses with mixed invalid parentheses"""
        test_cases = [
            ("())", ["()"]),
            ("(()", [("()")]),
            ("())", ["()"]),
            ("(()", ["()"]),
            ("()())", ["()()", "(())"]),
        ]
        
        for input_str, expected_patterns in test_cases:
            result = self.solution.removeInvalidParentheses(input_str)
            self._validate_results(result, input_str)
            
            # Check that at least one expected pattern is in result
            if isinstance(expected_patterns[0], str):
                for pattern in expected_patterns:
                    assert pattern in result, f"Expected '{pattern}' in result for input '{input_str}'"
            else:
                # For cases where we expect specific patterns
                found = False
                for pattern in expected_patterns[0]:
                    if pattern in result:
                        found = True
                        break
                assert found, f"Expected one of {expected_patterns[0]} in result for input '{input_str}'"
    
    # ==================== COMPLEX PATTERN TESTS ====================
    
    def test_multiple_solutions(self):
        """Test removeInvalidParentheses cases with multiple valid solutions"""
        # Test case where multiple solutions exist
        result = self.solution.removeInvalidParentheses("()())")
        self._validate_results(result, "()())")
        
        # Should have multiple valid solutions
        expected_solutions = {"()()", "(())"}
        result_set = set(result)
        
        assert len(result_set) > 1, "Should have multiple solutions"
        assert expected_solutions.issubset(result_set), f"Expected solutions {expected_solutions} not found in {result_set}"
    
    def test_nested_parentheses_with_invalids(self):
        """Test removeInvalidParentheses with nested parentheses containing invalids"""
        test_cases = [
            "((a))",  # Valid - should return as is
            "(((a))",  # One extra open
            "((a)))",  # One extra close
            "(((a)))",  # Valid nested - should return as is
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            self._validate_results(result, test_case)
            assert len(result) >= 1, f"Should have at least one solution for '{test_case}'"
    
    def test_alternating_invalid_parentheses(self):
        """Test removeInvalidParentheses with alternating invalid patterns"""
        test_cases = [
            ")(",
            ")()",
            ")()(",
            ")(()",
            ")()()",
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            self._validate_results(result, test_case)
            assert len(result) >= 1, f"Should have at least one solution for '{test_case}'"
    
    def test_complex_mixed_content(self):
        """Test removeInvalidParentheses with complex mixed content"""
        test_cases = [
            "a)b(c)",
            "(a))b(c)",
            "a(b)c)d(e)",
            "((a)b)c)d",
            "a(b(c)d)e)f",
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            self._validate_results(result, test_case)
            assert len(result) >= 1, f"Should have at least one solution for '{test_case}'"
            
            # Verify minimum number of removals
            min_removals = self._get_min_removals_needed(test_case)
            for res in result:
                actual_removals = len(test_case) - len(res)
                assert actual_removals == min_removals, f"Should remove exactly {min_removals} characters, removed {actual_removals}"
    
    # ==================== EDGE CASES AND BOUNDARY CONDITIONS ====================
    
    def test_only_parentheses_no_letters(self):
        """Test removeInvalidParentheses with only parentheses, no letters"""
        test_cases = [
            ("(", [""]),
            (")", [""]),
            ("((", [""]),
            ("))", [""]),
            (")(", [""]),
            ("(()", ["()"]),
            ("())", ["()"]),
            ("(())", ["(())"]),  # Valid case
        ]
        
        for input_str, expected_patterns in test_cases:
            result = self.solution.removeInvalidParentheses(input_str)
            self._validate_results(result, input_str)
            
            for pattern in expected_patterns:
                assert pattern in result, f"Expected '{pattern}' in result for input '{input_str}'"
    
    def test_long_sequences_of_same_parenthesis(self):
        """Test removeInvalidParentheses with long sequences of same parenthesis type"""
        test_cases = [
            ("((((", [""]),
            ("))))", [""]),
            ("(((((", [""]),
            (")))))", [""]),
        ]
        
        for input_str, expected_patterns in test_cases:
            result = self.solution.removeInvalidParentheses(input_str)
            self._validate_results(result, input_str)
            
            for pattern in expected_patterns:
                assert pattern in result, f"Expected '{pattern}' in result for input '{input_str}'"
    
    def test_balanced_but_wrongly_ordered(self):
        """Test removeInvalidParentheses with balanced count but wrong order"""
        test_cases = [
            ")(",
            "))((",
            ")))(((", 
            ")))(((",
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            self._validate_results(result, test_case)
            
            # For wrongly ordered but balanced, we expect empty string or partial solutions
            assert len(result) >= 1, f"Should have at least one solution for '{test_case}'"
    
    def test_single_character_strings(self):
        """Test removeInvalidParentheses with single character strings"""
        test_cases = [
            ("(", [""]),
            (")", [""]),
            ("a", ["a"]),
            ("1", ["1"]),
            ("x", ["x"]),
        ]
        
        for input_str, expected_patterns in test_cases:
            result = self.solution.removeInvalidParentheses(input_str)
            self._validate_results(result, input_str)
            
            for pattern in expected_patterns:
                assert pattern in result, f"Expected '{pattern}' in result for input '{input_str}'"
    
    # ==================== PERFORMANCE AND STRESS TESTS ====================
    
    def test_performance_with_many_parentheses(self):
        """Test removeInvalidParentheses performance with many parentheses"""
        # Test with moderate length string to avoid exponential explosion
        test_string = "(((()))))" # One extra close parenthesis
        
        start_time = time.time()
        result = self.solution.removeInvalidParentheses(test_string)
        end_time = time.time()
        
        self._validate_results(result, test_string)
        assert (end_time - start_time) < 1.0, "Should complete within reasonable time"
        assert len(result) >= 1, "Should have at least one solution"
    
    def test_performance_with_mixed_content(self):
        """Test removeInvalidParentheses performance with mixed content"""
        test_string = "a(b)c)d(e)f"  # Moderate complexity
        
        start_time = time.time()
        result = self.solution.removeInvalidParentheses(test_string)
        end_time = time.time()
        
        self._validate_results(result, test_string)
        assert (end_time - start_time) < 1.0, "Should complete within reasonable time"
        assert len(result) >= 1, "Should have at least one solution"
    
    def test_performance_worst_case_manageable(self):
        """Test removeInvalidParentheses with manageable worst case"""
        # Use a case that has multiple solutions but not exponential
        test_string = "()())" # Should have 2 solutions
        
        start_time = time.time()
        result = self.solution.removeInvalidParentheses(test_string)
        end_time = time.time()
        
        self._validate_results(result, test_string)
        assert (end_time - start_time) < 0.1, "Should complete quickly for small input"
        assert len(result) >= 1, "Should have at least one solution"
    
    # ==================== ALGORITHM CORRECTNESS TESTS ====================
    
    def test_bfs_level_order_processing(self):
        """Test that BFS processes strings in level order (minimum removals first)"""
        # This test ensures that we get minimum removal solutions
        test_string = "()())"
        result = self.solution.removeInvalidParentheses(test_string)
        
        self._validate_results(result, test_string)
        
        # All results should have same length (minimum removals)
        if len(result) > 1:
            first_length = len(result[0])
            for res in result:
                assert len(res) == first_length, f"All results should have same length, got {[len(r) for r in result]}"
        
        # Verify minimum number of removals
        min_removals = self._get_min_removals_needed(test_string)
        for res in result:
            actual_removals = len(test_string) - len(res)
            assert actual_removals == min_removals, f"Should remove exactly {min_removals} characters"
    
    def test_visited_set_prevents_duplicates(self):
        """Test that visited set prevents duplicate processing"""
        # Use a case likely to generate duplicates
        test_string = "()()"
        result = self.solution.removeInvalidParentheses(test_string)
        
        self._validate_results(result, test_string)
        
        # Result should not have duplicates
        result_set = set(result)
        assert len(result) == len(result_set), f"Result should not have duplicates: {result}"
    
    def test_early_termination_on_valid_solution(self):
        """Test that algorithm stops searching when valid solutions are found at current level"""
        # This tests the 'level' flag functionality
        test_string = "())"
        result = self.solution.removeInvalidParentheses(test_string)
        
        self._validate_results(result, test_string)
        
        # Should find solution at minimum removal level
        expected_length = len(test_string) - 1  # Remove one character
        for res in result:
            assert len(res) == expected_length, f"Solution should have length {expected_length}"
    
    # ==================== SPECIFIC LEETCODE EXAMPLES ====================
    
    def test_leetcode_example_cases(self):
        """Test removeInvalidParentheses with common LeetCode examples"""
        test_cases = [
            ("()())", {"()()", "(())"}),
            ("(v)())", {"(v)()", "(v())"}),
            (")(", {""}),
        ]
        
        for input_str, expected_set in test_cases:
            result = self.solution.removeInvalidParentheses(input_str)
            self._validate_results(result, input_str)
            
            result_set = set(result)
            assert expected_set.issubset(result_set), f"Expected {expected_set} to be subset of {result_set} for input '{input_str}'"
    
    # ==================== RESULT VALIDATION TESTS ====================
    
    def test_all_results_are_valid(self):
        """Test that all returned results have valid parentheses"""
        test_cases = [
            "()())",
            "(((",
            ")))",
            ")(",
            "a)b(c",
            "(a))b(c)",
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            self._validate_results(result, test_case)
            
            for res in result:
                assert self._is_valid_parentheses(res), f"Result '{res}' has invalid parentheses"
    
    def test_results_have_minimum_removals(self):
        """Test that all results represent minimum number of removals"""
        test_cases = [
            "()())",
            "(()",
            "())",
            ")(",
            "a)b(c",
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            self._validate_results(result, test_case)
            
            if not result:
                continue
                
            min_removals = self._get_min_removals_needed(test_case)
            for res in result:
                actual_removals = len(test_case) - len(res)
                assert actual_removals == min_removals, f"Result '{res}' should have {min_removals} removals, has {actual_removals}"
    
    def test_no_extra_characters_added(self):
        """Test that results don't contain characters not in original string"""
        test_cases = [
            "()())",
            "a)b(c",
            "(a))b(c)",
            "abc",
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            self._validate_results(result, test_case)
            
            for res in result:
                assert self._contains_only_valid_chars(res, test_case), f"Result '{res}' contains chars not in original '{test_case}'"
    
    # ==================== PARAMETRIZED TESTS ====================
    
    @pytest.mark.parametrize("input_str,should_contain", [
        ("", [""]),
        ("()", ["()"]),
        ("())", ["()"]),
        ("(()", ["()"]),
        ("a", ["a"]),
        ("(a)", ["(a)"]),
        ("(", [""]),
        (")", [""]),
        (")(", [""]),
        ("abc", ["abc"]),
        ("a)b", ["ab"]),
        ("(a)b)", ["(a)b"]),
    ])
    def test_parametrized_cases(self, input_str, should_contain):
        """Parametrized test covering various input combinations"""
        result = self.solution.removeInvalidParentheses(input_str)
        self._validate_results(result, input_str)
        
        for expected in should_contain:
            assert expected in result, f"Expected '{expected}' in result for input '{input_str}', got {result}"
    
    # ==================== PROPERTY-BASED TESTS ====================
    
    def test_result_not_empty_property(self):
        """Property test: result should never be empty list"""
        test_cases = [
            "",
            "a",
            "(",
            ")",
            "()",
            "())",
            "(()",
            "abc",
            "a)b(c",
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            assert len(result) >= 1, f"Result should not be empty for input '{test_case}'"
    
    def test_result_length_property(self):
        """Property test: result strings should not be longer than input"""
        test_cases = [
            "()())",
            "(((",
            ")))",
            "a)b(c",
            "(a))b(c)",
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            
            for res in result:
                assert len(res) <= len(test_case), f"Result '{res}' should not be longer than input '{test_case}'"
    
    def test_consistent_removal_count_property(self):
        """Property test: all results should have same number of removals"""
        test_cases = [
            "()())",
            "(()",
            "())",
            "a)b(c",
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            
            if len(result) > 1:
                removal_counts = [len(test_case) - len(res) for res in result]
                first_count = removal_counts[0]
                for count in removal_counts:
                    assert count == first_count, f"All results should have same removal count for '{test_case}'"
    
    # ==================== ERROR HANDLING AND ROBUSTNESS TESTS ====================
    
    def test_string_with_other_characters(self):
        """Test removeInvalidParentheses with various non-parentheses characters"""
        test_cases = [
            "1(2)3",
            "a!b@c#",
            "x(y+z)w",
            "123)456(789",
            "a.b.c)",
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            self._validate_results(result, test_case)
            assert len(result) >= 1, f"Should handle string with various characters: '{test_case}'"
    
    def test_whitespace_handling(self):
        """Test removeInvalidParentheses with whitespace characters"""
        test_cases = [
            " ",
            "( )",
            " ( ) ",
            "a b c",
            "( a ) )",
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            self._validate_results(result, test_case)
            assert len(result) >= 1, f"Should handle string with whitespace: '{test_case}'"


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
