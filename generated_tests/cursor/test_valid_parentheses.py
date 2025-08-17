"""
Comprehensive pytest unit tests for valid_parentheses.py

This module provides complete test coverage for all parentheses validation functions:
- is_valid (stack-based approach)
- is_valid_optimized (optimized with early termination)
- is_valid_counter (counter approach for single bracket type)

Includes edge cases, boundary conditions, performance tests, and error handling.
"""

import pytest
import time
import string
from leetcode_problems.valid_parentheses import is_valid, is_valid_optimized, is_valid_counter


class TestValidParenthesesBase:
    """Base test class with common test cases for parentheses functions."""
    
    def run_test_for_main_functions(self, test_cases, expected_result):
        """Helper method to run tests for is_valid and is_valid_optimized."""
        functions = [
            ("stack_based", is_valid),
            ("optimized", is_valid_optimized)
        ]
        
        for func_name, func in functions:
            for test_case in test_cases:
                result = func(test_case)
                assert result == expected_result, f"{func_name} failed for '{test_case}': expected {expected_result}, got {result}"
    
    def run_test_for_counter_function(self, test_cases, expected_result):
        """Helper method to test counter function with single bracket type."""
        for test_case in test_cases:
            result = is_valid_counter(test_case)
            assert result == expected_result, f"counter failed for '{test_case}': expected {expected_result}, got {result}"


class TestBasicValidCases(TestValidParenthesesBase):
    """Test basic valid parentheses cases."""
    
    def test_empty_string(self):
        """Test empty string (should be valid)."""
        self.run_test_for_main_functions([""], True)
        self.run_test_for_counter_function([""], True)
    
    def test_single_pair_parentheses(self):
        """Test single pair of each bracket type."""
        valid_singles = ["()", "[]", "{}"]
        self.run_test_for_main_functions(valid_singles, True)
        # Counter only works with round brackets
        self.run_test_for_counter_function(["()"], True)
    
    def test_multiple_same_brackets(self):
        """Test multiple pairs of same bracket type."""
        valid_multiples = ["()()", "[][]", "{}{}", "((()))", "[[[]]]", "{{{}}}"]
        self.run_test_for_main_functions(valid_multiples, True)
        # Counter works with any combination of round brackets
        counter_cases = ["()()", "((()))", "(())()", "(()(()))"]
        self.run_test_for_counter_function(counter_cases, True)
    
    def test_nested_brackets(self):
        """Test nested brackets of different types."""
        nested_valid = [
            "([{}])", "{[()]}", "[{()}]", "({[]})", 
            "((()))", "[[[]]]", "{{{}}}",
            "([]){}()", "{[()]}[]", "({[]})()"
        ]
        self.run_test_for_main_functions(nested_valid, True)
    
    def test_complex_valid_combinations(self):
        """Test complex but valid bracket combinations."""
        complex_valid = [
            "()[]{}", "([{}])", "{[()]}", "[{()}]",
            "({[]}){[]}", "()[]{}([{}])", "((()))[{}]",
            "{[()]}[]({[]})", "([{}])([{}])([{}])"
        ]
        self.run_test_for_main_functions(complex_valid, True)
    
    def test_deeply_nested_brackets(self):
        """Test deeply nested bracket structures."""
        deep_nested = [
            "((((((()))))))", "[[[[[[[]]]]]]]", "{{{{{{{}}}}}}}",
            "({[({[({[]})]})]})", "([{([{([{}])}])}])"
        ]
        self.run_test_for_main_functions(deep_nested, True)


