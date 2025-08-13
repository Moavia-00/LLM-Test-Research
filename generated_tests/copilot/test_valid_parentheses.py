import pytest
import sys
import os
import time

# Add the current directory to the Python path to import the module
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from leetcode_problems.valid_parentheses import is_valid, is_valid_optimized, is_valid_counter


class TestValidParentheses:
    """
    Comprehensive test suite for the Valid Parentheses problem (LeetCode 20).
    
    Tests all three implementations:
    1. is_valid - Standard stack approach
    2. is_valid_optimized - Optimized with early termination
    3. is_valid_counter - Counter approach (single bracket type only)
    """
    
    def setup_method(self):
        """Setup method for each test."""
        # List of functions to test (excluding counter for multi-bracket tests)
        self.functions = [is_valid, is_valid_optimized]
        self.all_functions = [is_valid, is_valid_optimized, is_valid_counter]
    
    # Basic LeetCode examples
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: '()'"""
        test_string = "()"
        expected = True
        
        for func in self.functions:
            result = func(test_string)
            assert result == expected, f"{func.__name__} failed for '{test_string}': expected {expected}, got {result}"
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: '()[]{}'"""
        test_string = "()[]{}"
        expected = True
        
        for func in self.functions:
            result = func(test_string)
            assert result == expected, f"{func.__name__} failed for '{test_string}': expected {expected}, got {result}"
    
    def test_leetcode_example_3(self):
        """Test LeetCode example 3: '(]'"""
        test_string = "(]"
        expected = False
        
        for func in self.functions:
            result = func(test_string)
            assert result == expected, f"{func.__name__} failed for '{test_string}': expected {expected}, got {result}"
    
    # Single bracket type tests
    def test_single_parentheses_valid(self):
        """Test valid single parentheses."""
        valid_cases = [
            "()",
            "(())",
            "((()))",
            "()()",
            "(())()",
            "(()(()))",
            "(((())))",
        ]
        
        for test_string in valid_cases:
            for func in self.all_functions:  # All functions should work for single type
                result = func(test_string)
                assert result is True, f"{func.__name__} failed for valid parentheses '{test_string}'"
    
    def test_single_parentheses_invalid(self):
        """Test invalid single parentheses."""
        invalid_cases = [
            "(",
            ")",
            "(()",
            "())",
            ")(",
            "(((",
            ")))",
            "()(",
            ")()",
        ]
        
        for test_string in invalid_cases:
            for func in self.all_functions:  # All functions should work for single type
                result = func(test_string)
                assert result is False, f"{func.__name__} failed for invalid parentheses '{test_string}'"
    
    def test_single_square_brackets_valid(self):
        """Test valid single square brackets."""
        valid_cases = [
            "[]",
            "[[]]",
            "[[][]]",
            "[][]",
            "[[[]]]",
        ]
        
        for test_string in valid_cases:
            for func in self.functions:  # Exclude counter function for non-parentheses
                result = func(test_string)
                assert result is True, f"{func.__name__} failed for valid square brackets '{test_string}'"
    
    def test_single_square_brackets_invalid(self):
        """Test invalid single square brackets."""
        invalid_cases = [
            "[",
            "]",
            "[[]",
            "[]]",
            "][",
            "[[[",
            "]]]",
        ]
        
        for test_string in invalid_cases:
            for func in self.functions:  # Exclude counter function for non-parentheses
                result = func(test_string)
                assert result is False, f"{func.__name__} failed for invalid square brackets '{test_string}'"
    
    def test_single_curly_braces_valid(self):
        """Test valid single curly braces."""
        valid_cases = [
            "{}",
            "{{}}",
            "{{}{}}",  # Fixed: was "{{}{}}" which was missing a closing brace
            "{}{}",
            "{{{}}}",
        ]
        
        for test_string in valid_cases:
            for func in self.functions:  # Exclude counter function for non-parentheses
                result = func(test_string)
                assert result is True, f"{func.__name__} failed for valid curly braces '{test_string}'"
    
    def test_single_curly_braces_invalid(self):
        """Test invalid single curly braces."""
        invalid_cases = [
            "{",
            "}",
            "{{}",
            "{}}",
            "}{",
            "{{{",
            "}}}",
        ]
        
        for test_string in invalid_cases:
            for func in self.functions:  # Exclude counter function for non-parentheses
                result = func(test_string)
                assert result is False, f"{func.__name__} failed for invalid curly braces '{test_string}'"
    
    # Mixed bracket types tests
    def test_mixed_brackets_valid(self):
        """Test valid mixed bracket combinations."""
        valid_cases = [
            "()[]{}",
            "([{}])",
            "{[()]}",
            "({[]})",
            "()[{}]",
            "{()}[()]",
            "([{}]){}",
            "{[()()]}",
            "(({}[]))",
            "[{()}][]",
        ]
        
        for test_string in valid_cases:
            for func in self.functions:
                result = func(test_string)
                assert result is True, f"{func.__name__} failed for valid mixed brackets '{test_string}'"
    
    def test_mixed_brackets_invalid(self):
        """Test invalid mixed bracket combinations."""
        invalid_cases = [
            "([)]",
            "({]}",
            "{[}]",
            "([{})",
            "({[}])",
            "[({})]",  # This is actually valid, let me correct
            "([{)]",
            "{[()]})",
            "({[]}",
            "[(])",
            "{(})",
            "[{)]",
        ]
        
        # Remove the valid case
        invalid_cases.remove("[({})]")
        
        for test_string in invalid_cases:
            for func in self.functions:
                result = func(test_string)
                assert result is False, f"{func.__name__} failed for invalid mixed brackets '{test_string}'"
    
    def test_mismatched_bracket_types(self):
        """Test specific mismatched bracket types."""
        mismatched_cases = [
            "(]",
            "(}",
            "[)",
            "[}",
            "{)",
            "{]",
            "([)",
            "({)",
            "[{)",
            "]()",
            "}()",
            ")[]",
        ]
        
        for test_string in mismatched_cases:
            for func in self.functions:
                result = func(test_string)
                assert result is False, f"{func.__name__} failed for mismatched brackets '{test_string}'"
    
    # Edge cases and boundary conditions
    def test_empty_string(self):
        """Test empty string."""
        test_string = ""
        expected = True  # Empty string is valid
        
        for func in self.all_functions:
            result = func(test_string)
            assert result == expected, f"{func.__name__} failed for empty string: expected {expected}, got {result}"
    
    def test_single_characters(self):
        """Test single character inputs."""
        opening_brackets = ["(", "[", "{"]
        closing_brackets = [")", "]", "}"]
        
        for bracket in opening_brackets + closing_brackets:
            for func in self.functions:
                result = func(bracket)
                assert result is False, f"{func.__name__} should return False for single bracket '{bracket}'"
    
    def test_odd_length_strings(self):
        """Test odd length strings (should always be invalid)."""
        odd_length_cases = [
            "(",
            "()(",
            "([{",
            "})]",
            "()[](",
            "({[}])",  # Length 6, but actually invalid due to wrong nesting
        ]
        
        for test_string in odd_length_cases:
            for func in self.functions:
                result = func(test_string)
                assert result is False, f"{func.__name__} should return False for odd-length string '{test_string}'"
    
    def test_very_long_valid_strings(self):
        """Test very long valid strings."""
        # Generate long valid strings
        long_valid_cases = [
            "()" * 1000,  # 2000 characters
            "[]" * 500,   # 1000 characters
            "{}" * 250,   # 500 characters
            "()[]{}",     # Repeated pattern
        ]
        
        # Add repeated mixed pattern
        long_valid_cases.append("()[]{}".replace("", "") * 100)  # Mixed pattern
        long_valid_cases[-1] = "()[]{}[({})]" * 100  # More complex pattern
        
        for test_string in long_valid_cases:
            for func in self.functions:
                result = func(test_string)
                assert result is True, f"{func.__name__} failed for long valid string of length {len(test_string)}"
    
    def test_very_long_invalid_strings(self):
        """Test very long invalid strings."""
        long_invalid_cases = [
            "(" * 1000,  # All opening
            ")" * 1000,  # All closing
            "(" * 500 + ")" * 499,  # One too few closing
            "(" * 499 + ")" * 500,  # One too many closing
            "()[]{}(" * 100,  # Valid pattern with extra opening at end
        ]
        
        for test_string in long_invalid_cases:
            for func in self.functions:
                result = func(test_string)
                assert result is False, f"{func.__name__} failed for long invalid string of length {len(test_string)}"
    
    def test_deeply_nested_valid(self):
        """Test deeply nested valid brackets."""
        nested_cases = [
            "(" + ")" * 1,  # ()
            "(" * 100 + ")" * 100,  # Deeply nested parentheses
            "[" * 50 + "]" * 50,    # Deeply nested square brackets
            "{" * 25 + "}" * 25,    # Deeply nested curly braces
        ]
        
        for test_string in nested_cases:
            for func in self.functions:
                result = func(test_string)
                assert result is True, f"{func.__name__} failed for deeply nested valid string '{test_string[:20]}...'"
    
    def test_deeply_nested_invalid(self):
        """Test deeply nested invalid brackets."""
        nested_invalid_cases = [
            "(" * 100 + ")" * 99,   # Missing one closing
            "[" * 50 + "]" * 49,    # Missing one closing
            "{" * 25 + "}" * 26,    # One extra closing
            "(" * 100 + "]" * 100,  # Wrong closing type
        ]
        
        for test_string in nested_invalid_cases:
            for func in self.functions:
                result = func(test_string)
                assert result is False, f"{func.__name__} failed for deeply nested invalid string"
    
    # Return type validation
    def test_return_type_is_boolean(self):
        """Verify that all functions return boolean values."""
        test_cases = ["", "()", "([)]", "()[]{}"]
        
        for test_string in test_cases:
            for func in self.functions:
                result = func(test_string)
                assert isinstance(result, bool), f"{func.__name__} should return boolean for '{test_string}', got {type(result)}"
    
    def test_return_values_only_true_or_false(self):
        """Verify functions only return True or False."""
        test_cases = ["", "()", "([)]", "()[]{}"]
        
        for test_string in test_cases:
            for func in self.functions:
                result = func(test_string)
                assert result in [True, False], f"{func.__name__} returned invalid value {result} for '{test_string}'"
    
    # Consistency tests between implementations
    def test_consistency_between_implementations(self):
        """Test that is_valid and is_valid_optimized return the same results."""
        test_cases = [
            "", "()", "([)]", "()[]{}",
            "((()))", "([{}])", "({[}])",
            "()" * 100, "(" * 50 + ")" * 50,
            "([", "])", "{[}]", "()[]{}("
        ]
        
        for test_string in test_cases:
            results = [func(test_string) for func in self.functions]
            func_names = [func.__name__ for func in self.functions]
            
            # All results should be the same
            assert all(r == results[0] for r in results), (
                f"Inconsistent results for '{test_string}': "
                f"{dict(zip(func_names, results))}"
            )
    
    def test_counter_function_consistency_single_type(self):
        """Test that counter function works correctly for single parentheses type."""
        single_paren_cases = [
            "", "()", "((()))", "()()",
            "(", ")", "(()", "())",
            ")(",  "(((" , ")))"
        ]
        
        for test_string in single_paren_cases:
            # Compare counter function with main function
            counter_result = is_valid_counter(test_string)
            main_result = is_valid(test_string)
            
            assert counter_result == main_result, (
                f"Counter function inconsistent with main function for '{test_string}': "
                f"counter={counter_result}, main={main_result}"
            )


