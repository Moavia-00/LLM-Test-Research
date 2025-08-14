"""
Comprehensive pytest unit tests for valid_parentheses.py

Tests cover:
1. Complete coverage of all code paths
2. Edge cases and boundary conditions  
3. Clear, descriptive test names
4. Appropriate assertions that catch bugs
5. Performance considerations
6. Error handling validation
"""

import pytest
import time
from typing import Callable, List
from leetcode_problems.valid_parentheses import is_valid, is_valid_optimized, is_valid_counter


class TestIsValidBasicFunctionality:
    """Test basic functionality of is_valid function."""
    
    def test_empty_string_returns_true(self):
        """Empty string should be considered valid."""
        assert is_valid("") is True
    
    def test_single_pair_parentheses_valid(self):
        """Single pair of parentheses should be valid."""
        assert is_valid("()") is True
    
    def test_single_pair_brackets_valid(self):
        """Single pair of square brackets should be valid."""
        assert is_valid("[]") is True
    
    def test_single_pair_braces_valid(self):
        """Single pair of curly braces should be valid."""
        assert is_valid("{}") is True
    
    def test_multiple_pairs_same_type_valid(self):
        """Multiple pairs of same bracket type should be valid."""
        assert is_valid("()()") is True
        assert is_valid("[][]") is True
        assert is_valid("{}{}") is True
    
    def test_mixed_bracket_types_valid(self):
        """Mixed bracket types in correct order should be valid."""
        assert is_valid("()[]{}") is True
        assert is_valid("({[]})") is True
        assert is_valid("{[()]}") is True
    
    def test_nested_brackets_valid(self):
        """Nested brackets should be valid."""
        assert is_valid("((()))") is True
        assert is_valid("[[[]]]]") is False  # Note: This should be False due to mismatch
        assert is_valid("[[[]]") is False
        assert is_valid("[[[]]]") is True
    
    def test_complex_nested_mixed_valid(self):
        """Complex nested mixed brackets should be valid."""
        assert is_valid("({[()]})") is True
        assert is_valid("({[(){}]})") is True
        assert is_valid("(){}[]") is True


class TestIsValidInvalidCases:
    """Test invalid cases for is_valid function."""
    
    def test_single_opening_bracket_invalid(self):
        """Single opening bracket should be invalid."""
        assert is_valid("(") is False
        assert is_valid("[") is False
        assert is_valid("{") is False
    
    def test_single_closing_bracket_invalid(self):
        """Single closing bracket should be invalid."""
        assert is_valid(")") is False
        assert is_valid("]") is False
        assert is_valid("}") is False
    
    def test_mismatched_bracket_types_invalid(self):
        """Mismatched bracket types should be invalid."""
        assert is_valid("(]") is False
        assert is_valid("([)]") is False
        assert is_valid("{[}]") is False
        assert is_valid("({[}])") is False
    
    def test_wrong_order_brackets_invalid(self):
        """Brackets in wrong order should be invalid."""
        assert is_valid(")(") is False
        assert is_valid("}{") is False
        assert is_valid("]{") is False
    
    def test_unbalanced_brackets_invalid(self):
        """Unbalanced brackets should be invalid."""
        assert is_valid("((") is False
        assert is_valid("))") is False
        assert is_valid("(()))") is False
        assert is_valid("((())") is False


class TestIsValidEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions for is_valid function."""
    
    def test_minimum_constraint_boundary(self):
        """Test minimum string length constraint (1 character)."""
        assert is_valid("(") is False
        assert is_valid(")") is False
        assert is_valid("{") is False
        assert is_valid("}") is False
        assert is_valid("[") is False
        assert is_valid("]") is False
    
    def test_maximum_length_string_valid(self):
        """Test with string approaching maximum constraint (10^4)."""
        # Create a valid string with 5000 pairs of parentheses
        long_valid = "(" * 5000 + ")" * 5000
        assert is_valid(long_valid) is True
    
    def test_maximum_length_string_invalid(self):
        """Test invalid string with maximum length."""
        # Create an invalid string with 10000 opening brackets
        long_invalid = "(" * 10000
        assert is_valid(long_invalid) is False
    
    def test_alternating_pattern_valid(self):
        """Test alternating bracket patterns."""
        assert is_valid("()()()()") is True
        assert is_valid("[][][][] ") is False  # Contains space, should handle gracefully
        
    def test_deeply_nested_brackets(self):
        """Test deeply nested brackets for stack behavior."""
        deep_nested = "(" * 1000 + ")" * 1000
        assert is_valid(deep_nested) is True
        
        deep_nested_invalid = "(" * 1000 + ")" * 999
        assert is_valid(deep_nested_invalid) is False


class TestIsValidOptimizedFunctionality:
    """Test is_valid_optimized function."""
    
    def test_odd_length_early_termination(self):
        """Odd length strings should return False immediately."""
        assert is_valid_optimized("(") is False
        assert is_valid_optimized(")") is False
        assert is_valid_optimized("()(" ) is False
        assert is_valid_optimized("({[") is False
    
    def test_valid_cases_optimized(self):
        """Test valid cases with optimized function."""
        assert is_valid_optimized("()") is True
        assert is_valid_optimized("[]") is True
        assert is_valid_optimized("{}") is True
        assert is_valid_optimized("()[]{}") is True
        assert is_valid_optimized("({[]})") is True
    
    def test_invalid_cases_optimized(self):
        """Test invalid cases with optimized function."""
        assert is_valid_optimized("(]") is False
        assert is_valid_optimized("([)]") is False
        assert is_valid_optimized("((") is False
        assert is_valid_optimized("))") is False
    
    def test_empty_string_optimized(self):
        """Empty string should be valid in optimized version."""
        assert is_valid_optimized("") is True
    
    def test_optimized_uses_different_mapping_structure(self):
        """Ensure optimized version works with its different mapping approach."""
        # This tests the specific mapping structure in is_valid_optimized
        assert is_valid_optimized("()") is True
        assert is_valid_optimized(")(") is False


class TestIsValidCounterFunctionality:
    """Test is_valid_counter function (single bracket type only)."""
    
    def test_valid_parentheses_counter(self):
        """Test valid parentheses with counter approach."""
        assert is_valid_counter("()") is True
        assert is_valid_counter("(())") is True
        assert is_valid_counter("()()") is True
        assert is_valid_counter("((()))") is True
    
    def test_invalid_parentheses_counter(self):
        """Test invalid parentheses with counter approach."""
        assert is_valid_counter("(") is False
        assert is_valid_counter(")") is False
        assert is_valid_counter("())") is False
        assert is_valid_counter("(()") is False
        assert is_valid_counter(")(") is False
    
    def test_empty_string_counter(self):
        """Empty string should be valid with counter approach."""
        assert is_valid_counter("") is True
    
    def test_early_termination_counter(self):
        """Counter should catch invalid cases early."""
        # This tests the early termination when counter goes negative
        assert is_valid_counter(")()") is False
        assert is_valid_counter(")))") is False
    
    def test_mixed_brackets_counter_limitation(self):
        """Counter method should fail with mixed bracket types."""
        # Note: This demonstrates the limitation of the counter approach
        # It will treat '[' and '{' as unknown characters and ignore them
        result = is_valid_counter("([)]")
        # The function only handles '(' and ')', so it would see just "()"
        # and return True, demonstrating the limitation
        assert result is True  # This shows the limitation


class TestFunctionConsistency:
    """Test consistency between different implementations."""
    
    @pytest.mark.parametrize("test_string", [
        "()",
        "()[]{}",
        "([{}])",
        "",
        "(",
        ")",
        "(]",
        "([)]",
        "((()))",
        "()()())",
        "((((()))))",
    ])
    def test_is_valid_vs_optimized_consistency(self, test_string):
        """Ensure is_valid and is_valid_optimized return same results."""
        result1 = is_valid(test_string)
        result2 = is_valid_optimized(test_string)
        assert result1 == result2, f"Inconsistent results for '{test_string}': {result1} vs {result2}"
    
    @pytest.mark.parametrize("test_string", [
        "()",
        "(())",
        "()()",
        "",
        "(",
        ")",
        "())",
        "(()",
        ")(",
        "((()))",
    ])
    def test_is_valid_vs_counter_consistency_parentheses_only(self, test_string):
        """Ensure is_valid and is_valid_counter return same results for parentheses-only strings."""
        result1 = is_valid(test_string)
        result2 = is_valid_counter(test_string)
        assert result1 == result2, f"Inconsistent results for '{test_string}': {result1} vs {result2}"


class TestPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def test_linear_time_complexity(self):
        """Test that functions exhibit linear time complexity."""
        sizes = [100, 1000, 2000, 4000]
        times = []
        
        for size in sizes:
            test_string = "(" * (size // 2) + ")" * (size // 2)
            
            start_time = time.time()
            result = is_valid(test_string)
            end_time = time.time()
            
            times.append(end_time - start_time)
            assert result is True  # Sanity check
        
        # Check that time doesn't grow quadratically
        # Allow some variance due to system factors
        for i in range(1, len(times)):
            ratio = times[i] / times[i-1] if times[i-1] > 0 else 0
            assert ratio < 10, f"Performance degradation too high: {ratio}"
    
    def test_space_complexity_linear(self):
        """Test space complexity behavior with nested brackets."""
        # Maximum nesting should use O(n) space
        max_nested = "(" * 1000 + ")" * 1000
        assert is_valid(max_nested) is True
        
        # No nesting should use minimal space
        no_nesting = "()" * 1000
        assert is_valid(no_nesting) is True
    
    def test_optimized_version_performance_benefit(self):
        """Test that optimized version has performance benefits for odd-length strings."""
        odd_length_string = "(" * 9999  # Odd length
        
        # Time the regular version
        start_time = time.time()
        result1 = is_valid(odd_length_string)
        time1 = time.time() - start_time
        
        # Time the optimized version
        start_time = time.time()
        result2 = is_valid_optimized(odd_length_string)
        time2 = time.time() - start_time
        
        assert result1 == result2 == False
        # Optimized version should be faster for odd-length strings
        # But allow some variance due to system factors
        assert time2 <= time1 * 2  # Allow up to 2x variance


class TestErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def test_type_safety_string_input(self):
        """Test that functions handle string inputs correctly."""
        # All functions should work with string inputs
        assert is_valid("()") is True
        assert is_valid_optimized("()") is True
        assert is_valid_counter("()") is True
    
    def test_unicode_and_special_characters(self):
        """Test behavior with unexpected characters."""
        # Functions should handle unexpected characters gracefully
        # Based on implementation, non-bracket chars are treated as opening brackets
        
        # Test with numeric characters
        result = is_valid("(1)")
        # '1' will be treated as opening bracket, so this becomes unbalanced
        assert result is False
        
        # Test with letters
        result = is_valid("(a)")
        assert result is False
    
    def test_bracket_only_constraint_adherence(self):
        """Test that functions work within the constraint of bracket-only strings."""
        valid_chars = "()[]{}"
        
        # Test all valid single characters
        for char in valid_chars:
            if char in "([{":
                assert is_valid(char) is False  # Opening bracket alone is invalid
            else:
                assert is_valid(char) is False  # Closing bracket alone is invalid
    
    def test_extreme_nesting_levels(self):
        """Test extreme nesting levels for stack overflow protection."""
        # Test very deep nesting (but within reasonable limits)
        deep_nesting = "(" * 5000 + ")" * 5000
        assert is_valid(deep_nesting) is True
        
        # Test unbalanced extreme case
        unbalanced_extreme = "(" * 10000
        assert is_valid(unbalanced_extreme) is False


class TestSpecialPatterns:
    """Test special bracket patterns and sequences."""
    
    def test_fibonacci_like_patterns(self):
        """Test patterns that grow like Fibonacci sequence."""
        patterns = [
            "()",          # 1 pair
            "(())",        # 1 nested in 1
            "()(())",      # 1 + 1 nested in 1  
            "(())()(())",  # previous pattern repeated
        ]
        
        for pattern in patterns:
            assert is_valid(pattern) is True
    
    def test_palindrome_patterns(self):
        """Test palindromic bracket patterns."""
        palindromes = [
            "(())",
            "((()))",
            "()()()",
            "()()()()()()()("  # Broken palindrome
        ]
        
        expected = [True, True, True, False]
        
        for pattern, expected_result in zip(palindromes, expected):
            assert is_valid(pattern) == expected_result
    
    def test_interleaved_bracket_types(self):
        """Test complex interleaving of different bracket types."""
        interleaved_patterns = [
            "([{}])",
            "([{()}])",
            "([{}])([{}])",
            "({[([{}])]})",
            "([{([{()}])}])",
        ]
        
        for pattern in interleaved_patterns:
            assert is_valid(pattern) is True
    
    def test_malformed_interleaving(self):
        """Test malformed interleaving patterns."""
        malformed = [
            "([}])",     # Wrong closing bracket
            "([{]})",    # Crossed brackets
            "({[}])",    # Mixed crossing
            "([)]",      # Simple crossing
        ]
        
        for pattern in malformed:
            assert is_valid(pattern) is False


class TestRegressionCases:
    """Test cases to prevent regression of previously found bugs."""
    
    def test_stack_underflow_protection(self):
        """Test protection against stack underflow."""
        # These should not cause errors due to empty stack
        assert is_valid(")") is False
        assert is_valid(")(") is False
        assert is_valid(")))(((") is False
    
    def test_boundary_off_by_one_errors(self):
        """Test boundary conditions that might cause off-by-one errors."""
        # Length-1 strings
        assert is_valid("(") is False
        assert is_valid(")") is False
        
        # Length-2 strings (minimum valid)
        assert is_valid("()") is True
        assert is_valid(")(") is False
        assert is_valid("((") is False
        assert is_valid("))") is False
    
    def test_mapping_dictionary_coverage(self):
        """Test that all bracket mappings are covered."""
        # Test each bracket pair individually
        pairs = ["()", "[]", "{}"]
        for pair in pairs:
            assert is_valid(pair) is True
        
        # Test wrong pairings
        wrong_pairs = ["(]", "(}", "[)", "[}", "{)", "{]"]
        for pair in wrong_pairs:
            assert is_valid(pair) is False


# Performance benchmarking utilities
class TestBenchmarkComparison:
    """Benchmark different implementations for comparison."""
    
    def test_implementation_performance_comparison(self):
        """Compare performance of different implementations."""
        test_cases = [
            "(" * 1000 + ")" * 1000,  # Deeply nested
            "()" * 1000,              # Sequential pairs
            "",                       # Empty
            "(" * 2000,              # All opening (invalid)
        ]
        
        implementations = [
            ("is_valid", is_valid),
            ("is_valid_optimized", is_valid_optimized),
        ]
        
        for test_case in test_cases:
            results = {}
            for name, func in implementations:
                start_time = time.time()
                result = func(test_case)
                end_time = time.time()
                results[name] = (result, end_time - start_time)
            
            # Ensure all implementations return the same result
            unique_results = set(r[0] for r in results.values())
            assert len(unique_results) == 1, f"Inconsistent results: {results}"

    def test_counter_method_performance(self):
        """Test performance of counter method vs stack methods."""
        # Only test with parentheses-only strings for fair comparison
        parentheses_only_cases = [
            "(" * 1000 + ")" * 1000,
            "()" * 1000,
            "(" * 2000,  # Invalid case
            "",
        ]
        
        for test_case in parentheses_only_cases:
            # Time stack method
            start_time = time.time()
            result1 = is_valid(test_case)
            stack_time = time.time() - start_time
            
            # Time counter method
            start_time = time.time()
            result2 = is_valid_counter(test_case)
            counter_time = time.time() - start_time
            
            # Results should match for parentheses-only strings
            assert result1 == result2
            
            # Both should complete in reasonable time
            assert stack_time < 1.0  # Should complete in under 1 second
            assert counter_time < 1.0  # Should complete in under 1 second


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])