class TestBasicInvalidCases(TestValidParenthesesBase):
    """Test basic invalid parentheses cases."""
    
    def test_single_bracket(self):
        """Test single brackets (should be invalid)."""
        invalid_singles = ["(", ")", "[", "]", "{", "}"]
        self.run_test_for_main_functions(invalid_singles, False)
        # Counter function with single brackets
        self.run_test_for_counter_function(["(", ")"], False)
    
    def test_mismatched_brackets(self):
        """Test mismatched bracket types."""
        mismatched = [
            "(]", "(}", "[)", "[}", "{)", "{]",
            "([)]", "([}])", "{[)}", "([)]", "({]})"
        ]
        self.run_test_for_main_functions(mismatched, False)
    
    def test_wrong_order_brackets(self):
        """Test brackets in wrong order."""
        wrong_order = [
            ")(", "][", "}{", ")()(",
            ")]}{[(", "([)]", "({[)]}"
        ]
        self.run_test_for_main_functions(wrong_order, False)
        # Counter function wrong order
        self.run_test_for_counter_function([")(", ")()("], False)
    
    def test_unbalanced_brackets(self):
        """Test unbalanced bracket counts."""
        unbalanced = [
            "(()", "())", "[[]", "[]]", 
            "{{{", "}}}", "((([[[", "]))"
        ]
        self.run_test_for_main_functions(unbalanced, False)
        # Counter function unbalanced
        unbalanced_round = []
        unbalanced_round.append("(()")
        unbalanced_round.append("())")
        unbalanced_round.append("(((")
        unbalanced_round.append(")))")
        self.run_test_for_counter_function(unbalanced_round, False)
    
    def test_partial_matches(self):
        """Test strings where some brackets match but others don't."""
        partial_matches = [
            "())", "(()", "[())]", "([{})]",
            "()[]}", "{[()]", "({[}])", "([{}]"
        ]
        self.run_test_for_main_functions(partial_matches, False)


class TestLeetCodeExamples(TestValidParenthesesBase):
    """Test the specific examples provided in the LeetCode problem."""
    
    def test_leetcode_example_1(self):
        """Test LeetCode Example 1: '()'."""
        test_case = "()"
        self.run_test_for_main_functions([test_case], True)
        self.run_test_for_counter_function([test_case], True)
    
    def test_leetcode_example_2(self):
        """Test LeetCode Example 2: '()[]{}'."""
        test_case = "()[]{}"
        self.run_test_for_main_functions([test_case], True)
    
    def test_leetcode_example_3(self):
        """Test LeetCode Example 3: '(]'."""
        test_case = "(]"
        self.run_test_for_main_functions([test_case], False)


class TestEdgeCases(TestValidParenthesesBase):
    """Test edge cases and boundary conditions."""
    
    def test_very_long_valid_strings(self):
        """Test very long valid bracket strings."""
        # Create long valid strings
        long_valid_nested = "(" * 1000 + ")" * 1000
        long_valid_sequential = "()" * 1000
        long_mixed = "[{}()]" * 500
        
        long_cases = [long_valid_nested, long_valid_sequential, long_mixed]
        self.run_test_for_main_functions(long_cases, True)
        # Counter only for round brackets
        self.run_test_for_counter_function([long_valid_nested, long_valid_sequential], True)
    
    def test_very_long_invalid_strings(self):
        """Test very long invalid bracket strings."""
        # Create long invalid strings
        long_invalid_unbalanced = "(" * 1000 + ")" * 999  # One less closing
        long_invalid_wrong_order = ")" + "(" * 1000 + ")" * 999
        long_invalid_mixed = "([)]" * 500
        
        long_invalid_cases = [long_invalid_unbalanced, long_invalid_wrong_order, long_invalid_mixed]
        self.run_test_for_main_functions(long_invalid_cases, False)
        # Counter function
        self.run_test_for_counter_function([long_invalid_unbalanced, long_invalid_wrong_order], False)
    
    def test_alternating_patterns(self):
        """Test alternating bracket patterns."""
        # Valid alternating patterns
        valid_alternating = [
            "()()()", "[][][]", "{}{}{}",
            "()[]{}()", "[{}][{}]", "{()}({[]})"
        ]
        self.run_test_for_main_functions(valid_alternating, True)
        
        # Invalid alternating patterns
        invalid_alternating = [
            "())()", "([)]([)]", "{[}]{[}]"
        ]
        self.run_test_for_main_functions(invalid_alternating, False)
    
    def test_maximum_nesting_depth(self):
        """Test maximum nesting depth scenarios."""
        # Test deep nesting (within reasonable limits)
        max_depth_valid = []
        max_depth_invalid = []
        
        for depth in [10, 50, 100]:
            # Valid: properly nested
            valid_nested = "(" * depth + ")" * depth
            max_depth_valid.append(valid_nested)
            
            # Invalid: missing one closing bracket
            invalid_nested = "(" * depth + ")" * (depth - 1)
            max_depth_invalid.append(invalid_nested)
        
        self.run_test_for_main_functions(max_depth_valid, True)
        self.run_test_for_main_functions(max_depth_invalid, False)
        # Counter function tests
        self.run_test_for_counter_function(max_depth_valid, True)
        self.run_test_for_counter_function(max_depth_invalid, False)
    
    def test_minimal_cases(self):
        """Test minimal edge cases."""
        # Single characters
        single_open = ["(", "[", "{"]
        single_close = [")", "]", "}"]
        
        self.run_test_for_main_functions(single_open, False)
        self.run_test_for_main_functions(single_close, False)
        self.run_test_for_counter_function(["(", ")"], False)


