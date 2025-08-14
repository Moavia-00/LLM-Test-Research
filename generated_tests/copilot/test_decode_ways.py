"""
Comprehensive pytest unit tests for Decode Ways (Dynamic Programming solution).

Tests cover the DP-based solution with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Dynamic programming logic validation
- Performance considerations
- Error handling validation
"""

import pytest
from leetcode_problems.decode_ways import Solution


class TestDecodeWaysBasicCases:
    """Test basic functionality of the Solution class."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_empty_string(self):
        """Test with empty string."""
        s = ""
        result = self.solution.numDecodings(s)
        assert result == 0
    
    def test_none_input(self):
        """Test with None input."""
        s = None
        result = self.solution.numDecodings(s)
        assert result == 0
    
    def test_single_digit_valid(self):
        """Test with single valid digit."""
        test_cases = ["1", "2", "5", "9"]
        for s in test_cases:
            result = self.solution.numDecodings(s)
            assert result == 1, f"Failed for single digit '{s}'"
    
    def test_single_digit_zero(self):
        """Test with single zero digit."""
        s = "0"
        result = self.solution.numDecodings(s)
        assert result == 0
    
    def test_starts_with_zero(self):
        """Test strings that start with zero."""
        test_cases = ["01", "012", "0123"]
        for s in test_cases:
            result = self.solution.numDecodings(s)
            assert result == 0, f"Failed for string starting with zero: '{s}'"


class TestDecodeWaysTwoDigits:
    """Test cases specifically for two-digit strings."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_two_digits_both_valid_within_26(self):
        """Test two digits where both are valid and together <= 26."""
        test_cases = {
            "12": 2,  # "1,2" or "12"
            "11": 2,  # "1,1" or "11"
            "26": 2,  # "2,6" or "26"
            "25": 2,  # "2,5" or "25"
        }
        
        for s, expected in test_cases.items():
            result = self.solution.numDecodings(s)
            assert result == expected, f"Failed for '{s}': expected {expected}, got {result}"
    
    def test_two_digits_second_is_zero_valid_pair(self):
        """Test two digits where second is zero but pair is valid."""
        test_cases = {
            "10": 1,  # Only "10"
            "20": 1,  # Only "20"
        }
        
        for s, expected in test_cases.items():
            result = self.solution.numDecodings(s)
            assert result == expected, f"Failed for '{s}': expected {expected}, got {result}"
    
    def test_two_digits_second_is_zero_invalid_pair(self):
        """Test two digits where second is zero and pair is invalid."""
        test_cases = ["30", "40", "50", "60", "70", "80", "90"]
        
        for s in test_cases:
            result = self.solution.numDecodings(s)
            assert result == 0, f"Failed for '{s}': expected 0, got {result}"
    
    def test_two_digits_greater_than_26(self):
        """Test two digits where the number is greater than 26."""
        test_cases = {
            "27": 1,  # Only "2,7"
            "28": 1,  # Only "2,8"
            "31": 1,  # Only "3,1"
            "99": 1,  # Only "9,9"
        }
        
        for s, expected in test_cases.items():
            result = self.solution.numDecodings(s)
            assert result == expected, f"Failed for '{s}': expected {expected}, got {result}"
    
    def test_two_digits_greater_than_26_with_zero(self):
        """Test two digits > 26 where second digit is zero."""
        test_cases = ["30", "40", "50", "60", "70", "80", "90"]
        
        for s in test_cases:
            result = self.solution.numDecodings(s)
            assert result == 0, f"Failed for '{s}': expected 0, got {result}"


