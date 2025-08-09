import pytest
from leetcode_problems.decode_ways import Solution


class TestNumDecodings:
    """Test suite for the numDecodings method with comprehensive coverage."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_single_digit_valid(self):
        """Test single valid digit returns 1."""
        assert self.solution.numDecodings("1") == 1
        assert self.solution.numDecodings("9") == 1
    
    def test_two_digits_both_valid(self):
        """Test two digits where both single and combined are valid."""
        assert self.solution.numDecodings("12") == 2  # "1,2" or "12"
        assert self.solution.numDecodings("26") == 2  # "2,6" or "26"
    
    def test_two_digits_only_single_valid(self):
        """Test two digits where only single digits are valid."""
        assert self.solution.numDecodings("27") == 1  # only "2,7"
        assert self.solution.numDecodings("99") == 1  # only "9,9"
    
    def test_basic_three_digits(self):
        """Test basic three digit combinations."""
        assert self.solution.numDecodings("111") == 3  # "1,1,1", "11,1", "1,11"
        assert self.solution.numDecodings("123") == 3  # "1,2,3", "12,3", "1,23"
        assert self.solution.numDecodings("226") == 3  # "2,2,6", "22,6", "2,26"
    
    # Edge cases and boundary conditions
    def test_empty_string(self):
        """Test empty string returns 0."""
        assert self.solution.numDecodings("") == 0
    
    def test_none_input(self):
        """Test None input returns 0."""
        assert self.solution.numDecodings(None) == 0
    
    def test_starts_with_zero(self):
        """Test strings starting with zero return 0."""
        assert self.solution.numDecodings("0") == 0
        assert self.solution.numDecodings("01") == 0
        assert self.solution.numDecodings("012") == 0
    
    def test_zero_in_middle_invalid(self):
        """Test strings with invalid zero placement."""
        assert self.solution.numDecodings("30") == 0  # "30" is invalid
        assert self.solution.numDecodings("40") == 0  # "40" is invalid
        assert self.solution.numDecodings("1230") == 0  # ends with invalid "30"
    
    def test_zero_in_middle_valid(self):
        """Test strings with valid zero placement."""
        assert self.solution.numDecodings("10") == 1  # "10" is valid
        assert self.solution.numDecodings("20") == 1  # "20" is valid
        assert self.solution.numDecodings("1020") == 1  # "10,20"
        assert self.solution.numDecodings("2010") == 1  # "20,10"
    
    def test_boundary_values_26_27(self):
        """Test boundary values around 26/27."""
        assert self.solution.numDecodings("26") == 2  # "2,6" or "26"
        assert self.solution.numDecodings("27") == 1  # only "2,7"
        assert self.solution.numDecodings("126") == 3  # "1,2,6", "12,6", "1,26"
        assert self.solution.numDecodings("127") == 2  # "1,2,7", "12,7"
    
    def test_consecutive_zeros(self):
        """Test strings with consecutive zeros."""
        assert self.solution.numDecodings("100") == 0  # "10,0" invalid
        assert self.solution.numDecodings("1000") == 0  # multiple invalid zeros
    
    def test_alternating_valid_invalid(self):
        """Test alternating valid/invalid patterns."""
        assert self.solution.numDecodings("1010") == 1  # "10,10"
        assert self.solution.numDecodings("2020") == 1  # "20,20"
        assert self.solution.numDecodings("1030") == 0  # "10,30" - 30 invalid
    
    # Complex scenarios
    def test_long_valid_sequence(self):
        """Test longer sequences with multiple valid decodings."""
        assert self.solution.numDecodings("1111") == 5
        assert self.solution.numDecodings("11111") == 8
        assert self.solution.numDecodings("1212") == 5
    
    def test_mixed_valid_invalid_long(self):
        """Test longer sequences with mixed valid/invalid combinations."""
        assert self.solution.numDecodings("12120") == 3  # ends with valid "20"
        assert self.solution.numDecodings("121201") == 3  # "12,12,01" invalid, but "1,2,1,20,1" valid
    
    def test_all_single_digits_high(self):
        """Test sequences that can only be decoded as single digits."""
        assert self.solution.numDecodings("9876543") == 1
        assert self.solution.numDecodings("87654321") == 2  # "8,7,6,5,4,3,2,1" or "8,7,6,5,4,3,21"
    
    # Performance edge cases
    def test_fibonacci_like_growth(self):
        """Test cases that exhibit fibonacci-like growth pattern."""
        # These test the dynamic programming efficiency
        assert self.solution.numDecodings("1" * 10) == 89  # 10th fibonacci number
        assert self.solution.numDecodings("2" * 5) == 8
    
    def test_large_input_performance(self):
        """Test performance with larger inputs."""
        # Test that algorithm handles reasonable large inputs efficiently
        large_input = "1" * 20
        result = self.solution.numDecodings(large_input)
        assert result > 0  # Should complete without timeout
        
        # Test with mixed pattern
        mixed_large = "12" * 10
        result = self.solution.numDecodings(mixed_large)
        assert result > 0
    
    # Specific bug-catching tests
    def test_dp_array_initialization(self):
        """Test that DP array is properly initialized."""
        # These test specific logic branches in the algorithm
        assert self.solution.numDecodings("11") == 2
        assert self.solution.numDecodings("21") == 2
        assert self.solution.numDecodings("31") == 1  # "31" invalid, only "3,1"
    
    def test_second_position_logic(self):
        """Test the specific logic for dp[1] calculation."""
        assert self.solution.numDecodings("10") == 1  # dp[1] = 1 (s[1] == '0')
        assert self.solution.numDecodings("11") == 2  # dp[1] = 2 (both valid)
        assert self.solution.numDecodings("30") == 0  # should return 0 early
    
    def test_loop_logic_edge_cases(self):
        """Test the main loop logic with edge cases."""
        assert self.solution.numDecodings("101") == 1  # "10,1"
        assert self.solution.numDecodings("201") == 1  # "20,1"
        assert self.solution.numDecodings("301") == 0  # "30,1" - 30 invalid
        assert self.solution.numDecodings("1201") == 1  # "1,20,1"
    
    # Error condition tests
    def test_invalid_characters_handling(self):
        """Test behavior with edge string conditions."""
        # The function assumes valid numeric strings, but test boundary behavior
        assert self.solution.numDecodings("0123") == 0  # starts with 0
        assert self.solution.numDecodings("1023") == 2  # "10,2,3" and "10,23"
    
    def test_string_conversion_edge_cases(self):
        """Test string to int conversion edge cases."""
        assert self.solution.numDecodings("09") == 0  # starts with 0
        assert self.solution.numDecodings("90") == 0  # "90" > 26, ends with 0
    
    # Regression tests for specific scenarios
    def test_known_failing_cases(self):
        """Test cases that might reveal implementation bugs."""
        assert self.solution.numDecodings("12") == 2
        assert self.solution.numDecodings("226") == 3
        assert self.solution.numDecodings("06") == 0
        assert self.solution.numDecodings("27") == 1
        assert self.solution.numDecodings("2101") == 1
    
    def test_boundary_dp_access(self):
        """Test that DP array access doesn't go out of bounds."""
        # These specifically test the dp[index-1] and dp[index-2] access
        assert self.solution.numDecodings("12345") == 3
        assert self.solution.numDecodings("54321") == 2  # "5,4,3,2,1" or "5,4,3,21"
        assert self.solution.numDecodings("11223") == 8


# Performance benchmark test (optional, can be skipped in regular runs)
class TestPerformance:
    """Performance tests for the numDecodings algorithm."""
    
    def setup_method(self):
        self.solution = Solution()
    
    @pytest.mark.performance
    def test_large_fibonacci_sequence(self):
        """Test performance with input that creates fibonacci-like DP growth."""
        import time
        
        # Test with moderately large input
        large_input = "1" * 30
        start_time = time.time()
        result = self.solution.numDecodings(large_input)
        end_time = time.time()
        
        # Should complete quickly (under 1 second for reasonable input)
        assert end_time - start_time < 1.0
        assert result > 0
    
    @pytest.mark.performance  
    def test_worst_case_branching(self):
        """Test worst-case scenario for branching factor."""
        import time
        # Alternating 1s and 2s create maximum branching
        worst_case = "12" * 15
        start_time = time.time()
        result = self.solution.numDecodings(worst_case)
        end_time = time.time()
        
        assert end_time - start_time < 1.0
        assert result > 0


if __name__ == "__main__":
    # Run tests with coverage if pytest-cov is installed
    pytest.main([__file__, "-v", "--tb=short"])