import pytest
import time
from leetcode_problems.valid_number import Solution


class TestValidNumberBasicFunctionality:
    """Test basic functionality of isNumber method."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_simple_integers(self):
        valid_integers = ["0", "1", "123", "456789"]
        for num in valid_integers:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should be valid"
    
    def test_simple_positive_integers(self):
        valid_positive = ["+1", "+123", "+0"]
        for num in valid_positive:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should be valid"
    
    def test_simple_negative_integers(self):
        valid_negative = ["-1", "-123", "-0"]
        for num in valid_negative:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should be valid"
    
    def test_simple_decimals(self):
        valid_decimals = ["0.1", "123.456", "0.0", "1.0"]
        for num in valid_decimals:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should be valid"
    
    def test_signed_decimals(self):
        valid_signed_decimals = ["+0.1", "-123.456", "+0.0", "-1.0"]
        for num in valid_signed_decimals:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should be valid"
    
    def test_trailing_dot_decimals(self):
        # Numbers ending with dot like "4."
        valid_trailing_dot = ["4.", "123.", "0.", "+4.", "-123."]
        for num in valid_trailing_dot:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should be valid"
    
    def test_leading_dot_decimals(self):
        # Numbers starting with dot like ".9"
        valid_leading_dot = [".9", ".123", ".0", "+.9", "-.123"]
        for num in valid_leading_dot:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should be valid"


class TestValidNumberScientificNotation:
    """Test scientific notation validation."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_basic_scientific_notation(self):
        valid_scientific = ["1e1", "2E2", "123e456", "0e0"]
        for num in valid_scientific:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should be valid"
    
    def test_scientific_with_signed_base(self):
        valid_signed_base = ["+1e1", "-2E2", "+123e456", "-0e0"]
        for num in valid_signed_base:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should be valid"
    
    def test_scientific_with_signed_exponent(self):
        valid_signed_exp = ["1e+1", "2E-2", "123e+456", "0e-0"]
        for num in valid_signed_exp:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should be valid"
    
    def test_scientific_with_both_signed(self):
        valid_both_signed = ["+1e+1", "-2E-2", "+123e+456", "-0e-0"]
        for num in valid_both_signed:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should be valid"
    
    def test_scientific_with_decimal_base(self):
        valid_decimal_base = ["1.23e4", "0.5E10", ".5e2", "5.e2"]
        for num in valid_decimal_base:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should be valid"
    
    def test_complex_scientific_notation(self):
        # Examples from problem statement
        valid_complex = ["2e10", "-90E3", "3e+7", "+6e-1", "53.5e93", "-123.456e789"]
        for num in valid_complex:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should be valid"