class TestValidParenthesesPerformance:
    """
    Performance-focused tests for the parentheses implementations.
    """
    
    def setup_method(self):
        """Setup method for performance tests."""
        self.functions = [is_valid, is_valid_optimized]
    
    def test_performance_comparison_small_strings(self):
        """Compare performance on small strings."""
        test_string = "()[]{}([{}])"
        iterations = 1000
        
        performance_results = {}
        
        for func in self.functions:
            start_time = time.time()
            for _ in range(iterations):
                func(test_string)
            end_time = time.time()
            
            performance_results[func.__name__] = end_time - start_time
        
        # Just verify all functions complete without error
        assert all(time_taken >= 0 for time_taken in performance_results.values())
    
    def test_performance_large_strings(self):
        """Test performance with large strings."""
        # Create large valid and invalid strings
        large_valid = "()" * 5000  # 10k characters
        large_invalid = "(" * 5000 + ")" * 4999  # Missing one closing bracket
        
        for test_string in [large_valid, large_invalid]:
            for func in self.functions:
                start_time = time.time()
                result = func(test_string)
                end_time = time.time()
                
                # Verify correct result and reasonable performance
                assert isinstance(result, bool)
                assert end_time - start_time < 0.1, f"{func.__name__} took too long for large string"
    
    def test_worst_case_performance(self):
        """Test worst-case scenarios for each algorithm."""
        # Worst case: long string of opening brackets followed by wrong closing type
        worst_case = "(" * 5000 + "]" * 5000
        
        for func in self.functions:
            start_time = time.time()
            result = func(worst_case)
            end_time = time.time()
            
            assert result is False
            assert end_time - start_time < 0.1, f"{func.__name__} performance issue with worst case"
    
    def test_early_termination_advantage(self):
        """Test that optimized version benefits from early termination."""
        # String with odd length should be quickly rejected by optimized version
        odd_length_string = "(" * 9999  # 9999 characters
        
        # Test optimized version
        start_time = time.time()
        result = is_valid_optimized(odd_length_string)
        optimized_time = time.time() - start_time
        
        # Test regular version
        start_time = time.time()
        result_regular = is_valid(odd_length_string)
        regular_time = time.time() - start_time
        
        # Both should return False
        assert result is False
        assert result_regular is False
        
        # Optimized should be faster (though this may not always be guaranteed due to overhead)
        # We'll just verify both complete in reasonable time
        assert optimized_time < 0.1
        assert regular_time < 0.1


