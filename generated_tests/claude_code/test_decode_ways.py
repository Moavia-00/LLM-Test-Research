import pytest
import time
from leetcode_problems.decode_ways import Solution


class TestDecodeWaysBasic:
    """Test basic functionality of decode ways algorithm"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_empty_string(self):
        """Test empty string returns 0"""
        result = self.solution.numDecodings("")
        assert result == 0
    
    def test_none_input(self):
        """Test None input returns 0"""
        result = self.solution.numDecodings(None)
        assert result == 0
    
    def test_single_digit_valid(self):
        """Test single valid digit returns 1"""
        for digit in "123456789":
            result = self.solution.numDecodings(digit)
            assert result == 1, f"Failed for digit {digit}"
    
    def test_single_digit_zero(self):
        """Test single zero digit returns 0"""
        result = self.solution.numDecodings("0")
        assert result == 0
    
    def test_two_digits_both_valid_separately(self):
        """Test two digits that are both valid when decoded separately"""
        result = self.solution.numDecodings("12")
        assert result == 2  # Can be decoded as "1,2" or "12"
    
    def test_two_digits_combined_invalid(self):
        """Test two digits where combined value > 26"""
        result = self.solution.numDecodings("27")
        assert result == 1  # Can only be decoded as "2,7"
    
    def test_two_digits_with_zero(self):
        """Test two digits where second is zero"""
        result = self.solution.numDecodings("10")
        assert result == 1  # Can only be decoded as "10"
        
        result = self.solution.numDecodings("20")
        assert result == 1  # Can only be decoded as "20"
    
    def test_basic_example_from_leetcode(self):
        """Test basic examples from LeetCode problem"""
        result = self.solution.numDecodings("12")
        assert result == 2
        
        result = self.solution.numDecodings("226")
        assert result == 3  # "2,2,6", "22,6", "2,26"
        
        result = self.solution.numDecodings("06")
        assert result == 0  # Invalid due to leading zero


class TestDecodeWaysEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_leading_zero_returns_zero(self):
        """Test strings starting with zero return 0"""
        test_cases = ["0", "01", "012", "0123"]
        for case in test_cases:
            result = self.solution.numDecodings(case)
            assert result == 0, f"Failed for case {case}"
    
    def test_zero_in_middle_invalid_position(self):
        """Test zero in middle that cannot form valid two-digit number"""
        result = self.solution.numDecodings("102")
        assert result == 1  # "10,2"
        
        result = self.solution.numDecodings("1203")
        assert result == 1  # "12,0,3" is invalid, only "1,20,3"
    
    def test_consecutive_zeros(self):
        """Test strings with consecutive zeros"""
        result = self.solution.numDecodings("100")
        assert result == 0  # Invalid: cannot decode "00"
        
        result = self.solution.numDecodings("1001")
        assert result == 0  # Invalid: cannot decode "00"
    
    def test_boundary_two_digit_numbers(self):
        """Test boundary cases for two-digit decoding (10, 26, 27)"""
        # Valid boundaries
        result = self.solution.numDecodings("10")
        assert result == 1
        
        result = self.solution.numDecodings("26")
        assert result == 2  # Can be "2,6" or "26"
        
        # Invalid boundary
        result = self.solution.numDecodings("27")
        assert result == 1  # Only "2,7"
        
        result = self.solution.numDecodings("30")
        assert result == 0  # Invalid: "30" > 26 and "0" invalid
    
    def test_all_valid_two_digit_combinations(self):
        """Test all valid two-digit combinations (10-26)"""
        valid_pairs = [f"{i}" for i in range(10, 27)]
        for pair in valid_pairs:
            result = self.solution.numDecodings(pair)
            if pair.endswith('0'):
                assert result == 1, f"Failed for valid pair {pair}"  # Only one way: as two-digit
            else:
                assert result == 2, f"Failed for valid pair {pair}"  # Two ways: separate or combined
    
    def test_invalid_two_digit_combinations(self):
        """Test invalid two-digit combinations"""
        # Numbers > 26
        invalid_pairs = [f"{i}" for i in range(27, 100)]
        for pair in invalid_pairs:
            if '0' not in pair:  # Skip pairs with zeros (different edge case)
                result = self.solution.numDecodings(pair)
                assert result == 1, f"Should decode as separate digits for {pair}"


class TestDecodeWaysComplex:
    """Test complex strings with multiple decode possibilities"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_three_digits_all_combinations(self):
        """Test three-digit strings with various decode possibilities"""
        result = self.solution.numDecodings("111")
        assert result == 3  # "1,1,1", "11,1", "1,11"
        
        result = self.solution.numDecodings("123")
        assert result == 3  # "1,2,3", "12,3", "1,23"
        
        result = self.solution.numDecodings("321")
        assert result == 2  # "3,2,1" and "3,21"
    
    def test_fibonacci_pattern(self):
        """Test strings that follow Fibonacci-like pattern"""
        result = self.solution.numDecodings("1111")
        assert result == 5  # Should follow Fibonacci sequence
        
        result = self.solution.numDecodings("11111")
        assert result == 8  # Should follow Fibonacci sequence
    
    def test_alternating_valid_invalid(self):
        """Test strings with alternating valid/invalid two-digit combinations"""
        result = self.solution.numDecodings("1234")
        assert result == 3  # "1,2,3,4", "12,3,4", "1,23,4"
        
        result = self.solution.numDecodings("2345")
        assert result == 2  # "2,3,4,5", "23,4,5"
    
    def test_mixed_with_zeros(self):
        """Test complex strings with zeros in various positions"""
        result = self.solution.numDecodings("2101")
        assert result == 1  # "2,10,1"
        
        result = self.solution.numDecodings("1206")
        assert result == 1  # "1,20,6"
        
        result = self.solution.numDecodings("12060")
        assert result == 0  # Invalid: ends with "60" > 26 and "0"


