import pytest
from leetcode_problems.add_binary import Solution


class TestAddBinary:
    def setup_method(self):
        self.solution = Solution()

    # Basic functionality tests
    def test_add_binary_example_1(self):
        """Test example 1: '11' + '1' = '100'"""
        assert self.solution.addBinary("11", "1") == "100"

    def test_add_binary_example_2(self):
        """Test example 2: '1010' + '1011' = '10101'"""
        assert self.solution.addBinary("1010", "1011") == "10101"

    # Edge cases - single digits
    def test_add_binary_single_zeros(self):
        """Test adding two zeros"""
        assert self.solution.addBinary("0", "0") == "0"

    def test_add_binary_single_ones(self):
        """Test adding two ones (produces carry)"""
        assert self.solution.addBinary("1", "1") == "10"

    def test_add_binary_zero_plus_one(self):
        """Test adding zero and one"""
        assert self.solution.addBinary("0", "1") == "1"
        assert self.solution.addBinary("1", "0") == "1"

    # Different length strings
    def test_add_binary_different_lengths_a_longer(self):
        """Test when first string is longer"""
        assert self.solution.addBinary("1111", "1") == "10000"
        assert self.solution.addBinary("1010", "11") == "1101"

    def test_add_binary_different_lengths_b_longer(self):
        """Test when second string is longer"""
        assert self.solution.addBinary("1", "1111") == "10000"
        assert self.solution.addBinary("11", "1010") == "1101"

    # Carry propagation tests
    def test_add_binary_multiple_carries(self):
        """Test cases that produce multiple consecutive carries"""
        assert self.solution.addBinary("111", "1") == "1000"
        assert self.solution.addBinary("1111", "1111") == "11110"

    def test_add_binary_carry_through_entire_string(self):
        """Test carry propagating through entire result"""
        assert self.solution.addBinary("111", "111") == "1110"

    # No carry cases
    def test_add_binary_no_carry_needed(self):
        """Test cases where no carry is needed"""
        assert self.solution.addBinary("101", "010") == "111"
        assert self.solution.addBinary("1000", "0100") == "1100"

    # Boundary conditions - very long strings
    def test_add_binary_long_strings(self):
        """Test with longer binary strings"""
        a = "1" * 50
        b = "1" * 50
        expected = "1" + "1" * 49 + "0"
        assert self.solution.addBinary(a, b) == expected

    def test_add_binary_long_different_lengths(self):
        """Test long strings of different lengths"""
        a = "1" * 100
        b = "1"
        expected = "1" + "0" * 100
        assert self.solution.addBinary(a, b) == expected

    # All zeros and ones patterns
    def test_add_binary_all_zeros(self):
        """Test adding strings of all zeros"""
        assert self.solution.addBinary("000", "000") == "000"
        assert self.solution.addBinary("0000", "0") == "0000"

    def test_add_binary_all_ones(self):
        """Test adding strings of all ones"""
        assert self.solution.addBinary("11", "11") == "110"
        assert self.solution.addBinary("111", "111") == "1110"

    # Mixed patterns
    def test_add_binary_alternating_patterns(self):
        """Test alternating bit patterns"""
        assert self.solution.addBinary("1010", "0101") == "1111"
        assert self.solution.addBinary("10101", "01010") == "11111"

    # Specific code path coverage
    def test_add_binary_first_string_exhausted_first(self):
        """Test path where first string is exhausted before second"""
        assert self.solution.addBinary("1", "101") == "110"
        assert self.solution.addBinary("11", "1001") == "1100"

    def test_add_binary_second_string_exhausted_first(self):
        """Test path where second string is exhausted before first"""
        assert self.solution.addBinary("101", "1") == "110"
        assert self.solution.addBinary("1001", "11") == "1100"

    def test_add_binary_both_strings_same_length_with_final_carry(self):
        """Test equal length strings that produce final carry"""
        assert self.solution.addBinary("11", "11") == "110"
        assert self.solution.addBinary("1111", "1111") == "11110"

    def test_add_binary_both_strings_same_length_no_final_carry(self):
        """Test equal length strings with no final carry"""
        assert self.solution.addBinary("10", "01") == "11"
        assert self.solution.addBinary("1010", "0101") == "1111"

    # Performance edge cases
    def test_add_binary_maximum_realistic_length(self):
        """Test with very long strings to verify performance"""
        # Create strings that would stress the algorithm
        a = "1" + "0" * 999  # 1000 characters
        b = "1"
        expected = "1" + "0" * 998 + "1"  # Adding 1 to the rightmost position
        assert self.solution.addBinary(a, b) == expected

    def test_add_binary_worst_case_carry_propagation(self):
        """Test worst case for carry propagation"""
        # This creates maximum carry propagation
        a = "1" + "1" * 50
        b = "1"
        expected = "1" + "0" * 51
        assert self.solution.addBinary(a, b) == expected

    # Validation tests for string format assumptions
    def test_add_binary_single_character_strings(self):
        """Test minimum valid input size"""
        assert self.solution.addBinary("0", "0") == "0"
        assert self.solution.addBinary("0", "1") == "1"
        assert self.solution.addBinary("1", "0") == "1"
        assert self.solution.addBinary("1", "1") == "10"

    # Comprehensive carry scenarios
    def test_add_binary_carry_scenarios(self):
        """Test various carry scenarios systematically"""
        test_cases = [
            ("1", "1", "10"),      # Simple carry
            ("11", "1", "100"),    # Carry with different lengths
            ("111", "1", "1000"),  # Multiple carries
            ("1111", "1", "10000"), # Maximum carries for length
            ("101", "111", "1100"), # Mixed carries
        ]
        
        for a, b, expected in test_cases:
            assert self.solution.addBinary(a, b) == expected
            # Test commutativity
            assert self.solution.addBinary(b, a) == expected