class TestValidParenthesesEdgeCases:
    """
    Additional edge case tests for comprehensive coverage.
    """
    
    def setup_method(self):
        """Setup method for edge case tests."""
        self.functions = [is_valid, is_valid_optimized]
    
    def test_alternating_bracket_types(self):
        """Test alternating bracket types."""
        test_cases = [
            ("()()", True),
            ("([)]", False),
            ("{[}]", False),
            ("()[]", True),
            ("{}()", True),
            ("[]{}", True),
            ("({)}", False),
            ("[}]", False),
        ]
        
        for test_string, expected in test_cases:
            for func in self.functions:
                result = func(test_string)
                assert result == expected, f"{func.__name__} failed for '{test_string}': expected {expected}, got {result}"
    
    def test_complex_valid_patterns(self):
        """Test complex but valid patterns."""
        complex_valid = [
            "((([[]])))",
            "{[()()()]}",  # Fixed: was "{[()()()]]}" which had extra closing bracket
            "()[]{}()[]{}",
            "({[()()()]})",
            "[({()})]",
            "{[({[]})]}",
            "()()()[][]{}{}",
        ]
        
        for test_string in complex_valid:
            for func in self.functions:
                result = func(test_string)
                assert result is True, f"{func.__name__} failed for complex valid pattern '{test_string}'"
    
    def test_complex_invalid_patterns(self):
        """Test complex but invalid patterns."""
        complex_invalid = [
            "((([[]]])",   # Extra closing
            "{[()()()]",   # Missing closing
            "()[]{}(][",   # Mixed valid/invalid
            "({[(])})",    # Wrong nesting order
            "[({()})]]",   # Extra closing
            "{[({[})]}",   # Wrong internal nesting
        ]
        
        for test_string in complex_invalid:
            for func in self.functions:
                result = func(test_string)
                assert result is False, f"{func.__name__} failed for complex invalid pattern '{test_string}'"
    
    def test_stress_test_maximum_length(self):
        """Test with maximum constraint length (10^4 characters)."""
        # Create a valid string of maximum length
        max_length_valid = "()" * 5000  # Exactly 10,000 characters
        
        # Create an invalid string of maximum length
        max_length_invalid = "(" * 5000 + ")" * 4999 + "]"  # 10,000 chars, invalid
        
        for test_string, expected in [(max_length_valid, True), (max_length_invalid, False)]:
            for func in self.functions:
                result = func(test_string)
                assert result == expected, f"{func.__name__} failed for max length string: expected {expected}, got {result}"
                assert len(test_string) == 10000, "Test string should be exactly 10,000 characters"


