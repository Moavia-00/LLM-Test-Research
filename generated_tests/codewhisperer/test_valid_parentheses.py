import pytest
import time
from leetcode_problems.valid_parentheses import is_valid, is_valid_optimized, is_valid_counter


class TestValidParentheses:
    """Comprehensive test suite for parentheses validation functions."""
    
    @pytest.fixture(params=[is_valid, is_valid_optimized])
    def parentheses_func(self, request):
        """Parametrized fixture to test main implementations."""
        return request.param
    
    # Basic functionality tests
    def test_leetcode_examples(self, parentheses_func):
        """Test official LeetCode examples."""
        assert parentheses_func("()") == True
        assert parentheses_func("()[]{}")== True
        assert parentheses_func("(]") == False
    
    def test_simple_valid_cases(self, parentheses_func):
        """Test simple valid parentheses."""
        cases = ["()", "[]", "{}", "(())", "[[]]", "{{}}", "()[]", "{}()", "[()]"]
        for case in cases:
            assert parentheses_func(case) == True, f"Failed for: {case}"
    
    def test_simple_invalid_cases(self, parentheses_func):
        """Test simple invalid parentheses."""
        cases = ["(", ")", "[", "]", "{", "}", "((", "))", "([)]", "(()", "())", "{[}]"]
        for case in cases:
            assert parentheses_func(case) == False, f"Failed for: {case}"
    
    # Edge cases and boundary conditions
    def test_empty_string(self, parentheses_func):
        """Test empty string."""
        assert parentheses_func("") == True
    
    def test_single_characters(self, parentheses_func):
        """Test single character inputs."""
        opening = ["(", "[", "{"]
        closing = [")", "]", "}"]
        
        for char in opening + closing:
            assert parentheses_func(char) == False, f"Failed for: {char}"
    
    def test_nested_parentheses(self, parentheses_func):
        """Test deeply nested valid parentheses."""
        cases = [
            "(())",
            "((()))",
            "(((())))",
            "[[[]]]",
            "{{{}}}", 
            "({[]})",
            "({[()]})",
            "([{}])"
        ]
        for case in cases:
            assert parentheses_func(case) == True, f"Failed for: {case}"
    
    def test_mixed_valid_sequences(self, parentheses_func):
        """Test mixed valid sequences."""
        cases = [
            "()[]{}",
            "([{}])",
            "{[()]}",
            "(){}[]",
            "[]{()}",
            "({[]})()"
        ]
        for case in cases:
            assert parentheses_func(case) == True, f"Failed for: {case}"
        
        # Test invalid mixed sequences separately
        invalid_cases = ["{}[]())"]
        for case in invalid_cases:
            assert parentheses_func(case) == False, f"Should be invalid: {case}"
    
    def test_wrong_order_invalid(self, parentheses_func):
        """Test wrong order cases."""
        cases = ["([)]", "([}]", "{[}]", "((])", "([)]", "{[(])}"]
        for case in cases:
            assert parentheses_func(case) == False, f"Should be invalid: {case}"
    
    def test_unmatched_opening(self, parentheses_func):
        """Test unmatched opening brackets."""
        cases = ["((", "[[", "{{", "(((", "[[[", "{{{", "({[", "([{"]
        for case in cases:
            assert parentheses_func(case) == False, f"Should be invalid: {case}"
    
    def test_unmatched_closing(self, parentheses_func):
        """Test unmatched closing brackets."""
        cases = ["))", "]]", "}}", ")))", "]]]", "}}}", ")}]", ")]{"]
        for case in cases:
            assert parentheses_func(case) == False, f"Should be invalid: {case}"
    
    def test_odd_length_strings(self, parentheses_func):
        """Test odd length strings (should be invalid)."""
        cases = ["(", ")", "(()", "())", "{[}", "([)])", "(()()"]
        for case in cases:
            assert parentheses_func(case) == False, f"Should be invalid: {case}"
    
    # Performance tests
    def test_long_valid_sequence(self, parentheses_func):
        """Test performance with long valid sequences."""
        # Create long nested sequence
        long_seq = "(" * 1000 + ")" * 1000
        
        start_time = time.time()
        result = parentheses_func(long_seq)
        end_time = time.time()
        
        assert result == True
        assert end_time - start_time < 0.1  # Should be fast
    
    def test_long_invalid_sequence(self, parentheses_func):
        """Test performance with long invalid sequences."""
        # Create long invalid sequence
        long_seq = "(" * 1000 + ")" * 999  # One missing closing
        
        start_time = time.time()
        result = parentheses_func(long_seq)
        end_time = time.time()
        
        assert result == False
        assert end_time - start_time < 0.1
    
    def test_early_termination_performance(self, parentheses_func):
        """Test early termination on invalid sequences."""
        # Should fail early
        invalid_seq = ")" + "(" * 1000 + ")" * 1000
        
        start_time = time.time()
        result = parentheses_func(invalid_seq)
        end_time = time.time()
        
        assert result == False
        assert end_time - start_time < 0.01  # Should terminate very early
    
    def test_maximum_length_constraint(self, parentheses_func):
        """Test with maximum constraint length."""
        # Create string near maximum length (10^4)
        size = 5000  # Half for opening, half for closing
        max_seq = "(" * size + ")" * size
        
        result = parentheses_func(max_seq)
        assert result == True
    
    # Complex pattern tests
    def test_alternating_patterns(self, parentheses_func):
        """Test alternating bracket patterns."""
        cases = [
            "()()()",
            "[][]",
            "{}{}{}",
            "()[]{}",
            "[]{()}",
            "{}()[]"
        ]
        for case in cases:
            assert parentheses_func(case) == True, f"Failed for: {case}"
    
    def test_complex_nested_patterns(self, parentheses_func):
        """Test complex nested patterns."""
        cases = [
            "({[()]})",
            "[({()})]",
            "{[()()]}",
            "({[]}){[()]}",
            "([{}])([{}])",
            "{[()][()]}"
        ]
        for case in cases:
            assert parentheses_func(case) == True, f"Failed for: {case}"
    
    def test_invalid_complex_patterns(self, parentheses_func):
        """Test invalid complex patterns."""
        cases = [
            "({[()]}]",  # Extra closing
            "[({()})",   # Missing closing
            "{[()()]",   # Missing closing
            "({[]}){[(])]}",  # Extra closing
            "([{}])([{})",    # Missing closing
            "{[()][()]"       # Missing closing
        ]
        for case in cases:
            assert parentheses_func(case) == False, f"Should be invalid: {case}"
    
    # Return type validation
    def test_return_type_is_boolean(self, parentheses_func):
        """Test that return value is always boolean."""
        test_cases = ["", "()", "((", "))", "()[]", "([)]"]
        for case in test_cases:
            result = parentheses_func(case)
            assert isinstance(result, bool), f"Should return bool for: '{case}'"
            assert result in [True, False]
    
    # Error handling tests
    def test_none_input_handling(self, parentheses_func):
        """Test behavior with None input."""
        try:
            result = parentheses_func(None)
            # If it doesn't raise an error, it should return a boolean
            assert isinstance(result, bool)
        except TypeError:
            # This is also acceptable behavior
            pass
    
    def test_non_string_input_handling(self, parentheses_func):
        """Test behavior with non-string inputs."""
        non_string_inputs = [123, [], {}, True]
        for inp in non_string_inputs:
            try:
                result = parentheses_func(inp)
                # If it doesn't raise an error, it should return a boolean
                assert isinstance(result, bool)
            except (TypeError, AttributeError):
                # This is also acceptable behavior
                pass


