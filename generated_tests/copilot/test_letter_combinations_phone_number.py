import pytest
from leetcode_problems.letter_combinations_phone_number import Solution


class TestLetterCombinationsPhoneNumber:
    """Comprehensive test suite for the Letter Combinations of a Phone Number problem (LeetCode 17)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
        
        # Expected phone mapping for reference
        self.phone_map = {
            '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl', 
            '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
        }
    
    # Test empty and invalid inputs
    def test_empty_string_input(self):
        """Test with empty string input."""
        digits = ""
        result = self.solution.letterCombinations(digits)
        assert result == [], "Empty string should return empty list"
    
    def test_empty_string_explicit(self):
        """Test with explicitly empty string."""
        digits = ""
        result = self.solution.letterCombinations(digits)
        assert isinstance(result, list), "Should return a list"
        assert len(result) == 0, "Empty input should return empty list"
    
    # Test single digit inputs
    def test_single_digit_2(self):
        """Test with single digit '2'."""
        digits = "2"
        result = self.solution.letterCombinations(digits)
        expected = ["a", "b", "c"]
        assert sorted(result) == sorted(expected), f"Expected {expected}, got {result}"
        assert len(result) == 3, "Digit 2 should produce 3 combinations"
    
    def test_single_digit_3(self):
        """Test with single digit '3'."""
        digits = "3"
        result = self.solution.letterCombinations(digits)
        expected = ["d", "e", "f"]
        assert sorted(result) == sorted(expected), f"Expected {expected}, got {result}"
        assert len(result) == 3, "Digit 3 should produce 3 combinations"
    
    def test_single_digit_4(self):
        """Test with single digit '4'."""
        digits = "4"
        result = self.solution.letterCombinations(digits)
        expected = ["g", "h", "i"]
        assert sorted(result) == sorted(expected), f"Expected {expected}, got {result}"
        assert len(result) == 3, "Digit 4 should produce 3 combinations"
    
    def test_single_digit_5(self):
        """Test with single digit '5'."""
        digits = "5"
        result = self.solution.letterCombinations(digits)
        expected = ["j", "k", "l"]
        assert sorted(result) == sorted(expected), f"Expected {expected}, got {result}"
        assert len(result) == 3, "Digit 5 should produce 3 combinations"
    
    def test_single_digit_6(self):
        """Test with single digit '6'."""
        digits = "6"
        result = self.solution.letterCombinations(digits)
        expected = ["m", "n", "o"]
        assert sorted(result) == sorted(expected), f"Expected {expected}, got {result}"
        assert len(result) == 3, "Digit 6 should produce 3 combinations"
    
    def test_single_digit_7(self):
        """Test with single digit '7' (4 letters)."""
        digits = "7"
        result = self.solution.letterCombinations(digits)
        expected = ["p", "q", "r", "s"]
        assert sorted(result) == sorted(expected), f"Expected {expected}, got {result}"
        assert len(result) == 4, "Digit 7 should produce 4 combinations"
    
    def test_single_digit_8(self):
        """Test with single digit '8'."""
        digits = "8"
        result = self.solution.letterCombinations(digits)
        expected = ["t", "u", "v"]
        assert sorted(result) == sorted(expected), f"Expected {expected}, got {result}"
        assert len(result) == 3, "Digit 8 should produce 3 combinations"
    
    def test_single_digit_9(self):
        """Test with single digit '9' (4 letters)."""
        digits = "9"
        result = self.solution.letterCombinations(digits)
        expected = ["w", "x", "y", "z"]
        assert sorted(result) == sorted(expected), f"Expected {expected}, got {result}"
        assert len(result) == 4, "Digit 9 should produce 4 combinations"
    
    # Test two-digit combinations
    def test_two_digits_23(self):
        """Test with two digits '23'."""
        digits = "23"
        result = self.solution.letterCombinations(digits)
        expected = ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
        assert sorted(result) == sorted(expected), f"Expected {expected}, got {result}"
        assert len(result) == 9, "Digits 23 should produce 3*3=9 combinations"
    
    def test_two_digits_79(self):
        """Test with two digits '79' (both have 4 letters)."""
        digits = "79"
        result = self.solution.letterCombinations(digits)
        expected = [
            "pw", "px", "py", "pz",
            "qw", "qx", "qy", "qz", 
            "rw", "rx", "ry", "rz",
            "sw", "sx", "sy", "sz"
        ]
        assert sorted(result) == sorted(expected), f"Expected {expected}, got {result}"
        assert len(result) == 16, "Digits 79 should produce 4*4=16 combinations"
    
    def test_two_digits_mixed_length(self):
        """Test with two digits having different letter counts."""
        digits = "27"  # 2 has 3 letters, 7 has 4 letters
        result = self.solution.letterCombinations(digits)
        expected = [
            "ap", "aq", "ar", "as",
            "bp", "bq", "br", "bs",
            "cp", "cq", "cr", "cs"
        ]
        assert sorted(result) == sorted(expected), f"Expected {expected}, got {result}"
        assert len(result) == 12, "Digits 27 should produce 3*4=12 combinations"
    
    # Test three-digit combinations
    def test_three_digits_234(self):
        """Test with three digits '234'."""
        digits = "234"
        result = self.solution.letterCombinations(digits)
        
        # Should have 3*3*3 = 27 combinations
        assert len(result) == 27, "Digits 234 should produce 27 combinations"
        
        # Check a few specific combinations
        assert "adg" in result, "Should contain 'adg'"
        assert "cfi" in result, "Should contain 'cfi'"
        assert "beh" in result, "Should contain 'beh'"
        
        # Check all combinations are length 3
        for combo in result:
            assert len(combo) == 3, f"All combinations should be length 3, got '{combo}'"
    
    def test_three_digits_with_7_and_9(self):
        """Test three digits including 7 and 9 (which have 4 letters each)."""
        digits = "279"
        result = self.solution.letterCombinations(digits)
        
        # Should have 3*4*4 = 48 combinations
        assert len(result) == 48, "Digits 279 should produce 48 combinations"
        
        # Check specific combinations
        assert "apw" in result, "Should contain 'apw'"
        assert "csz" in result, "Should contain 'csz'"
        
        # Verify all combinations are length 3
        for combo in result:
            assert len(combo) == 3, f"All combinations should be length 3, got '{combo}'"
    
    # Test four-digit combinations
    def test_four_digits_2345(self):
        """Test with four digits '2345'."""
        digits = "2345"
        result = self.solution.letterCombinations(digits)
        
        # Should have 3*3*3*3 = 81 combinations
        assert len(result) == 81, "Digits 2345 should produce 81 combinations"
        
        # Check specific combinations
        assert "adgj" in result, "Should contain 'adgj'"
        assert "cfil" in result, "Should contain 'cfil'"
        
        # Verify all combinations are length 4
        for combo in result:
            assert len(combo) == 4, f"All combinations should be length 4, got '{combo}'"
    
    # Test edge cases with invalid digits (this will cause KeyError)
    def test_invalid_digit_0(self):
        """Test with invalid digit '0' (should raise KeyError)."""
        digits = "0"
        with pytest.raises(KeyError):
            self.solution.letterCombinations(digits)
    
    def test_invalid_digit_1(self):
        """Test with invalid digit '1' (should raise KeyError)."""
        digits = "1"
        with pytest.raises(KeyError):
            self.solution.letterCombinations(digits)
    
    def test_mixed_valid_invalid_digits(self):
        """Test with mix of valid and invalid digits."""
        digits = "21"  # 2 is valid, 1 is invalid
        with pytest.raises(KeyError):
            self.solution.letterCombinations(digits)
    
    # Test string vs integer inputs
    def test_string_input(self):
        """Test with string input."""
        digits = "23"
        result = self.solution.letterCombinations(digits)
        assert len(result) == 9, "String input should work correctly"
    
    def test_integer_input_converted_to_string(self):
        """Test with integer input (gets converted to string)."""
        digits = 23  # Integer input
        result = self.solution.letterCombinations(digits)
        assert len(result) == 9, "Integer input should be converted to string"
    
    # Test algorithm correctness
    def test_algorithm_order_preservation(self):
        """Test that algorithm preserves logical order."""
        digits = "23"
        result = self.solution.letterCombinations(digits)
        
        # First few results should follow pattern
        expected_start = ["ad", "ae", "af", "bd", "be", "bf"]
        actual_start = result[:6]
        assert actual_start == expected_start, f"Order should be preserved, got {actual_start}"
    
    def test_no_duplicate_combinations(self):
        """Test that no duplicate combinations are generated."""
        digits = "234"
        result = self.solution.letterCombinations(digits)
        
        # Convert to set and check length
        unique_results = set(result)
        assert len(unique_results) == len(result), "Should not have duplicate combinations"
    
    def test_all_characters_from_mapping(self):
        """Test that all generated characters come from the phone mapping."""
        digits = "2345"
        result = self.solution.letterCombinations(digits)
        
        expected_chars = set("abcdefghijkl")  # Letters from digits 2,3,4,5
        
        for combo in result:
            for char in combo:
                assert char in expected_chars, f"Character '{char}' not in expected mapping"
    
    # Test performance considerations
    def test_performance_single_digit(self):
        """Test performance with single digit."""
        import time
        
        digits = "7"  # Largest single digit mapping (4 letters)
        start_time = time.time()
        result = self.solution.letterCombinations(digits)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 0.01, f"Single digit should be very fast: {execution_time:.3f}s"
        assert len(result) == 4, "Should return 4 combinations for digit 7"
    
    def test_performance_moderate_input(self):
        """Test performance with moderate input size."""
        import time
        
        digits = "2345"  # 81 combinations
        start_time = time.time()
        result = self.solution.letterCombinations(digits)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 0.1, f"Moderate input should be fast: {execution_time:.3f}s"
        assert len(result) == 81, "Should return 81 combinations"
    
    def test_performance_larger_input(self):
        """Test performance with larger input."""
        import time
        
        digits = "23456"  # 3*3*3*3*3 = 243 combinations
        start_time = time.time()
        result = self.solution.letterCombinations(digits)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 0.5, f"Larger input should complete reasonably fast: {execution_time:.3f}s"
        assert len(result) == 243, "Should return 243 combinations"
    
    # Test mathematical properties
    def test_combination_count_formula(self):
        """Test that combination count follows mathematical formula."""
        test_cases = [
            ("2", 3),      # 3^1 = 3
            ("23", 9),     # 3^2 = 9  
            ("234", 27),   # 3^3 = 27
            ("7", 4),      # 4^1 = 4
            ("79", 16),    # 4^2 = 16
            ("27", 12),    # 3*4 = 12
        ]
        
        for digits, expected_count in test_cases:
            result = self.solution.letterCombinations(digits)
            assert len(result) == expected_count, \
                f"Digits '{digits}' should produce {expected_count} combinations, got {len(result)}"
    
    # Test return type validation
    def test_return_type_is_list(self):
        """Test that return type is always a list."""
        test_cases = ["", "2", "23", "234"]
        
        for digits in test_cases:
            result = self.solution.letterCombinations(digits)
            assert isinstance(result, list), f"Should return list for input '{digits}'"
    
    def test_return_elements_are_strings(self):
        """Test that all returned elements are strings."""
        digits = "234"
        result = self.solution.letterCombinations(digits)
        
        for combo in result:
            assert isinstance(combo, str), f"All combinations should be strings, got {type(combo)}"
    
    # Test specific edge cases in algorithm logic
    def test_algorithm_initial_state(self):
        """Test algorithm handles initial state correctly."""
        digits = "2"
        result = self.solution.letterCombinations(digits)
        
        # Should start with [''] and build from there
        expected = ["a", "b", "c"]
        assert sorted(result) == sorted(expected), "Should handle initial state correctly"
    
    def test_algorithm_iterative_building(self):
        """Test that algorithm builds combinations iteratively."""
        digits = "22"  # Same digit twice
        result = self.solution.letterCombinations(digits)
        
        expected = ["aa", "ab", "ac", "ba", "bb", "bc", "ca", "cb", "cc"]
        assert sorted(result) == sorted(expected), "Should build combinations iteratively"
        assert len(result) == 9, "Should produce 9 combinations for '22'"
    
    # Test boundary conditions
    def test_maximum_reasonable_input(self):
        """Test with maximum reasonable input size."""
        digits = "234567"  # 6 digits: 3*3*3*3*4*4 = 972 combinations
        result = self.solution.letterCombinations(digits)
        
        assert len(result) == 972, "Should handle 6-digit input"
        
        # Verify all combinations have correct length
        for combo in result:
            assert len(combo) == 6, "All combinations should be length 6"
    
    # Test special character handling in phone map
    def test_phone_map_coverage(self):
        """Test that all digits in phone map are handled."""
        for digit in "23456789":
            result = self.solution.letterCombinations(digit)
            expected_length = len(self.phone_map[digit])
            assert len(result) == expected_length, \
                f"Digit '{digit}' should produce {expected_length} combinations"
    
    # Test string concatenation behavior
    def test_string_concatenation_correctness(self):
        """Test that string concatenation works correctly."""
        digits = "23"
        result = self.solution.letterCombinations(digits)
        
        # Each result should be exactly 2 characters
        for combo in result:
            assert len(combo) == 2, f"Each combination should be 2 chars, got '{combo}'"
            
            # First char should be from digit 2, second from digit 3
            assert combo[0] in "abc", f"First char should be from digit 2, got '{combo[0]}'"
            assert combo[1] in "def", f"Second char should be from digit 3, got '{combo[1]}'"
    
    # Test algorithm state management
    def test_result_list_updates(self):
        """Test that result list is properly updated in each iteration."""
        digits = "234"
        result = self.solution.letterCombinations(digits)
        
        # Final result should have all combinations of length 3
        assert all(len(combo) == 3 for combo in result), "All final combinations should be length 3"
        
        # Should have correct total count
        assert len(result) == 27, "Should have 27 total combinations"
    
    # Test comprehensive examples
    def test_comprehensive_example_1(self):
        """Test comprehensive example with mixed digit types."""
        digits = "2789"  # 3*4*3*4 = 144 combinations
        result = self.solution.letterCombinations(digits)
        
        assert len(result) == 144, "Should produce 144 combinations"
        
        # Check some specific combinations
        assert "aptz" in result, "Should contain 'aptz'"
        assert "csvz" in result, "Should contain 'csvz'"
        
        # All should be length 4
        for combo in result:
            assert len(combo) == 4, "All combinations should be length 4"
    
    def test_comprehensive_example_2(self):
        """Test another comprehensive example."""
        digits = "5678"
        result = self.solution.letterCombinations(digits)
        
        # 3*6*4*3 wait, that's wrong. Let me recalculate:
        # 5: jkl (3), 6: mno (3), 7: pqrs (4), 8: tuv (3) = 3*3*4*3 = 108
        assert len(result) == 108, "Should produce 108 combinations"
        
        # Check specific combinations
        assert "jmpt" in result, "Should contain 'jmpt'"
        assert "lopt" in result, "Should contain 'lopt'"
    
    # Test error handling robustness
    def test_robustness_with_various_inputs(self):
        """Test robustness with various input types."""
        valid_test_cases = [
            ("2", 3),
            ("23", 9), 
            ("234", 27),
            ("7", 4),
            ("79", 16)
        ]
        
        for digits, expected_count in valid_test_cases:
            result = self.solution.letterCombinations(digits)
            assert len(result) == expected_count, \
                f"Failed for '{digits}': expected {expected_count}, got {len(result)}"
            
            # All results should be non-empty strings
            for combo in result:
                assert combo, f"All combinations should be non-empty, got '{combo}'"
                assert isinstance(combo, str), f"All combinations should be strings"
    
    # Test digit repetition
    def test_repeated_digits(self):
        """Test with repeated digits."""
        digits = "333"
        result = self.solution.letterCombinations(digits)
        
        # Should have 3^3 = 27 combinations
        assert len(result) == 27, "Should produce 27 combinations for '333'"
        
        # Check some specific combinations
        assert "ddd" in result, "Should contain 'ddd'"
        assert "def" in result, "Should contain 'def'"
        assert "fed" in result, "Should contain 'fed'"
        assert "fff" in result, "Should contain 'fff'"