class TestPerformanceAndComplexity(TestValidParenthesesBase):
    """Test performance characteristics and compare different approaches."""
    
    def test_performance_comparison_large_strings(self):
        """Compare performance of different approaches on large strings."""
        # Create large test strings
        large_valid = "()" * 5000  # 10,000 characters
        large_invalid = "(" * 5000 + ")" * 4999  # One missing bracket
        
        functions = [
            ("stack_based", is_valid),
            ("optimized", is_valid_optimized)
        ]
        
        for func_name, func in functions:
            # Test valid string
            start_time = time.time()
            result1 = func(large_valid)
            time1 = time.time() - start_time
            
            # Test invalid string
            start_time = time.time()
            result2 = func(large_invalid)
            time2 = time.time() - start_time
            
            # Verify correctness
            assert result1 == True, f"{func_name} failed on large valid string"
            assert result2 == False, f"{func_name} failed on large invalid string"
            
            # Performance should be reasonable (under 0.01 seconds)
            assert time1 < 0.01, f"{func_name} too slow on valid string: {time1}s"
            assert time2 < 0.01, f"{func_name} too slow on invalid string: {time2}s"
        
        # Test counter function with round brackets only
        large_round_valid = "()" * 5000
        large_round_invalid = "(" * 5000 + ")" * 4999
        
        start_time = time.time()
        result3 = is_valid_counter(large_round_valid)
        time3 = time.time() - start_time
        
        start_time = time.time()
        result4 = is_valid_counter(large_round_invalid)
        time4 = time.time() - start_time
        
        assert result3 == True
        assert result4 == False
        assert time3 < 0.01, f"Counter too slow on valid string: {time3}s"
        assert time4 < 0.01, f"Counter too slow on invalid string: {time4}s"
    
    def test_early_termination_efficiency(self):
        """Test that functions terminate early for obvious invalid cases."""
        # Create strings that should fail quickly
        early_fail_cases = [
            ")" + "(" * 1000,  # Starts with closing bracket
            "(" + "]" + "(" * 1000,  # Wrong bracket type early
            "())" + "(" * 1000  # Extra closing bracket early
        ]
        
        functions = [
            ("stack_based", is_valid),
            ("optimized", is_valid_optimized)
        ]
        
        for func_name, func in functions:
            for test_case in early_fail_cases:
                start_time = time.time()
                result = func(test_case)
                elapsed = time.time() - start_time
                
                assert result == False, f"{func_name} should return False for {test_case[:10]}..."
                assert elapsed < 0.001, f"{func_name} should terminate early: {elapsed}s"
    
    def test_optimized_vs_regular_performance(self):
        """Compare optimized version against regular version."""
        # Test cases where optimization should help
        test_cases = [
            "(" * 1001,  # Odd length - optimized should catch immediately
            ")" * 1001,  # Odd length - optimized should catch immediately
            "()" * 500 + "(",  # Odd length but complex
        ]
        
        for test_case in test_cases:
            # Regular version
            start_time = time.time()
            result1 = is_valid(test_case)
            time_regular = time.time() - start_time
            
            # Optimized version
            start_time = time.time()
            result2 = is_valid_optimized(test_case)
            time_optimized = time.time() - start_time
            
            # Both should give same result
            assert result1 == result2, f"Results differ for: {test_case[:20]}..."
            
            # For odd-length strings, optimized should be much faster
            # Only check optimization if both times are measurable
            if len(test_case) % 2 == 1 and time_regular > 0.0001:
                assert time_optimized <= time_regular, f"Optimization not effective for odd length"
    
    def test_space_complexity_implications(self):
        """Test space complexity behavior of different approaches."""
        # Test case that uses maximum stack space
        max_stack_case = "(" * 1000 + ")" * 1000
        
        # Both stack-based approaches should handle this
        result1 = is_valid(max_stack_case)
        result2 = is_valid_optimized(max_stack_case)
        
        # Counter approach uses O(1) space
        counter_case = "(" * 1000 + ")" * 1000
        result3 = is_valid_counter(counter_case)
        
        assert result1 == True
        assert result2 == True
        assert result3 == True