class TestDecodeWaysSpecialPatterns:
    """Test special patterns and sequences"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_all_ones(self):
        """Test strings of all ones"""
        # This should follow Fibonacci pattern: 1,1,2,3,5,8,13...
        test_cases = [
            ("1", 1),
            ("11", 2),
            ("111", 3),
            ("1111", 5),
            ("11111", 8),
            ("111111", 13)
        ]
        for string, expected in test_cases:
            result = self.solution.numDecodings(string)
            assert result == expected, f"Failed for {string}: got {result}, expected {expected}"
    
    def test_all_twos(self):
        """Test strings of all twos"""
        test_cases = [
            ("2", 1),
            ("22", 2),  # "2,2" or "22"
            ("222", 3), # "2,2,2", "22,2", "2,22"
            ("2222", 5)
        ]
        for string, expected in test_cases:
            result = self.solution.numDecodings(string)
            assert result == expected, f"Failed for {string}: got {result}, expected {expected}"
    
    def test_descending_sequence(self):
        """Test descending digit sequences"""
        result = self.solution.numDecodings("987654321")
        # Can combine some adjacent digits (like "21" at the end)
        assert result == 2
    
    def test_ascending_sequence(self):
        """Test ascending digit sequences"""
        result = self.solution.numDecodings("123456789")
        # Multiple ways due to valid two-digit combinations
        assert result > 1


class TestDecodeWaysErrorHandling:
    """Test error handling and invalid inputs"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_non_string_input_handling(self):
        """Test handling of non-string inputs"""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.numDecodings(123)
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.numDecodings([1, 2, 3])
    
    def test_string_with_non_digits(self):
        """Test strings containing non-digit characters"""
        with pytest.raises((ValueError, TypeError)):
            self.solution.numDecodings("12a34")
        
        with pytest.raises((ValueError, TypeError)):
            self.solution.numDecodings("1.23")
        
        with pytest.raises((ValueError, TypeError)):
            self.solution.numDecodings("12-34")
    
    def test_very_large_digits(self):
        """Test behavior with very large digit combinations"""
        # These should be treated as separate digits
        result = self.solution.numDecodings("99")
        assert result == 1  # Only "9,9"
        
        result = self.solution.numDecodings("88")
        assert result == 1  # Only "8,8"