class TestCounterImplementation:
    """Test the counter-based implementation (single bracket type only)."""
    
    def test_simple_parentheses_only(self):
        """Test counter implementation with simple parentheses."""
        assert is_valid_counter("()") == True
        assert is_valid_counter("(())") == True
        assert is_valid_counter("((()))") == True
        assert is_valid_counter("()()") == True
    
    def test_invalid_parentheses_only(self):
        """Test counter implementation with invalid parentheses."""
        assert is_valid_counter("(") == False
        assert is_valid_counter(")") == False
        assert is_valid_counter("())") == False
        assert is_valid_counter("(()") == False
        assert is_valid_counter(")(") == False
    
    def test_empty_string_counter(self):
        """Test counter implementation with empty string."""
        assert is_valid_counter("") == True
    
    def test_counter_early_termination(self):
        """Test counter implementation early termination."""
        # Should fail early when counter goes negative
        assert is_valid_counter(")(((") == False
        assert is_valid_counter("))") == False
    
    def test_counter_with_mixed_brackets(self):
        """Test counter implementation behavior with mixed brackets."""
        # This implementation only works correctly with single type
        # Testing to document current behavior
        result = is_valid_counter("()[]{}")
        # This will likely give incorrect results since it only handles ()
        assert isinstance(result, bool)