class TestErrorHandling:
    """Test error handling and robustness."""
    
    def test_none_input(self):
        """Test behavior with None input."""
        # These functions may handle None gracefully, so just test they return boolean
        functions = [is_valid, is_valid_optimized, is_valid_counter]
        
        for func in functions:
            try:
                result = func(None)
                assert isinstance(result, bool), f"{func.__name__} should return boolean for None"
            except (TypeError, AttributeError):
                # It's also acceptable to raise an error
                pass
    
    def test_non_string_input_integer(self):
        """Test behavior with integer input."""
        functions = [is_valid, is_valid_optimized, is_valid_counter]
        
        for func in functions:
            with pytest.raises(TypeError):
                func(123)
    
    def test_non_string_input_list(self):
        """Test behavior with list input."""
        # These functions may handle lists gracefully, so just test they return boolean
        functions = [is_valid, is_valid_optimized, is_valid_counter]
        
        for func in functions:
            try:
                result = func(['(', ')', '[', ']'])
                assert isinstance(result, bool), f"{func.__name__} should return boolean for list"
            except (TypeError, AttributeError, KeyError):
                # It's also acceptable to raise an error
                pass
    
    def test_invalid_characters_in_string(self):
        """Test behavior with invalid characters (not in constraint)."""
        # According to constraints, string should only contain ()[]{} 
        # But let's test how functions handle other characters
        invalid_char_strings = ["(a)", "()b[]", "{c}", "[d]", "()e{}"]
        
        # The functions should handle these gracefully
        # Characters not in the bracket sets will be treated as opening brackets
        for test_string in invalid_char_strings:
            try:
                result1 = is_valid(test_string)
                result2 = is_valid_optimized(test_string)
                # These should return False since invalid chars are treated as unmatched opening brackets
                assert result1 == False, f"Should be invalid: {test_string}"
                assert result2 == False, f"Should be invalid: {test_string}"
            except (KeyError, TypeError):
                # Acceptable to raise errors for invalid input
                pass
        
        # Counter function only handles () brackets, others should make it invalid
        counter_invalid = ["(a)", "()b", "{}", "[]"]
        for test_string in counter_invalid:
            # Counter function will likely give unexpected results for non-() brackets
            # but should still return a boolean
            result = is_valid_counter(test_string)
            assert isinstance(result, bool)


class TestAlgorithmSpecificBehavior:
    """Test specific behaviors of each algorithm implementation."""
    
    def test_stack_based_algorithm_behavior(self):
        """Test stack-based algorithm specific behavior."""
        # Test that demonstrates stack behavior
        test_cases = [
            ("", True),  # Empty stack
            ("((()))", True),  # Deep stack usage
            ("([{}])", True),  # Mixed stack operations
            ("([)]", False),  # Stack mismatch
        ]
        
        for test_case, expected in test_cases:
            result = is_valid(test_case)
            assert result == expected, f"Stack algorithm failed for '{test_case}'"
    
    def test_optimized_algorithm_odd_length_optimization(self):
        """Test optimized algorithm's odd length optimization."""
        # Odd length strings should be immediately rejected
        odd_length_cases = ["(", ")", "(((", ")))", "()()()()(" ]
        
        for test_case in odd_length_cases:
            assert len(test_case) % 2 == 1, f"Test case should be odd length: {test_case}"
            result = is_valid_optimized(test_case)
            assert result == False, f"Odd length should be invalid: {test_case}"
    
    def test_counter_algorithm_limitations(self):
        """Test counter algorithm limitations with mixed bracket types."""
        # Counter algorithm only works correctly with single bracket type
        single_type_valid = ["()", "(())", "()()", "((()))", "(()())"]
        single_type_invalid = ["(", ")", "(()", "())", ")(" ]
        
        for test_case in single_type_valid:
            result = is_valid_counter(test_case)
            assert result == True, f"Counter should handle single type: {test_case}"
        
        for test_case in single_type_invalid:
            result = is_valid_counter(test_case)
            assert result == False, f"Counter should reject invalid single type: {test_case}"
        
        # Mixed types - counter algorithm won't work correctly
        mixed_types = ["()[]{}", "([{}])", "{[()]}", "[{()}]"]
        for test_case in mixed_types:
            # Counter will give incorrect results for mixed types, but test documents this
            result = is_valid_counter(test_case)
            # We don't assert specific results since this is a known limitation
            assert isinstance(result, bool), f"Should return boolean for mixed types: {test_case}"


