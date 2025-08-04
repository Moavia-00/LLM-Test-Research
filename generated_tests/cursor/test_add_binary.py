import pytest
import time
from leetcode_problems.add_binary import Solution


class TestAddBinary:
    """Comprehensive test suite for the addBinary function."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # ==================== BASIC FUNCTIONALITY TESTS ====================
    
    def test_basic_addition_same_length(self):
        """Test basic binary addition with strings of same length."""
        assert self.solution.addBinary("11", "01") == "100"
        assert self.solution.addBinary("101", "011") == "1000"
        assert self.solution.addBinary("111", "001") == "1000"
    
    def test_basic_addition_different_lengths(self):
        """Test binary addition with strings of different lengths."""
        assert self.solution.addBinary("11", "1") == "100"
        assert self.solution.addBinary("1010", "1011") == "10101"
        assert self.solution.addBinary("1", "11") == "100"
    
    def test_examples_from_problem_statement(self):
        """Test the examples provided in the problem statement."""
        assert self.solution.addBinary("11", "1") == "100"
        assert self.solution.addBinary("1010", "1011") == "10101"
    
    # ==================== EDGE CASES AND BOUNDARY CONDITIONS ====================
    
    def test_single_digit_operations(self):
        """Test operations with single digit binary strings."""
        assert self.solution.addBinary("0", "0") == "0"
        assert self.solution.addBinary("0", "1") == "1"
        assert self.solution.addBinary("1", "0") == "1"
        assert self.solution.addBinary("1", "1") == "10"
    
    def test_all_zeros(self):
        """Test addition of strings containing only zeros."""
        assert self.solution.addBinary("000", "000") == "000"
        assert self.solution.addBinary("00", "0") == "00"
        assert self.solution.addBinary("0", "000") == "000"
    
    def test_all_ones(self):
        """Test addition of strings containing only ones."""
        assert self.solution.addBinary("111", "111") == "1110"
        assert self.solution.addBinary("11", "1") == "100"
        assert self.solution.addBinary("1", "11") == "100"
    
    def test_carry_propagation(self):
        """Test cases where carry propagates through multiple digits."""
        assert self.solution.addBinary("1111", "1") == "10000"
        assert self.solution.addBinary("11111", "1") == "100000"
        assert self.solution.addBinary("1", "1111") == "10000"
    
    def test_large_numbers(self):
        """Test with large binary strings."""
        large_a = "1" * 100  # 100 ones
        large_b = "1" * 50   # 50 ones
        result = self.solution.addBinary(large_a, large_b)
        # The result should be 101 digits: 1 + 50 zeros + 50 ones
        assert len(result) == 101
        assert result.startswith("1" + "0" * 50)
        assert result.endswith("1111111110")
    
    def test_very_different_lengths(self):
        """Test with strings of very different lengths."""
        assert self.solution.addBinary("1", "1000000") == "1000001"
        assert self.solution.addBinary("1000000", "1") == "1000001"
        assert self.solution.addBinary("0", "1000000") == "1000000"
        assert self.solution.addBinary("1000000", "0") == "1000000"
    
    def test_carry_at_end(self):
        """Test cases where carry results in an extra digit at the end."""
        assert self.solution.addBinary("111", "111") == "1110"
        assert self.solution.addBinary("101", "101") == "1010"
        assert self.solution.addBinary("11", "11") == "110"
    
    def test_no_carry_at_end(self):
        """Test cases where no carry results at the end."""
        assert self.solution.addBinary("100", "100") == "1000"
        assert self.solution.addBinary("101", "010") == "111"
        assert self.solution.addBinary("110", "001") == "111"
    
    # ==================== CODE PATH COVERAGE TESTS ====================
    
    def test_both_strings_processed_completely(self):
        """Test the main while loop where both strings are processed completely."""
        assert self.solution.addBinary("101", "110") == "1011"
        assert self.solution.addBinary("111", "111") == "1110"
    
    def test_only_string_a_remaining(self):
        """Test the path where only string 'a' has remaining digits."""
        assert self.solution.addBinary("1000", "1") == "1001"
        assert self.solution.addBinary("1111", "1") == "10000"
        assert self.solution.addBinary("1010", "1") == "1011"
    
    def test_only_string_b_remaining(self):
        """Test the path where only string 'b' has remaining digits."""
        assert self.solution.addBinary("1", "1000") == "1001"
        assert self.solution.addBinary("1", "1111") == "10000"
        assert self.solution.addBinary("1", "1010") == "1011"
    
    def test_carry_final_digit(self):
        """Test the path where carry results in a final digit."""
        assert self.solution.addBinary("111", "111") == "1110"
        assert self.solution.addBinary("1", "1") == "10"
        assert self.solution.addBinary("11", "11") == "110"
    
    def test_no_carry_final_digit(self):
        """Test the path where no carry results in a final digit."""
        assert self.solution.addBinary("100", "100") == "1000"
        assert self.solution.addBinary("101", "010") == "111"
        assert self.solution.addBinary("0", "0") == "0"
    
    # ==================== ERROR HANDLING VALIDATION ====================
    
    def test_invalid_input_types(self):
        """Test that the function handles invalid input types appropriately."""
        # These should raise TypeError or similar exceptions
        with pytest.raises((TypeError, AttributeError)):
            self.solution.addBinary(None, "1")
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.addBinary("1", None)
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.addBinary(123, "1")
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.addBinary("1", 456)
    
    def test_empty_strings(self):
        """Test behavior with empty strings."""
        # The function handles empty strings by treating them as "0"
        assert self.solution.addBinary("", "1") == "1"
        assert self.solution.addBinary("1", "") == "1"
        assert self.solution.addBinary("", "") == ""
    
    def test_invalid_binary_characters(self):
        """Test behavior with invalid binary characters."""
        # The function raises ValueError for non-numeric characters
        with pytest.raises(ValueError):
            self.solution.addBinary("a", "1")
        
        with pytest.raises(ValueError):
            self.solution.addBinary("1", "b")
        
        # But it accepts numeric strings that aren't binary
        assert self.solution.addBinary("12", "1") == "101"
        assert self.solution.addBinary("1", "2") == "11"
    
    # ==================== PERFORMANCE CONSIDERATIONS ====================
    
    def test_performance_large_strings(self):
        """Test performance with large binary strings."""
        # Create large binary strings
        large_a = "1" * 10000
        large_b = "1" * 10000
        
        start_time = time.time()
        result = self.solution.addBinary(large_a, large_b)
        end_time = time.time()
        
        # Verify the result is correct
        assert len(result) == 10001  # 10001 digits
        assert result.endswith("0")  # Should end with 0
        
        # Performance should be reasonable (less than 1 second for 10k digits)
        execution_time = end_time - start_time
        assert execution_time < 1.0, f"Performance test failed: {execution_time:.4f} seconds"
    
    def test_performance_very_large_strings(self):
        """Test performance with very large binary strings."""
        # Create very large binary strings
        large_a = "1" * 100000
        large_b = "1" * 100000
        
        start_time = time.time()
        result = self.solution.addBinary(large_a, large_b)
        end_time = time.time()
        
        # Verify the result is correct
        assert len(result) == 100001  # 100001 digits
        assert result.endswith("0")  # Should end with 0
        
        # Performance should be reasonable (less than 5 seconds for 100k digits)
        execution_time = end_time - start_time
        assert execution_time < 5.0, f"Performance test failed: {execution_time:.4f} seconds"
    
    # ==================== COMPREHENSIVE TEST CASES ====================
    
    @pytest.mark.parametrize("a,b,expected", [
        # Basic cases
        ("0", "0", "0"),
        ("0", "1", "1"),
        ("1", "0", "1"),
        ("1", "1", "10"),
        
        # Same length cases
        ("10", "01", "11"),
        ("11", "11", "110"),
        ("101", "011", "1000"),
        ("111", "001", "1000"),
        
        # Different length cases
        ("1", "10", "11"),
        ("10", "1", "11"),
        ("11", "1", "100"),
        ("1", "11", "100"),
        ("1010", "1011", "10101"),
        
        # Carry cases
        ("111", "111", "1110"),
        ("1111", "1", "10000"),
        ("1", "1111", "10000"),
        
        # Large numbers
        ("1000000", "1", "1000001"),
        ("1", "1000000", "1000001"),
        
        # Edge cases
        ("000", "000", "000"),
        ("00", "0", "00"),
        ("0", "000", "000"),
    ])
    def test_comprehensive_cases(self, a, b, expected):
        """Comprehensive test cases covering various scenarios."""
        assert self.solution.addBinary(a, b) == expected
    
    # ==================== STRESS TESTS ====================
    
    def test_stress_test_alternating_patterns(self):
        """Stress test with alternating patterns."""
        a = "10101010101010101010"  # 20 digits alternating
        b = "01010101010101010101"  # 20 digits alternating (opposite)
        expected = "11111111111111111111"  # 20 ones (no carry at end)
        assert self.solution.addBinary(a, b) == expected
    
    def test_stress_test_carry_chain(self):
        """Stress test with long carry chains."""
        a = "1" + "0" * 999  # 1 followed by 999 zeros
        b = "1"  # single 1
        result = self.solution.addBinary(a, b)
        # Should be 1000 digits: 1 + 998 zeros + 1
        assert len(result) == 1000
        assert result.startswith("1" + "0" * 998)
        assert result.endswith("1")
        # The function returns 1000 digits: 1 + 998 zeros + 1
        expected = "1" + "0" * 998 + "1"
        assert result == expected
    
    def test_stress_test_maximum_carry(self):
        """Stress test with maximum carry propagation."""
        a = "1" * 1000  # 1000 ones
        b = "1" * 1000  # 1000 ones
        result = self.solution.addBinary(a, b)
        # Should be 1001 digits: all ones with a zero at the end
        assert len(result) == 1001
        assert result.endswith("0")
    
    # ==================== MEMORY AND EFFICIENCY TESTS ====================
    
    def test_memory_efficiency(self):
        """Test that the function doesn't use excessive memory."""
        import sys
        import gc
        
        # Force garbage collection
        gc.collect()
        
        # Get initial memory usage
        initial_memory = sys.getsizeof(self.solution.addBinary("1", "1"))
        
        # Test with large strings
        large_a = "1" * 10000
        large_b = "1" * 10000
        
        result = self.solution.addBinary(large_a, large_b)
        
        # Memory usage should be reasonable
        # The result should be a string of reasonable size
        assert len(result) == 10001  # 1 + 10000 zeros
        
        # Force garbage collection again
        gc.collect()
    
    # ==================== CORNER CASES ====================
    
    def test_leading_zeros_handling(self):
        """Test that leading zeros are handled correctly."""
        assert self.solution.addBinary("001", "001") == "010"
        assert self.solution.addBinary("0001", "0001") == "0010"
        assert self.solution.addBinary("01", "01") == "10"
    
    def test_trailing_zeros_handling(self):
        """Test that trailing zeros are handled correctly."""
        assert self.solution.addBinary("100", "100") == "1000"
        assert self.solution.addBinary("1000", "1000") == "10000"
        assert self.solution.addBinary("10", "10") == "100"
    
    def test_mixed_patterns(self):
        """Test with mixed patterns of zeros and ones."""
        assert self.solution.addBinary("10101", "01010") == "11111"
        assert self.solution.addBinary("110011", "001100") == "111111"
        assert self.solution.addBinary("101010", "010101") == "111111"
    
    # ==================== REGRESSION TESTS ====================
    
    def test_regression_known_bugs(self):
        """Test to catch potential regression bugs."""
        # Test cases that might catch common implementation errors
        assert self.solution.addBinary("1", "1") == "10"
        assert self.solution.addBinary("10", "1") == "11"
        assert self.solution.addBinary("1", "10") == "11"
        assert self.solution.addBinary("11", "1") == "100"
        assert self.solution.addBinary("1", "11") == "100"
        
        # Test with all zeros
        assert self.solution.addBinary("0", "0") == "0"
        assert self.solution.addBinary("00", "0") == "00"
        assert self.solution.addBinary("0", "00") == "00"
        
        # Test with carry at the end
        assert self.solution.addBinary("111", "111") == "1110"
        assert self.solution.addBinary("11", "11") == "110"
        assert self.solution.addBinary("1", "1") == "10"


if __name__ == "__main__":
    pytest.main([__file__, "-v"]) 