"""
Comprehensive pytest unit tests for LeetCode Problem 67: Add Binary
Tests cover all code paths, edge cases, boundary conditions, and error handling.
"""

import pytest
import time
from leetcode_problems.add_binary import Solution


class TestAddBinary:
    """Test class for the Add Binary solution."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_basic_examples_from_problem(self):
        """Test the examples provided in the problem statement."""
        assert self.solution.addBinary("11", "1") == "100"
        assert self.solution.addBinary("1010", "1011") == "10101"
    
    def test_single_digit_addition_no_carry(self):
        """Test single digit addition without carry."""
        assert self.solution.addBinary("0", "0") == "0"
        assert self.solution.addBinary("0", "1") == "1"
        assert self.solution.addBinary("1", "0") == "1"
    
    def test_single_digit_addition_with_carry(self):
        """Test single digit addition that produces carry."""
        assert self.solution.addBinary("1", "1") == "10"
    
    # Equal length strings tests
    def test_equal_length_no_carry(self):
        """Test equal length strings without any carry operations."""
        assert self.solution.addBinary("101", "010") == "111"
        assert self.solution.addBinary("1000", "0100") == "1100"
    
    def test_equal_length_with_carry(self):
        """Test equal length strings with carry operations."""
        assert self.solution.addBinary("111", "111") == "1110"
        assert self.solution.addBinary("1111", "1111") == "11110"
        assert self.solution.addBinary("101", "111") == "1100"
    
    def test_equal_length_alternating_carry(self):
        """Test equal length strings with alternating carry patterns."""
        assert self.solution.addBinary("1010", "0101") == "1111"
        assert self.solution.addBinary("1001", "0110") == "1111"
    
    # Different length strings tests - first string longer
    def test_first_string_longer_no_remaining_carry(self):
        """Test when first string is longer and no carry remains after second string."""
        assert self.solution.addBinary("1000", "1") == "1001"
        assert self.solution.addBinary("10101", "11") == "11000"
        assert self.solution.addBinary("11110000", "1010") == "11111010"
    
    def test_first_string_longer_with_remaining_carry(self):
        """Test when first string is longer and carry propagates through remaining digits."""
        assert self.solution.addBinary("1111", "1") == "10000"
        assert self.solution.addBinary("11111111", "1") == "100000000"
        assert self.solution.addBinary("1011", "111") == "10010"
    
    def test_first_string_longer_carry_chain(self):
        """Test when first string is longer and carry creates a chain reaction."""
        assert self.solution.addBinary("11111111", "11111111") == "111111110"
        assert self.solution.addBinary("10111", "111") == "11110"
    
    # Different length strings tests - second string longer
    def test_second_string_longer_no_remaining_carry(self):
        """Test when second string is longer and no carry remains after first string."""
        assert self.solution.addBinary("1", "1000") == "1001"
        assert self.solution.addBinary("11", "10101") == "11000"
        assert self.solution.addBinary("1010", "11110000") == "11111010"
    
    def test_second_string_longer_with_remaining_carry(self):
        """Test when second string is longer and carry propagates through remaining digits."""
        assert self.solution.addBinary("1", "1111") == "10000"
        assert self.solution.addBinary("1", "11111111") == "100000000"
        assert self.solution.addBinary("111", "1011") == "10010"
    
    def test_second_string_longer_carry_chain(self):
        """Test when second string is longer and carry creates a chain reaction."""
        assert self.solution.addBinary("11111111", "11111111") == "111111110"
        assert self.solution.addBinary("111", "10111") == "11110"
    
    # Edge cases and boundary conditions
    def test_zero_addition(self):
        """Test addition involving zero."""
        assert self.solution.addBinary("0", "0") == "0"
        assert self.solution.addBinary("000", "000") == "000"
        assert self.solution.addBinary("0000", "0001") == "0001"
        assert self.solution.addBinary("0001", "0000") == "0001"
    
    def test_all_ones_addition(self):
        """Test addition of strings with all ones."""
        assert self.solution.addBinary("1", "1") == "10"
        assert self.solution.addBinary("11", "11") == "110"
        assert self.solution.addBinary("111", "111") == "1110"
        assert self.solution.addBinary("1111", "1111") == "11110"
    
    def test_single_character_strings(self):
        """Test all combinations of single character strings."""
        assert self.solution.addBinary("0", "0") == "0"
        assert self.solution.addBinary("0", "1") == "1"
        assert self.solution.addBinary("1", "0") == "1"
        assert self.solution.addBinary("1", "1") == "10"
    
    def test_leading_zeros_preservation(self):
        """Test that leading zeros are preserved in the output when appropriate."""
        assert self.solution.addBinary("000", "001") == "001"
        assert self.solution.addBinary("001", "000") == "001"
        assert self.solution.addBinary("0000", "0001") == "0001"
    
    def test_maximum_carry_propagation(self):
        """Test scenarios with maximum carry propagation."""
        # Carry propagates through entire string
        assert self.solution.addBinary("1111", "1") == "10000"
        assert self.solution.addBinary("11111111", "1") == "100000000"
        
        # Carry propagates partially
        assert self.solution.addBinary("1110", "1") == "1111"
        assert self.solution.addBinary("1101", "11") == "10000"
    
    def test_alternating_patterns(self):
        """Test alternating binary patterns."""
        assert self.solution.addBinary("1010", "0101") == "1111"
        assert self.solution.addBinary("10101010", "01010101") == "11111111"
        assert self.solution.addBinary("101010", "010101") == "111111"
    
    def test_power_of_two_additions(self):
        """Test additions that result in powers of two."""
        assert self.solution.addBinary("1", "1") == "10"  # 2^1
        assert self.solution.addBinary("10", "10") == "100"  # 2^2
        assert self.solution.addBinary("100", "100") == "1000"  # 2^3
        assert self.solution.addBinary("1000", "1000") == "10000"  # 2^4
    
    # Performance tests
    def test_performance_large_equal_strings(self):
        """Test performance with large equal-length strings."""
        # Test with reasonably large strings (1000 characters)
        large_a = "1" * 1000
        large_b = "1" * 1000
        expected_length = 1001  # Should produce string of length n+1
        
        start_time = time.time()
        result = self.solution.addBinary(large_a, large_b)
        end_time = time.time()
        
        assert len(result) == expected_length
        # When adding n ones + n ones, result is (n-1) ones + "10"
        assert result == "1" * 999 + "10"
        assert end_time - start_time < 1.0  # Should complete within 1 second
    
    def test_performance_large_different_strings(self):
        """Test performance with large strings of different lengths."""
        large_a = "1" * 500
        large_b = "1" * 1000
        
        start_time = time.time()
        result = self.solution.addBinary(large_a, large_b)
        end_time = time.time()
        
        assert len(result) == 1001  # Should be length of longer string + 1
        assert end_time - start_time < 1.0  # Should complete within 1 second
    
    # Comprehensive code path coverage tests
    def test_all_three_loops_execution(self):
        """Test scenarios that execute all three while loops in the code."""
        # This ensures we hit the first loop, then the second loop (index_a >= 0)
        result = self.solution.addBinary("1111", "1")
        assert result == "10000"
        
        # This ensures we hit the first loop, then the third loop (index_b >= 0)
        result = self.solution.addBinary("1", "1111")
        assert result == "10000"
    
    def test_carry_flag_scenarios(self):
        """Test all scenarios for the final carry flag check."""
        # No final carry
        assert self.solution.addBinary("10", "01") == "11"
        
        # Final carry = 1
        assert self.solution.addBinary("1", "1") == "10"
        assert self.solution.addBinary("11", "1") == "100"
    
    def test_index_boundary_conditions(self):
        """Test boundary conditions for index calculations."""
        # Test when indices become negative at the same time
        assert self.solution.addBinary("1", "1") == "10"
        
        # Test when first index becomes negative first
        assert self.solution.addBinary("1", "11") == "100"
        
        # Test when second index becomes negative first  
        assert self.solution.addBinary("11", "1") == "100"
    
    # Mathematical correctness tests
    def test_mathematical_correctness_comprehensive(self):
        """Test mathematical correctness against known binary arithmetic."""
        test_cases = [
            ("1", "1", "10"),      # 1 + 1 = 2
            ("10", "11", "101"),   # 2 + 3 = 5
            ("100", "110", "1010"), # 4 + 6 = 10
            ("1001", "1010", "10011"), # 9 + 10 = 19
            ("1111", "1111", "11110"), # 15 + 15 = 30
            ("10000", "01111", "11111"), # 16 + 15 = 31
        ]
        
        for a, b, expected in test_cases:
            result = self.solution.addBinary(a, b)
            assert result == expected, f"Failed for {a} + {b}, expected {expected}, got {result}"
            
            # Verify by converting to decimal
            decimal_a = int(a, 2)
            decimal_b = int(b, 2)
            decimal_result = int(result, 2)
            assert decimal_result == decimal_a + decimal_b, \
                f"Mathematical error: {decimal_a} + {decimal_b} != {decimal_result}"
    
    def test_commutative_property(self):
        """Test that binary addition is commutative (a + b = b + a)."""
        test_pairs = [
            ("1", "10"),
            ("11", "101"),
            ("1010", "1111"),
            ("10101", "11011"),
            ("111000", "101010")
        ]
        
        for a, b in test_pairs:
            result1 = self.solution.addBinary(a, b)
            result2 = self.solution.addBinary(b, a)
            assert result1 == result2, f"Commutative property failed: {a} + {b} != {b} + {a}"


# Additional test class for stress testing
class TestAddBinaryStress:
    """Stress tests for the Add Binary solution."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_stress_random_patterns(self):
        """Stress test with various random-like patterns."""
        import random
        random.seed(42)  # For reproducibility
        
        for _ in range(100):
            # Generate random binary strings of varying lengths
            len_a = random.randint(1, 50)
            len_b = random.randint(1, 50)
            
            a = ''.join(random.choice('01') for _ in range(len_a))
            b = ''.join(random.choice('01') for _ in range(len_b))
            
            result = self.solution.addBinary(a, b)
            
            # Verify mathematical correctness
            decimal_a = int(a, 2)
            decimal_b = int(b, 2)
            decimal_result = int(result, 2)
            
            assert decimal_result == decimal_a + decimal_b, \
                f"Stress test failed for {a} + {b} = {result}"
    
    def test_boundary_stress_maximum_length(self):
        """Test with very long strings to check performance and correctness."""
        # Test with strings of length 1000 (reasonable for LeetCode constraints)
        long_a = "1" + "0" * 999  # Binary for 2^999
        long_b = "1"               # Binary for 1
        
        result = self.solution.addBinary(long_a, long_b)
        expected = "1" + "0" * 998 + "1"  # Binary for 2^999 + 1
        
        assert result == expected
        assert len(result) == 1000