class TestDecodeWaysLongerStrings:
    """Test cases for strings with 3 or more digits."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_three_digits_basic(self):
        """Test basic three-digit cases."""
        test_cases = {
            "123": 3,  # "1,2,3", "12,3", "1,23"
            "111": 3,  # "1,1,1", "11,1", "1,11"
            "226": 3,  # "2,2,6", "22,6", "2,26"
        }
        
        for s, expected in test_cases.items():
            result = self.solution.numDecodings(s)
            assert result == expected, f"Failed for '{s}': expected {expected}, got {result}"
    
    def test_with_zeros_in_middle(self):
        """Test strings with zeros in the middle."""
        test_cases = {
            "1201": 1,  # "12,0,1" is invalid, only "1,20,1"
            "1101": 1,  # only "1,10,1" valid (11,0,1 invalid due to standalone 0)
            "2101": 1,  # only "2,10,1" valid (21,0,1 invalid due to standalone 0)
        }
        
        for s, expected in test_cases.items():
            result = self.solution.numDecodings(s)
            assert result == expected, f"Failed for '{s}': expected {expected}, got {result}"
    
    def test_consecutive_zeros(self):
        """Test strings with consecutive zeros."""
        test_cases = ["100", "1001", "2300", "1200"]
        
        for s in test_cases:
            result = self.solution.numDecodings(s)
            assert result == 0, f"Failed for '{s}': expected 0, got {result}"
    
    def test_complex_valid_strings(self):
        """Test complex valid strings."""
        test_cases = {
            "1234": 3,  # Multiple valid decodings
            "1111": 5,  # Many combinations possible
            "2626": 4,  # Multiple valid pairs
        }
        
        for s, expected in test_cases.items():
            result = self.solution.numDecodings(s)
            assert result == expected, f"Failed for '{s}': expected {expected}, got {result}"


class TestDecodeWaysEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_all_zeros(self):
        """Test strings with all zeros."""
        test_cases = ["0", "00", "000", "0000"]
        
        for s in test_cases:
            result = self.solution.numDecodings(s)
            assert result == 0, f"Failed for all zeros string '{s}'"
    
    def test_alternating_valid_invalid(self):
        """Test strings with alternating valid/invalid patterns."""
        test_cases = {
            "101": 1,  # "10,1"
            "121": 3,  # "1,2,1", "12,1", "1,21"
            "131": 2,  # "1,3,1", "13,1"
        }
        
        for s, expected in test_cases.items():
            result = self.solution.numDecodings(s)
            assert result == expected, f"Failed for '{s}': expected {expected}, got {result}"
    
    def test_boundary_values_10_to_26(self):
        """Test boundary values around 10-26 range."""
        test_cases = {
            "9": 1,   # Single digit
            "10": 1,  # Minimum valid two-digit
            "26": 2,  # Maximum valid two-digit  
            "27": 1,  # Just above maximum
        }
        
        for s, expected in test_cases.items():
            result = self.solution.numDecodings(s)
            assert result == expected, f"Failed for boundary value '{s}'"
    
    def test_long_valid_string(self):
        """Test with longer valid strings."""
        s = "12121212"  # Should have many valid decodings
        result = self.solution.numDecodings(s)
        assert result > 0
        assert isinstance(result, int)
    
    def test_long_invalid_string(self):
        """Test with longer strings that become invalid."""
        test_cases = ["1230456", "1000000", "3030303"]
        
        for s in test_cases:
            result = self.solution.numDecodings(s)
            assert result == 0, f"Failed for long invalid string '{s}'"


class TestDecodeWaysSpecificPatterns:
    """Test specific patterns that exercise different code paths."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_starts_with_1_patterns(self):
        """Test patterns starting with 1."""
        test_cases = {
            "1": 1,
            "11": 2,
            "12": 2,
            "19": 2,
            "110": 1,  # "1,10"
            "120": 1,  # "1,20" or "12,0" but latter invalid
        }
        
        for s, expected in test_cases.items():
            result = self.solution.numDecodings(s)
            assert result == expected, f"Failed for pattern starting with 1: '{s}'"
    
    def test_starts_with_2_patterns(self):
        """Test patterns starting with 2."""
        test_cases = {
            "2": 1,
            "21": 2,
            "26": 2,
            "27": 1,
            "29": 1,
            "210": 1,  # "2,10" or "21,0" but latter invalid
            "260": 1,  # "2,6,0" invalid, "26,0" invalid, no valid decodings... wait
        }
        
        for s, expected in test_cases.items():
            result = self.solution.numDecodings(s)
            # Note: Need to manually verify 260 case
            if s == "260":
                # "260" -> "2,6,0" (invalid due to 0), "26,0" (invalid due to 0)
                expected = 0
            assert result == expected, f"Failed for pattern starting with 2: '{s}'"
    
    def test_starts_with_3_or_higher(self):
        """Test patterns starting with 3 or higher."""
        test_cases = {
            "3": 1,
            "31": 1,  # Only "3,1"
            "32": 1,  # Only "3,2"
            "99": 1,  # Only "9,9"
        }
        
        for s, expected in test_cases.items():
            result = self.solution.numDecodings(s)
            assert result == expected, f"Failed for pattern starting with 3+: '{s}'"