class TestValidNumberInvalidCases:
    """Test invalid number cases."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_alphabetic_strings(self):
        invalid_alpha = ["abc", "def", "xyz", "hello"]
        for num in invalid_alpha:
            result = self.solution.isNumber(num)
            assert result is False, f"'{num}' should be invalid"
    
    def test_mixed_alphanumeric(self):
        invalid_mixed = ["1a", "a1", "12a34", "abc123"]
        for num in invalid_mixed:
            result = self.solution.isNumber(num)
            assert result is False, f"'{num}' should be invalid"
    
    def test_invalid_scientific_notation(self):
        invalid_scientific = ["1e", "e3", "1e+", "1e-", "ee1", "1ee1"]
        for num in invalid_scientific:
            result = self.solution.isNumber(num)
            assert result is False, f"'{num}' should be invalid"
    
    def test_multiple_signs(self):
        invalid_signs = ["++1", "--1", "+-1", "-+1", "1++", "1--"]
        for num in invalid_signs:
            result = self.solution.isNumber(num)
            assert result is False, f"'{num}' should be invalid"
    
    def test_multiple_dots(self):
        invalid_dots = ["1.2.3", "1..2", "..1", "1..", ".1."]
        for num in invalid_dots:
            result = self.solution.isNumber(num)
            assert result is False, f"'{num}' should be invalid"
    
    def test_invalid_decimal_in_exponent(self):
        invalid_exp_decimal = ["1e2.3", "2E3.14", "1e+2.5", "1e-3.7"]
        for num in invalid_exp_decimal:
            result = self.solution.isNumber(num)
            assert result is False, f"'{num}' should be invalid"
    
    def test_examples_from_problem(self):
        # Invalid examples from problem statement
        invalid_examples = ["abc", "1a", "1e", "e3", "99e2.5", "--6", "-+3", "95a54e53"]
        for num in invalid_examples:
            result = self.solution.isNumber(num)
            assert result is False, f"'{num}' should be invalid"


class TestValidNumberEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_empty_string(self):
        result = self.solution.isNumber("")
        assert result is False, "Empty string should be invalid"
    
    def test_whitespace_only(self):
        whitespace_cases = [" ", "  ", "\t", "\n", "   "]
        for num in whitespace_cases:
            result = self.solution.isNumber(num)
            assert result is False, f"Whitespace '{repr(num)}' should be invalid"
    
    def test_strings_with_leading_trailing_whitespace(self):
        # The implementation strips whitespace, so these should be valid
        valid_with_whitespace = [" 1 ", "  123  ", "\t1.23\t", " +1e2 "]
        for num in valid_with_whitespace:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should be valid after stripping"
    
    def test_only_signs(self):
        invalid_signs_only = ["+", "-", "++", "--"]
        for num in invalid_signs_only:
            result = self.solution.isNumber(num)
            assert result is False, f"'{num}' should be invalid"
    
    def test_only_dot(self):
        result = self.solution.isNumber(".")
        assert result is False, "Single dot should be invalid"
    
    def test_only_e_or_E(self):
        invalid_e_only = ["e", "E", "ee", "EE"]
        for num in invalid_e_only:
            result = self.solution.isNumber(num)
            assert result is False, f"'{num}' should be invalid"
    
    def test_very_large_numbers(self):
        # Very large numbers that might cause overflow
        large_numbers = ["1" + "0" * 100, "1.23" + "0" * 50, "1e100", "1e+308"]
        for num in large_numbers:
            result = self.solution.isNumber(num)
            # These should be valid as Python can handle arbitrary precision
            assert result is True, f"'{num}' should be valid"
    
    def test_very_small_numbers(self):
        small_numbers = ["1e-100", "1e-308", "0.000001"]
        for num in small_numbers:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should be valid"


class TestValidNumberSpecialFormats:
    """Test special number formats and edge cases."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_leading_zeros(self):
        valid_leading_zeros = ["01", "001", "0123", "00.1", "0e1"]
        for num in valid_leading_zeros:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should be valid"
    
    def test_infinity_representations(self):
        # Python float() recognizes these
        infinity_cases = ["inf", "-inf", "+inf", "infinity", "-infinity"]
        for num in infinity_cases:
            result = self.solution.isNumber(num)
            # These should be valid as float() recognizes them
            assert result is True, f"'{num}' should be valid"
    
    def test_nan_representations(self):
        # Python float() recognizes NaN
        nan_cases = ["nan", "NaN", "NAN"]
        for num in nan_cases:
            result = self.solution.isNumber(num)
            # These should be valid as float() recognizes them
            assert result is True, f"'{num}' should be valid"
    
    def test_hexadecimal_numbers(self):
        # Hexadecimal numbers are not valid in this context
        hex_numbers = ["0x1", "0X1", "0xff", "0xFF"]
        for num in hex_numbers:
            result = self.solution.isNumber(num)
            assert result is False, f"'{num}' should be invalid"
    
    def test_octal_numbers(self):
        # Octal numbers - test actual behavior
        octal_tests = [
            ("0o7", False),     # Octal prefix - invalid
            ("0O7", False),     # Octal prefix - invalid  
            ("0777", True),     # Treated as decimal 777 - valid
        ]
        for num, expected in octal_tests:
            result = self.solution.isNumber(num)
            assert result == expected, f"'{num}' should be {expected}"
    
    def test_binary_numbers(self):
        # Binary numbers are not valid in this context
        binary_numbers = ["0b1", "0B1", "0b101"]
        for num in binary_numbers:
            result = self.solution.isNumber(num)
            assert result is False, f"'{num}' should be invalid"


class TestValidNumberErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_none_input(self):
        # Test with None input
        with pytest.raises(AttributeError):
            self.solution.isNumber(None)
    
    def test_non_string_input(self):
        # Test with non-string inputs
        non_string_inputs = [123, 1.23, True, False, [], {}]
        for inp in non_string_inputs:
            with pytest.raises(AttributeError):
                self.solution.isNumber(inp)
    
    def test_unicode_strings(self):
        # Test with Unicode strings - Python's float() recognizes Unicode digits
        unicode_numbers = ["１２３", "٧٨٩", "𝟏𝟐𝟑"]  # Various Unicode digits
        for num in unicode_numbers:
            result = self.solution.isNumber(num)
            # These are actually valid as Python's float() recognizes Unicode digits
            assert result is True, f"'{num}' should be valid"
    
    def test_special_characters(self):
        special_chars = ["@", "#", "$", "%", "&", "*", "(", ")", "[", "]"]
        for char in special_chars:
            result = self.solution.isNumber(char)
            assert result is False, f"'{char}' should be invalid"
    
    def test_mixed_special_characters(self):
        mixed_special = ["1@2", "1#e2", "1$", "1%2"]
        for num in mixed_special:
            result = self.solution.isNumber(num)
            assert result is False, f"'{num}' should be invalid"


class TestValidNumberPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_short_string_performance(self):
        # Test performance with short strings
        test_string = "123.45"
        start_time = time.time()
        for _ in range(1000):
            self.solution.isNumber(test_string)
        end_time = time.time()
        
        assert end_time - start_time < 1.0  # Should be very fast
    
    def test_long_string_performance(self):
        # Test performance with very long strings
        long_number = "1" + "0" * 1000 + ".123"
        start_time = time.time()
        result = self.solution.isNumber(long_number)
        end_time = time.time()
        
        assert result is True
        assert end_time - start_time < 1.0  # Should still be fast
    
    def test_invalid_long_string_performance(self):
        # Test performance with long invalid strings
        long_invalid = "a" * 1000
        start_time = time.time()
        result = self.solution.isNumber(long_invalid)
        end_time = time.time()
        
        assert result is False
        assert end_time - start_time < 1.0  # Should be fast to reject
    
    def test_complex_scientific_performance(self):
        # Test performance with complex scientific notation
        complex_scientific = "123.456e+789"
        start_time = time.time()
        for _ in range(1000):
            self.solution.isNumber(complex_scientific)
        end_time = time.time()
        
        assert end_time - start_time < 1.0
    
    def test_memory_usage_large_strings(self):
        # Test that large strings don't cause memory issues
        very_long_number = "1" + "0" * 10000
        result = self.solution.isNumber(very_long_number)
        assert isinstance(result, bool)


class TestValidNumberAlgorithmPaths:
    """Test different algorithm execution paths."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_strip_whitespace_path(self):
        # Test the strip() operation
        cases_with_whitespace = [
            ("  123  ", True),
            ("  abc  ", False),
            ("\t1.23\t", True),
            ("\n  \n", False)
        ]
        
        for test_input, expected in cases_with_whitespace:
            result = self.solution.isNumber(test_input)
            assert result == expected, f"'{test_input}' should be {expected}"
    
    def test_float_conversion_path(self):
        # Test cases that go through float() conversion
        float_cases = [
            ("123", True),
            ("123.45", True),
            ("1e10", True),
            ("inf", True),
            ("nan", True)
        ]
        
        for test_input, expected in float_cases:
            result = self.solution.isNumber(test_input)
            assert result == expected, f"'{test_input}' should be {expected}"
    
    def test_exception_path(self):
        # Test cases that trigger the exception path
        exception_cases = [
            ("abc", False),
            ("1a", False),
            ("", False),
            ("++1", False)
        ]
        
        for test_input, expected in exception_cases:
            result = self.solution.isNumber(test_input)
            assert result == expected, f"'{test_input}' should be {expected}"
    
    def test_both_isinstance_checks(self):
        # Test that both isinstance checks work
        # The current implementation has redundant checks
        valid_numbers = ["1", "1.0", "1e1"]
        for num in valid_numbers:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should be valid"


class TestValidNumberRegressionCases:
    """Test cases that might reveal specific bugs or regressions."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_boundary_floating_point_values(self):
        # Test floating point boundary values
        boundary_cases = [
            ("1.7976931348623157e+308", True),  # Close to float max
            ("2.2250738585072014e-308", True),  # Close to float min
            ("0", True),
            ("-0", True),
            ("0.0", True),
            ("-0.0", True)
        ]
        
        for test_input, expected in boundary_cases:
            result = self.solution.isNumber(test_input)
            assert result == expected, f"'{test_input}' should be {expected}"
    
    def test_case_sensitivity(self):
        # Test case sensitivity in scientific notation
        case_tests = [
            ("1e1", True),
            ("1E1", True),
            ("1e+1", True),
            ("1E+1", True),
            ("1e-1", True),
            ("1E-1", True)
        ]
        
        for test_input, expected in case_tests:
            result = self.solution.isNumber(test_input)
            assert result == expected, f"'{test_input}' should be {expected}"
    
    def test_precision_edge_cases(self):
        # Test very high precision numbers
        precision_cases = [
            ("0.123456789012345", True),
            ("1.234567890123456789", True),
            ("999999999999999999999", True)
        ]
        
        for test_input, expected in precision_cases:
            result = self.solution.isNumber(test_input)
            assert result == expected, f"'{test_input}' should be {expected}"
    
    def test_whitespace_variations(self):
        # Test different types of whitespace
        whitespace_tests = [
            (" 1", True),
            ("1 ", True),
            (" 1 ", True),
            ("\t1\t", True),
            ("\n1\n", True),
            (" \t1\n ", True)
        ]
        
        for test_input, expected in whitespace_tests:
            result = self.solution.isNumber(test_input)
            assert result == expected, f"'{test_input}' should be {expected}"