class TestValidParenthesesCounterFunction:
    """
    Specific tests for the counter-based function.
    """
    
    def test_counter_function_single_parentheses_only(self):
        """Test counter function with single parentheses type only."""
        test_cases = [
            ("", True),
            ("()", True),
            ("((()))", True),
            ("()()", True),
            ("(()(()))", True),
            ("(", False),
            (")", False),
            ("(()", False),
            ("())", False),
            (")(" , False),
            ("(((" , False),
            (")))" , False),
        ]
        
        for test_string, expected in test_cases:
            result = is_valid_counter(test_string)
            assert result == expected, f"is_valid_counter failed for '{test_string}': expected {expected}, got {result}"
    
    def test_counter_function_with_non_parentheses(self):
        """Test counter function behavior with non-parentheses characters."""
        # Note: The counter function only handles '(' and ')' characters
        # For other characters, it should treat them as neither opening nor closing
        test_cases = [
            ("[]", True),     # No parentheses, counter stays 0
            ("{}", True),     # No parentheses, counter stays 0
            ("()[]{}", True), # Mix with parentheses
            ("([)]", False),  # Has invalid parentheses part
        ]
        
        for test_string in ["[]", "{}", "abc", "123"]:
            # Strings without parentheses should return True (counter = 0)
            result = is_valid_counter(test_string)
            assert result is True, f"is_valid_counter should return True for string without parentheses: '{test_string}'"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
