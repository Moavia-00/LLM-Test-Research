import pytest
from leetcode_problems.letter_combinations_phone_number import Solution


class TestLetterCombinations:
    """Test suite for Solution.letterCombinations method"""
    
    def setup_method(self):
        """Setup test fixture"""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_single_digit_2(self):
        """Test single digit '2' returns correct combinations"""
        result = self.solution.letterCombinations("2")
        expected = ["a", "b", "c"]
        assert result == expected
    
    def test_single_digit_9(self):
        """Test single digit '9' returns correct combinations"""
        result = self.solution.letterCombinations("9")
        expected = ["w", "x", "y", "z"]
        assert result == expected
    
    def test_two_digits_23(self):
        """Test two digits '23' returns all combinations"""
        result = self.solution.letterCombinations("23")
        expected = ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
        assert result == expected
        assert len(result) == 9  # 3 * 3 combinations
    
    def test_three_digits_234(self):
        """Test three digits '234' returns all combinations"""
        result = self.solution.letterCombinations("234")
        expected = [
            "adg", "adh", "adi", "aeg", "aeh", "aei", "afg", "afh", "afi",
            "bdg", "bdh", "bdi", "beg", "beh", "bei", "bfg", "bfh", "bfi",
            "cdg", "cdh", "cdi", "ceg", "ceh", "cei", "cfg", "cfh", "cfi"
        ]
        assert result == expected
        assert len(result) == 27  # 3 * 3 * 3 combinations
    
    # Edge cases
    def test_empty_string(self):
        """Test empty string returns empty list"""
        result = self.solution.letterCombinations("")
        assert result == []
    
    def test_digit_with_four_letters_7(self):
        """Test digit '7' which maps to 4 letters"""
        result = self.solution.letterCombinations("7")
        expected = ["p", "q", "r", "s"]
        assert result == expected
        assert len(result) == 4
    
    def test_digit_with_four_letters_9(self):
        """Test digit '9' which maps to 4 letters"""
        result = self.solution.letterCombinations("9")
        expected = ["w", "x", "y", "z"]
        assert result == expected
        assert len(result) == 4
    
    def test_combination_with_four_letter_digits(self):
        """Test combination of digits that map to 4 letters each"""
        result = self.solution.letterCombinations("79")
        expected = [
            "pw", "px", "py", "pz",
            "qw", "qx", "qy", "qz", 
            "rw", "rx", "ry", "rz",
            "sw", "sx", "sy", "sz"
        ]
        assert result == expected
        assert len(result) == 16  # 4 * 4 combinations
    
    # Boundary conditions
    def test_all_valid_digits(self):
        """Test all valid digits 2-9"""
        for digit in "23456789":
            result = self.solution.letterCombinations(digit)
            assert len(result) > 0
            assert all(len(combo) == 1 for combo in result)
    
    def test_long_input_performance(self):
        """Test performance with longer input (4 digits)"""
        result = self.solution.letterCombinations("2345")
        # 3 * 3 * 3 * 3 = 81 combinations
        assert len(result) == 81
        assert all(len(combo) == 4 for combo in result)
        # Verify first and last combinations
        assert result[0] == "adgj"
        assert result[-1] == "cfil"
    
    # Error handling tests
    def test_invalid_digit_0_raises_keyerror(self):
        """Test that invalid digit '0' raises KeyError"""
        with pytest.raises(KeyError):
            self.solution.letterCombinations("0")
    
    def test_invalid_digit_1_raises_keyerror(self):
        """Test that invalid digit '1' raises KeyError"""
        with pytest.raises(KeyError):
            self.solution.letterCombinations("1")
    
    def test_invalid_character_raises_keyerror(self):
        """Test that invalid character 'a' raises KeyError"""
        with pytest.raises(KeyError):
            self.solution.letterCombinations("a")
    
    def test_mixed_valid_invalid_digits_raises_keyerror(self):
        """Test that mix of valid and invalid digits raises KeyError"""
        with pytest.raises(KeyError):
            self.solution.letterCombinations("21")
    
    # Type handling tests
    def test_integer_input_conversion(self):
        """Test that integer input is properly converted to string"""
        result = self.solution.letterCombinations(23)
        expected = ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
        assert result == expected
    
    def test_none_input_raises_keyerror(self):
        """Test that None input raises KeyError (converts to 'None' string)"""
        with pytest.raises(KeyError):
            self.solution.letterCombinations(None)
    
    # Comprehensive combination tests
    def test_all_digit_pairs_coverage(self):
        """Test various digit pairs for comprehensive coverage"""
        test_cases = [
            ("22", ["aa", "ab", "ac", "ba", "bb", "bc", "ca", "cb", "cc"]),
            ("25", ["aj", "ak", "al", "bj", "bk", "bl", "cj", "ck", "cl"]),
            ("78", ["pt", "pu", "pv", "qt", "qu", "qv", "rt", "ru", "rv", "st", "su", "sv"])
        ]
        
        for digits, expected in test_cases:
            result = self.solution.letterCombinations(digits)
            assert result == expected
    
    # Result validation tests
    def test_result_order_consistency(self):
        """Test that results are returned in consistent order"""
        result1 = self.solution.letterCombinations("23")
        result2 = self.solution.letterCombinations("23")
        assert result1 == result2
    
    def test_no_duplicate_combinations(self):
        """Test that no duplicate combinations are returned"""
        result = self.solution.letterCombinations("234")
        assert len(result) == len(set(result))
    
    def test_all_combinations_correct_length(self):
        """Test that all combinations have correct length"""
        test_inputs = ["2", "23", "234", "2345"]
        for digits in test_inputs:
            result = self.solution.letterCombinations(digits)
            expected_length = len(digits)
            assert all(len(combo) == expected_length for combo in result)
    
    # Mathematical correctness tests
    def test_combination_count_correctness(self):
        """Test that combination count matches mathematical expectation"""
        phone_map = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl', 
                    '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}
        
        test_cases = ["2", "23", "234", "789", "2468"]
        
        for digits in test_cases:
            result = self.solution.letterCombinations(digits)
            expected_count = 1
            for digit in digits:
                expected_count *= len(phone_map[digit])
            assert len(result) == expected_count
    
    # Memory efficiency test
    def test_memory_efficiency_large_input(self):
        """Test memory efficiency with moderately large input"""
        # 5 digits should produce 3^5 = 243 combinations
        result = self.solution.letterCombinations("22222")
        assert len(result) == 243
        # Verify sample combinations
        assert "aaaaa" in result
        assert "ccccc" in result
    
    # String conversion edge cases
    def test_string_conversion_edge_cases(self):
        """Test various string conversion scenarios"""
        # Test with leading zeros (should fail because '0' is not in phoneMap)
        with pytest.raises(KeyError):
            self.solution.letterCombinations("02")
    
    def test_whitespace_handling(self):
        """Test that whitespace in input raises KeyError"""
        with pytest.raises(KeyError):
            self.solution.letterCombinations(" 2")
        
        with pytest.raises(KeyError):
            self.solution.letterCombinations("2 ")
        
        with pytest.raises(KeyError):
            self.solution.letterCombinations("2 3")