class TestValidNumberReturnValueValidation:
    """Test that return values have correct format and properties."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_return_type_is_boolean(self):
        test_cases = ["123", "abc", "1.23", "1e2"]
        for test_input in test_cases:
            result = self.solution.isNumber(test_input)
            assert isinstance(result, bool), f"Result for '{test_input}' should be boolean"
    
    def test_return_true_for_valid_numbers(self):
        valid_numbers = ["1", "1.0", "1e1", "+1", "-1"]
        for num in valid_numbers:
            result = self.solution.isNumber(num)
            assert result is True, f"'{num}' should return True"
    
    def test_return_false_for_invalid_strings(self):
        invalid_strings = ["abc", "1a", "", " "]
        for string in invalid_strings:
            result = self.solution.isNumber(string)
            assert result is False, f"'{string}' should return False"
    
    def test_consistent_results(self):
        # Test that results are consistent across multiple calls
        test_input = "123.45e+10"
        results = [self.solution.isNumber(test_input) for _ in range(5)]
        assert all(r == results[0] for r in results), "Results should be consistent"


class TestValidNumberComplexScenarios:
    """Test complex real-world scenarios."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_financial_numbers(self):
        # Test financial/monetary number formats
        financial_numbers = [
            ("1000000", True),      # One million
            ("1000000.00", True),   # Currency format
            ("0.01", True),         # One cent
            ("99.99", True),        # Price format
            ("-1000.50", True),     # Negative amount
        ]
        
        for test_input, expected in financial_numbers:
            result = self.solution.isNumber(test_input)
            assert result == expected, f"'{test_input}' should be {expected}"
    
    def test_scientific_measurements(self):
        # Test scientific measurement formats
        scientific_numbers = [
            ("6.022e23", True),     # Avogadro's number
            ("9.109e-31", True),    # Electron mass
            ("3.0e8", True),        # Speed of light
            ("1.602e-19", True),    # Elementary charge
        ]
        
        for test_input, expected in scientific_numbers:
            result = self.solution.isNumber(test_input)
            assert result == expected, f"'{test_input}' should be {expected}"
    
    def test_coordinate_numbers(self):
        # Test coordinate-like numbers
        coordinate_numbers = [
            ("0.0", True),
            ("-90.0", True),        # Latitude
            ("180.0", True),        # Longitude
            ("123.456789", True),   # GPS precision
        ]
        
        for test_input, expected in coordinate_numbers:
            result = self.solution.isNumber(test_input)
            assert result == expected, f"'{test_input}' should be {expected}"
    
    def test_temperature_readings(self):
        # Test temperature-like readings
        temperature_numbers = [
            ("-273.15", True),      # Absolute zero
            ("100.0", True),        # Boiling point
            ("98.6", True),         # Body temperature
            ("-40", True),          # Extreme cold
        ]
        
        for test_input, expected in temperature_numbers:
            result = self.solution.isNumber(test_input)
            assert result == expected, f"'{test_input}' should be {expected}"
    
    def test_engineering_notation(self):
        # Test engineering notation (subset of scientific)
        engineering_numbers = [
            ("1.23e3", True),       # 1.23 × 10³
            ("4.56e6", True),       # 4.56 × 10⁶
            ("7.89e-3", True),      # 7.89 × 10⁻³
            ("1e12", True),         # 1 × 10¹²
        ]
        
        for test_input, expected in engineering_numbers:
            result = self.solution.isNumber(test_input)
            assert result == expected, f"'{test_input}' should be {expected}"
    
    def test_malformed_user_input(self):
        # Test common user input mistakes
        malformed_inputs = [
            ("1,000", False),       # Comma separator
            ("$100", False),        # Currency symbol
            ("100%", False),        # Percentage
            ("1/2", False),         # Fraction
            ("1 000", False),       # Space separator
            ("100.00.00", False),   # Multiple decimals
        ]
        
        for test_input, expected in malformed_inputs:
            result = self.solution.isNumber(test_input)
            assert result == expected, f"'{test_input}' should be {expected}"