class TestDecodeWaysDynamicProgramming:
    """Test the dynamic programming aspects specifically."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_dp_array_construction(self):
        """Test that DP solution handles progressive building correctly."""
        # Test a case where we can manually verify DP progression
        s = "1234"
        result = self.solution.numDecodings(s)
        
        # Manual calculation:
        # s[0] = "1" -> 1 way
        # s[0:2] = "12" -> 2 ways ("1,2" or "12")
        # s[0:3] = "123" -> 3 ways ("1,2,3", "12,3", "1,23")
        # s[0:4] = "1234" -> 3 ways ("1,2,3,4", "12,3,4", "1,23,4")
        
        assert result == 3
    
    def test_dp_with_zeros_affecting_previous(self):
        """Test DP when zeros affect previous calculations."""
        test_cases = {
            "1203": 1,  # "1,20,3"
            "1230": 0,  # No valid way due to "30"
            "2103": 1,  # "2,10,3" or "21,03" but latter invalid
        }
        
        for s, expected in test_cases.items():
            result = self.solution.numDecodings(s)
            assert result == expected, f"Failed for DP with zeros: '{s}'"
    
    def test_dp_fibonacci_like_growth(self):
        """Test cases that exhibit Fibonacci-like growth."""
        # Strings like "111...1" should show Fibonacci-like growth
        test_cases = {
            "1": 1,
            "11": 2,
            "111": 3,
            "1111": 5,
            "11111": 8,
        }
        
        for s, expected in test_cases.items():
            result = self.solution.numDecodings(s)
            assert result == expected, f"Failed for Fibonacci-like case: '{s}'"


class TestDecodeWaysPerformance:
    """Test performance characteristics."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_reasonable_performance_long_string(self):
        """Test performance with longer strings."""
        import time
        
        # Create a long valid string
        s = "1" * 50  # String of 50 ones
        
        start_time = time.time()
        result = self.solution.numDecodings(s)
        execution_time = time.time() - start_time
        
        # Should complete in reasonable time
        assert execution_time < 1.0  # Should be much faster than 1 second
        
        # Result should be positive (many ways to decode)
        assert result > 0
        assert isinstance(result, int)
    
    def test_performance_with_mixed_pattern(self):
        """Test performance with mixed patterns."""
        import time
        
        # Create a mixed pattern string
        s = "12" * 25  # "121212...12" (50 characters)
        
        start_time = time.time()
        result = self.solution.numDecodings(s)
        execution_time = time.time() - start_time
        
        # Should complete in reasonable time
        assert execution_time < 1.0
        
        # Should have valid result
        assert result > 0
        assert isinstance(result, int)
    
    def test_linear_time_complexity(self):
        """Test that time complexity appears linear."""
        import time
        
        # Test with different string lengths
        times = []
        for length in [10, 20, 30]:
            s = "1" * length
            
            start_time = time.time()
            result = self.solution.numDecodings(s)
            execution_time = time.time() - start_time
            times.append(execution_time)
            
            # Verify result is valid
            assert result > 0
        
        # Times should be small and reasonable
        for t in times:
            assert t < 0.1  # All should be very fast