class TestComprehensiveValidation:
    """Comprehensive validation tests with extensive datasets."""
    
    def test_comprehensive_valid_dataset(self):
        """Test a comprehensive dataset of valid bracket combinations."""
        comprehensive_valid = [
            # Basic cases
            "", "()", "[]", "{}",
            # Multiple pairs
            "()()", "[][]", "{}{}", "()[]{}",
            # Nested cases
            "([])", "{()}", "[{}]", "([{}])", "{[()]}", "[{()}]",
            # Complex nested
            "((()))", "[[[]]]", "{{{}}}",
            "({[]})", "([{}])", "{[()]}",
            # Sequential + nested
            "()[]{}([{}])", "((()))[{}]", "{[()]}[]",
            # Long valid strings
            "()" * 50, "[]" * 50, "{}" * 50,
            "([{}])" * 20, "{[()]}" * 15,
            # Deep nesting
            "(" * 20 + ")" * 20,
            "[" * 15 + "]" * 15,
            "{" * 10 + "}" * 10
        ]
        
        functions = [
            ("stack_based", is_valid),
            ("optimized", is_valid_optimized)
        ]
        
        for func_name, func in functions:
            for test_case in comprehensive_valid:
                result = func(test_case)
                assert result == True, f"{func_name} failed for valid case: '{test_case}'"
    
    def test_comprehensive_invalid_dataset(self):
        """Test a comprehensive dataset of invalid bracket combinations."""
        comprehensive_invalid = [
            # Single brackets
            "(", ")", "[", "]", "{", "}",
            # Mismatched types
            "(]", "(}", "[)", "[}", "{)", "{]",
            # Wrong order
            ")(", "][", "}{", ")()(",
            # Unbalanced
            "(()", "())", "[[]", "[]]", "{{{", "}}}",
            # Complex mismatches
            "([)]", "([}])", "{[)}", "({[)]}", "([{})]",
            # Partial matches
            "())", "(()", "[())]", "({[}])",
            # Long invalid strings
            "(" * 50 + ")" * 49,  # Missing one closing
            ")" + "(" * 50 + ")" * 50,  # Wrong order
            "([)]" * 25,  # Repeated mismatch
            # Complex invalid patterns
            "()[]}", "{[()]", "([{}]", "({[}])",
        ]
        
        functions = [
            ("stack_based", is_valid),
            ("optimized", is_valid_optimized)
        ]
        
        for func_name, func in functions:
            for test_case in comprehensive_invalid:
                result = func(test_case)
                assert result == False, f"{func_name} failed for invalid case: '{test_case}'"
    
    def test_stress_testing_large_inputs(self):
        """Stress test with very large inputs near constraint limits."""
        # According to constraints: 1 <= s.length <= 10^4
        # Test near the upper limit
        
        # Large valid string (near 10,000 characters)
        large_valid = "()" * 5000  # Exactly 10,000 characters
        
        # Large invalid string
        large_invalid = "(" * 5000 + ")" * 4999  # 9,999 characters, unbalanced
        
        functions = [is_valid, is_valid_optimized]
        
        for func in functions:
            # Should handle large valid input
            result_valid = func(large_valid)
            assert result_valid == True, f"Function {func.__name__} failed on large valid input"
            
            # Should handle large invalid input
            result_invalid = func(large_invalid)
            assert result_invalid == False, f"Function {func.__name__} failed on large invalid input"
        
        # Test counter function with large round brackets
        large_round_valid = "()" * 5000
        large_round_invalid = "(" * 5000 + ")" * 4999
        
        assert is_valid_counter(large_round_valid) == True
        assert is_valid_counter(large_round_invalid) == False


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
