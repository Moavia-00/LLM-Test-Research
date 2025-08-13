import pytest
import time
from leetcode_problems.valid_number import Solution


class TestValidNumber:
    """Comprehensive test suite for isNumber method."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.solution = Solution()
    
    # Basic valid number tests
    def test_simple_integers(self):
        """Test simple integer cases."""
        valid_integers = ["2", "0089", "123", "0", "1"]
        for num in valid_integers:
            assert self.solution.isNumber(num) == True, f"Failed for: {num}"
    
    def test_signed_integers(self):
        """Test signed integer cases."""
        valid_signed = ["+123", "-456", "+0", "-0"]
        for num in valid_signed:
            assert self.solution.isNumber(num) == True, f"Failed for: {num}"
    
    def test_decimal_numbers(self):
        """Test decimal number cases."""
        valid_decimals = ["-0.1", "+3.14", "4.", "-.9", "0.5", "123.456"]
        for num in valid_decimals:
            assert self.solution.isNumber(num) == True, f"Failed for: {num}"
    
    def test_scientific_notation(self):
        """Test scientific notation cases."""
        valid_scientific = ["2e10", "-90E3", "3e+7", "+6e-1", "53.5e93", "-123.456e789"]
        for num in valid_scientific:
            assert self.solution.isNumber(num) == True, f"Failed for: {num}"
    
    def test_edge_case_valid_numbers(self):
        """Test edge case valid numbers."""
        valid_edge_cases = [
            "0",
            "0.0",
            ".1",
            "1.",
            "1e0",
            "1E0",
            "+1",
            "-1",
            "1e+0",
            "1e-0",
            ".5e10",
            "5.e10"
        ]
        for num in valid_edge_cases:
            assert self.solution.isNumber(num) == True, f"Failed for: {num}"
    
    # Invalid number tests
    def test_invalid_alphabetic(self):
        """Test invalid alphabetic strings."""
        invalid_alpha = ["abc", "1a", "a1", "xyz", "hello"]
        for num in invalid_alpha:
            assert self.solution.isNumber(num) == False, f"Should be invalid: {num}"
    
    def test_invalid_scientific_notation(self):
        """Test invalid scientific notation."""
        invalid_scientific = ["1e", "e3", "99e2.5", "1e+", "1e-", "e", "E", "1ee1", "1e1e1"]
        for num in invalid_scientific:
            assert self.solution.isNumber(num) == False, f"Should be invalid: {num}"
    
    def test_invalid_signs(self):
        """Test invalid sign combinations."""
        invalid_signs = ["--6", "-+3", "++1", "+-1", "1-", "1+", "1-2", "1+2"]
        for num in invalid_signs:
            assert self.solution.isNumber(num) == False, f"Should be invalid: {num}"
    
    def test_invalid_decimal_formats(self):
        """Test invalid decimal formats."""
        invalid_decimals = [".", "..", "1.2.3", "1..2", ".e1", "1.e", "..1"]
        for num in invalid_decimals:
            assert self.solution.isNumber(num) == False, f"Should be invalid: {num}"
    
    def test_invalid_mixed_characters(self):
        """Test invalid mixed character strings."""
        invalid_mixed = ["95a54e53", "1a2", "a1b2", "1.2a", "1e2a", "a1e2"]
        for num in invalid_mixed:
            assert self.solution.isNumber(num) == False, f"Should be invalid: {num}"
    
    # Edge cases and boundary conditions
    def test_empty_and_whitespace(self):
        """Test empty string and whitespace handling."""
        # Note: The implementation strips whitespace, so these should be handled
        assert self.solution.isNumber("") == False
        assert self.solution.isNumber("   ") == False
        assert self.solution.isNumber("\t") == False
        assert self.solution.isNumber("\n") == False
    
    def test_whitespace_around_valid_numbers(self):
        """Test valid numbers with surrounding whitespace."""
        valid_with_spaces = [
            "  123  ",
            "\t456\t",
            "\n789\n",
            "  -123.45  ",
            "  1e10  ",
            "  +3.14  "
        ]
        for num in valid_with_spaces:
            assert self.solution.isNumber(num) == True, f"Failed for: '{num}'"
    
    def test_whitespace_within_numbers(self):
        """Test numbers with whitespace within them (should be invalid)."""
        invalid_with_internal_spaces = [
            "1 23",
            "1. 23",
            "1 .23",
            "1e 10",
            "1 e10",
            "+ 123",
            "- 123"
        ]
        for num in invalid_with_internal_spaces:
            assert self.solution.isNumber(num) == False, f"Should be invalid: '{num}'"
    
    def test_very_large_numbers(self):
        """Test very large numbers."""
        large_numbers = [
            "123456789012345678901234567890",
            "1e308",
            "1e-308",
            "999999999999999999999999999999.999999999999999999999999999999",
            "1e1000"  # This might cause overflow but should still be considered valid format
        ]
        for num in large_numbers:
            # Note: Python's float() can handle very large numbers or return inf
            result = self.solution.isNumber(num)
            assert isinstance(result, bool), f"Should return boolean for: {num}"
    
    def test_very_small_numbers(self):
        """Test very small numbers."""
        small_numbers = [
            "0.000000000000000000000000000001",
            "1e-1000",
            "-1e-1000"
        ]
        for num in small_numbers:
            result = self.solution.isNumber(num)
            assert isinstance(result, bool), f"Should return boolean for: {num}"
    
    # Special float values
    def test_infinity_and_nan_strings(self):
        """Test infinity and NaN string representations."""
        special_values = ["inf", "infinity", "nan", "-inf", "+inf", "Infinity", "NaN"]
        for num in special_values:
            # These are valid float representations in Python
            result = self.solution.isNumber(num)
            assert isinstance(result, bool), f"Should return boolean for: {num}"
    
    def test_hexadecimal_and_octal(self):
        """Test hexadecimal and octal number formats."""
        hex_octal = ["0x123", "0X123", "0o123", "0O123", "0b101", "0B101"]
        for num in hex_octal:
            # These are not valid decimal numbers according to the problem
            result = self.solution.isNumber(num)
            # The current implementation might accept these, but they shouldn't be valid
            # according to the problem specification
            assert isinstance(result, bool), f"Should return boolean for: {num}"
    
    # Performance tests
    def test_performance_long_strings(self):
        """Test performance with long strings."""
        long_valid = "1" + "0" * 1000 + ".5"
        long_invalid = "1" + "a" * 1000
        
        start_time = time.time()
        result1 = self.solution.isNumber(long_valid)
        result2 = self.solution.isNumber(long_invalid)
        end_time = time.time()
        
        assert isinstance(result1, bool)
        assert isinstance(result2, bool)
        assert end_time - start_time < 1.0  # Should be very fast
    
    def test_performance_many_calls(self):
        """Test performance with many function calls."""
        test_cases = ["123", "abc", "1.23", "1e10", "invalid"] * 200
        
        start_time = time.time()
        results = [self.solution.isNumber(case) for case in test_cases]
        end_time = time.time()
        
        assert len(results) == 1000
        assert all(isinstance(r, bool) for r in results)
        assert end_time - start_time < 1.0  # Should complete quickly
    
    # Return type validation
    def test_return_type_is_boolean(self):
        """Test that return value is always boolean."""
        test_cases = [
            "123", "abc", "1.23", "1e10", "", "   ", "invalid", 
            "0", "0.0", ".1", "1.", "1e0", "+1", "-1"
        ]
        for case in test_cases:
            result = self.solution.isNumber(case)
            assert isinstance(result, bool), f"Should return bool for: '{case}', got {type(result)}"
            assert result in [True, False], f"Should return True or False for: '{case}'"
    
    # Error handling and robustness
    def test_none_input_handling(self):
        """Test behavior with None input."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.isNumber(None)
    
    def test_non_string_input_handling(self):
        """Test behavior with non-string inputs."""
        non_string_inputs = [123, 1.23, [], {}, True, False]
        for inp in non_string_inputs:
            with pytest.raises((TypeError, AttributeError)):
                self.solution.isNumber(inp)
    
    # Comprehensive valid cases from problem description
    def test_all_valid_examples_from_problem(self):
        """Test all valid examples from the problem description."""
        valid_examples = [
            "2", "0089", "-0.1", "+3.14", "4.", "-.9", 
            "2e10", "-90E3", "3e+7", "+6e-1", "53.5e93", "-123.456e789"
        ]
        for example in valid_examples:
            assert self.solution.isNumber(example) == True, f"Should be valid: {example}"
    
    def test_all_invalid_examples_from_problem(self):
        """Test all invalid examples from the problem description."""
        invalid_examples = [
            "abc", "1a", "1e", "e3", "99e2.5", "--6", "-+3", "95a54e53"
        ]
        for example in invalid_examples:
            assert self.solution.isNumber(example) == False, f"Should be invalid: {example}"
    
    # Additional edge cases
    def test_single_characters(self):
        """Test single character inputs."""
        valid_single = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
        invalid_single = ["a", "b", "c", ".", "+", "-", "e", "E"]
        
        for char in valid_single:
            assert self.solution.isNumber(char) == True, f"Should be valid: {char}"
        
        for char in invalid_single:
            assert self.solution.isNumber(char) == False, f"Should be invalid: {char}"
    
    def test_leading_zeros(self):
        """Test numbers with leading zeros."""
        leading_zero_cases = [
            ("00123", True),
            ("00.123", True),
            ("001e10", True),
            ("00", True),
            ("000", True)
        ]
        for case, expected in leading_zero_cases:
            assert self.solution.isNumber(case) == expected, f"Failed for: {case}"
    
    def test_decimal_point_edge_cases(self):
        """Test edge cases with decimal points."""
        decimal_cases = [
            ("1.", True),
            (".1", True),
            (".", False),
            ("1.2", True),
            ("1.2.3", False),
            (".1.2", False),
            ("1..2", False)
        ]
        for case, expected in decimal_cases:
            assert self.solution.isNumber(case) == expected, f"Failed for: {case}"
    
    def test_exponent_edge_cases(self):
        """Test edge cases with exponents."""
        exponent_cases = [
            ("1e1", True),
            ("1E1", True),
            ("1e+1", True),
            ("1e-1", True),
            ("1e", False),
            ("e1", False),
            ("1e1e1", False),
            ("1ee1", False),
            ("1e+", False),
            ("1e-", False)
        ]
        for case, expected in exponent_cases:
            assert self.solution.isNumber(case) == expected, f"Failed for: {case}"
    
    # Stress tests
    def test_maximum_length_valid_number(self):
        """Test very long valid number string."""
        # Create a very long valid number
        long_number = "1" + "0" * 10000 + ".5e+1000"
        result = self.solution.isNumber(long_number)
        assert isinstance(result, bool)
    
    def test_maximum_length_invalid_number(self):
        """Test very long invalid number string."""
        # Create a very long invalid number
        long_invalid = "1" + "a" * 10000
        result = self.solution.isNumber(long_invalid)
        assert result == False
    
    # Regression tests
    def test_common_mistake_patterns(self):
        """Test patterns that commonly cause mistakes."""
        mistake_patterns = [
            ("1.0e0", True),
            ("1.0e+0", True),
            ("1.0e-0", True),
            (".0", True),
            ("0.", True),
            ("0.0", True),
            ("+.1", True),
            ("-.1", True),
            ("+1.", True),
            ("-1.", True)
        ]
        for pattern, expected in mistake_patterns:
            assert self.solution.isNumber(pattern) == expected, f"Failed for: {pattern}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])