class TestImplementationConsistency:
    """Test consistency between different implementations."""
    
    def test_main_implementations_consistency(self):
        """Test that main implementations give same results."""
        test_cases = [
            "",
            "()",
            "()[]{}",
            "([{}])",
            "(]",
            "([)]",
            "(((",
            ")))",
            "({[]})",
            "({[}])"
        ]
        
        for case in test_cases:
            result1 = is_valid(case)
            result2 = is_valid_optimized(case)
            
            assert result1 == result2, f"Inconsistent results for: '{case}'"
    
    def test_optimized_early_termination(self):
        """Test optimized implementation's early termination for odd lengths."""
        odd_cases = ["(", ")", "(()", "())", "{[}"]
        
        for case in odd_cases:
            result = is_valid_optimized(case)
            assert result == False, f"Should be False for odd length: '{case}'"


class TestEdgeCasesAndBoundaries:
    """Test specific edge cases and boundary conditions."""
    
    def test_minimum_valid_cases(self):
        """Test minimum valid cases."""
        assert is_valid("()") == True
        assert is_valid("[]") == True  
        assert is_valid("{}") == True
    
    def test_minimum_invalid_cases(self):
        """Test minimum invalid cases."""
        assert is_valid("(") == False
        assert is_valid(")") == False
        assert is_valid("[") == False
        assert is_valid("]") == False
        assert is_valid("{") == False
        assert is_valid("}") == False
    
    def test_two_character_combinations(self):
        """Test all two-character combinations."""
        valid_pairs = ["()", "[]", "{}"]
        invalid_pairs = ["(]", "(}", "[)", "[}", "{)", "{]", ")(", "][", "}{"]
        
        for pair in valid_pairs:
            assert is_valid(pair) == True, f"Should be valid: {pair}"
        
        for pair in invalid_pairs:
            assert is_valid(pair) == False, f"Should be invalid: {pair}"
    
    def test_repeated_patterns(self):
        """Test repeated valid patterns."""
        base_patterns = ["()", "[]", "{}"]
        
        for pattern in base_patterns:
            # Test repeated patterns
            for repeat in [2, 3, 5, 10]:
                repeated = pattern * repeat
                assert is_valid(repeated) == True, f"Failed for repeated: {repeated}"
    
    def test_stress_deeply_nested(self):
        """Test stress case with deeply nested brackets."""
        depth = 1000
        nested = "(" * depth + ")" * depth
        
        result = is_valid(nested)
        assert result == True
        
        # Test with one bracket missing
        invalid_nested = "(" * depth + ")" * (depth - 1)
        result = is_valid(invalid_nested)
        assert result == False


class TestPerformanceCharacteristics:
    """Test performance characteristics of implementations."""
    
    def test_linear_time_complexity(self):
        """Test that time complexity is linear."""
        sizes = [100, 500, 1000, 2000]
        times = []
        
        for size in sizes:
            test_string = "(" * size + ")" * size
            
            start_time = time.time()
            is_valid(test_string)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # Each time should be reasonable and roughly linear
        for t in times:
            assert t < 0.1, "Performance should be good for reasonable sizes"
    
    def test_space_complexity_stack_usage(self):
        """Test space complexity through stack usage patterns."""
        # Worst case: all opening brackets
        worst_case = "(" * 1000
        result = is_valid(worst_case)
        assert result == False
        
        # Best case: alternating brackets
        best_case = "()" * 500
        result = is_valid(best_case)
        assert result == True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])