class TestDecodeWaysPerformance:
    """Test performance with various input sizes"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_medium_length_string_performance(self):
        """Test performance with medium-length strings"""
        # Test with 50-character string
        test_string = "1" * 50
        start_time = time.time()
        result = self.solution.numDecodings(test_string)
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 0.1
        assert result > 0  # Should have valid decodings
    
    def test_long_string_performance(self):
        """Test performance with long strings"""
        # Test with 100-character string
        test_string = "1" * 100
        start_time = time.time()
        result = self.solution.numDecodings(test_string)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 1.0
        assert result > 0  # Should have valid decodings
    
    def test_worst_case_performance(self):
        """Test performance with worst-case input pattern"""
        # Pattern that maximizes DP computations
        test_string = "12" * 25  # 50 characters of alternating pattern
        start_time = time.time()
        result = self.solution.numDecodings(test_string)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 0.5
        assert result > 0
    
    def test_performance_with_zeros(self):
        """Test performance with strings containing zeros"""
        test_string = "102030405060708090"
        start_time = time.time()
        result = self.solution.numDecodings(test_string)
        end_time = time.time()
        
        # Should complete quickly even with early termination conditions
        assert end_time - start_time < 0.1


class TestDecodeWaysBoundaryConditions:
    """Test boundary conditions and limits"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_single_character_boundaries(self):
        """Test all single character inputs"""
        for i in range(10):
            char = str(i)
            result = self.solution.numDecodings(char)
            if i == 0:
                assert result == 0, f"Failed for {char}"
            else:
                assert result == 1, f"Failed for {char}"
    
    def test_two_digit_boundaries_systematic(self):
        """Test all two-digit combinations systematically"""
        for i in range(10, 100):
            two_digit = str(i)
            result = self.solution.numDecodings(two_digit)
            
            if two_digit[0] == '0':
                # Starts with zero - should be 0
                assert result == 0, f"Failed for {two_digit}"
            elif int(two_digit) <= 26:
                # Valid two-digit decode
                if two_digit[1] == '0':
                    assert result == 1, f"Failed for {two_digit}"  # Only one way
                else:
                    assert result == 2, f"Failed for {two_digit}"  # Two ways: separate or combined
            else:
                # Can only decode as separate digits
                if two_digit[1] == '0':
                    assert result == 0, f"Failed for {two_digit}"  # Invalid "X0" where X > 2
                else:
                    assert result == 1, f"Failed for {two_digit}"
    
    def test_edge_case_sequences(self):
        """Test specific edge case sequences"""
        edge_cases = [
            ("101", 1),    # "10,1"
            ("110", 1),    # "11,0" - invalid, only "1,10"
            ("210", 1),    # "21,0" - invalid, only "2,10"
            ("301", 0),    # Invalid: "30" > 26 and can't start with "0"
            ("1010", 1),   # "10,10"
            ("2020", 1),   # "20,20"
            ("3030", 0),   # Invalid: "30" > 26
        ]
        
        for string, expected in edge_cases:
            result = self.solution.numDecodings(string)
            assert result == expected, f"Failed for {string}: got {result}, expected {expected}"


class TestDecodeWaysRegressionTests:
    """Regression tests for common bugs and edge cases"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_dp_array_initialization(self):
        """Test that DP array is properly initialized for different lengths"""
        # Single character
        result = self.solution.numDecodings("5")
        assert result == 1
        
        # Two characters
        result = self.solution.numDecodings("15")
        assert result == 2
        
        # Three characters
        result = self.solution.numDecodings("155")
        assert result == 2  # "1,5,5" and "15,5"
    
    def test_off_by_one_errors(self):
        """Test potential off-by-one errors in indexing"""
        test_cases = [
            "1",      # Length 1
            "12",     # Length 2
            "123",    # Length 3
            "1234",   # Length 4
        ]
        
        for case in test_cases:
            try:
                result = self.solution.numDecodings(case)
                assert result >= 0, f"Negative result for {case}"
            except IndexError:
                pytest.fail(f"IndexError for case {case}")
    
    def test_integer_conversion_edge_cases(self):
        """Test edge cases in integer conversion"""
        # Test cases that might cause integer conversion issues
        result = self.solution.numDecodings("09")
        assert result == 0  # Leading zero
        
        result = self.solution.numDecodings("90")
        assert result == 0  # "90" > 26 and ends with "0"


# Parametrized tests for systematic coverage
class TestDecodeWaysParametrized:
    """Parametrized tests for systematic coverage"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    @pytest.mark.parametrize("string,expected", [
        ("1", 1),
        ("12", 2),
        ("123", 3),
        ("226", 3),
        ("0", 0),
        ("10", 1),
        ("101", 1),
        ("111", 3),
        ("27", 1),
        ("100", 0),
        ("", 0),
    ])
    def test_known_cases_systematically(self, string, expected):
        """Test known cases systematically using parametrization"""
        result = self.solution.numDecodings(string)
        assert result == expected, f"Failed for '{string}': got {result}, expected {expected}"
    
    @pytest.mark.parametrize("invalid_input", [
        "01", "02", "03", "04", "05", "06", "07", "08", "09",
        "00", "000", "0000"
    ])
    def test_invalid_inputs_systematically(self, invalid_input):
        """Test invalid inputs systematically"""
        result = self.solution.numDecodings(invalid_input)
        assert result == 0, f"Should return 0 for invalid input '{invalid_input}'"
    
    @pytest.mark.parametrize("length", [1, 2, 3, 5, 10, 15, 20])
    def test_fibonacci_pattern_lengths(self, length):
        """Test Fibonacci pattern with various lengths"""
        test_string = "1" * length
        result = self.solution.numDecodings(test_string)
        assert result > 0, f"Should have valid decodings for length {length}"
        
        # For strings of all 1s, result should follow Fibonacci sequence
        if length <= 6:
            fibonacci = [1, 1, 2, 3, 5, 8, 13]
            assert result == fibonacci[length], f"Fibonacci mismatch for length {length}"