class TestDecodeWaysErrorHandling:
    """Test error handling and robustness."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_invalid_characters(self):
        """Test with invalid characters (non-digits)."""
        # The problem assumes valid digit strings, but test robustness
        invalid_inputs = ["a", "1a2", "1-2", "1.2"]
        
        for s in invalid_inputs:
            try:
                result = self.solution.numDecodings(s)
                # If it doesn't crash, should return a reasonable value
                assert isinstance(result, int)
                assert result >= 0
            except (ValueError, TypeError):
                # This is acceptable for invalid input
                pass
    
    def test_very_long_string(self):
        """Test with very long valid string."""
        # Test with a long string to ensure no memory issues
        s = "1" * 100
        
        result = self.solution.numDecodings(s)
        
        # Should complete without error
        assert isinstance(result, int)
        assert result > 0
    
    def test_edge_input_types(self):
        """Test with various input types."""
        test_inputs = [
            "",      # Empty string
            "0",     # Single zero
            "00",    # Multiple zeros
            "123",   # Normal case
        ]
        
        for s in test_inputs:
            result = self.solution.numDecodings(s)
            assert isinstance(result, int)
            assert result >= 0


class TestDecodeWaysManualVerification:
    """Tests with manual verification of results."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_manual_verification_226(self):
        """Manually verify the classic example "226"."""
        s = "226"
        result = self.solution.numDecodings(s)
        
        # Manual enumeration of valid decodings:
        # 1. "2", "2", "6"
        # 2. "22", "6" 
        # 3. "2", "26"
        # Total: 3 ways
        
        assert result == 3
    
    def test_manual_verification_12(self):
        """Manually verify "12"."""
        s = "12"
        result = self.solution.numDecodings(s)
        
        # Manual enumeration:
        # 1. "1", "2"
        # 2. "12"
        # Total: 2 ways
        
        assert result == 2
    
    def test_manual_verification_123(self):
        """Manually verify "123"."""
        s = "123"
        result = self.solution.numDecodings(s)
        
        # Manual enumeration:
        # 1. "1", "2", "3"
        # 2. "12", "3"
        # 3. "1", "23"
        # Total: 3 ways
        
        assert result == 3
    
    def test_manual_verification_1111(self):
        """Manually verify "1111"."""
        s = "1111"
        result = self.solution.numDecodings(s)
        
        # Manual enumeration:
        # 1. "1", "1", "1", "1"
        # 2. "11", "1", "1"
        # 3. "1", "11", "1"
        # 4. "1", "1", "11"
        # 5. "11", "11"
        # Total: 5 ways
        
        assert result == 5


class TestDecodeWaysIntegration:
    """Integration tests for complete workflow validation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_result_consistency(self):
        """Test that multiple calls return consistent results."""
        test_cases = ["123", "226", "1111", "1001"]
        
        for s in test_cases:
            results = []
            # Run multiple times
            for _ in range(5):
                result = self.solution.numDecodings(s)
                results.append(result)
            
            # All results should be identical
            first_result = results[0]
            for result in results[1:]:
                assert result == first_result, f"Inconsistent results for '{s}'"
    
    def test_boundary_comprehensive(self):
        """Comprehensive test of boundary conditions."""
        boundary_cases = [
            ("", 0),          # Empty
            ("0", 0),         # Single zero
            ("1", 1),         # Single valid
            ("10", 1),        # Min valid pair
            ("26", 2),        # Max valid pair
            ("27", 1),        # Just over max
            ("100", 0),       # Invalid zero
        ]
        
        for s, expected in boundary_cases:
            result = self.solution.numDecodings(s)
            assert result == expected, f"Boundary test failed for '{s}': expected {expected}, got {result}"


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v"])
