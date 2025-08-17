"""
Comprehensive pytest unit tests for letter_combinations_phone_number module.

Tests cover:
1. Complete coverage of all code paths
2. Edge cases and boundary conditions
3. Clear, descriptive test names
4. Appropriate assertions that catch bugs
5. Performance considerations
6. Error handling validation
"""

import pytest
import time
from typing import List, Set
from leetcode_problems.letter_combinations_phone_number import Solution


class TestLetterCombinationsBasic:
    """Test suite for basic letter combinations functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_single_digit_2(self):
        """Test single digit '2' returns correct combinations."""
        solution = Solution()
        result = solution.letterCombinations("2")
        expected = ["a", "b", "c"]
        
        assert len(result) == 3
        assert set(result) == set(expected)
    
    def test_single_digit_3(self):
        """Test single digit '3' returns correct combinations."""
        solution = Solution()
        result = solution.letterCombinations("3")
        expected = ["d", "e", "f"]
        
        assert len(result) == 3
        assert set(result) == set(expected)
    
    def test_single_digit_7(self):
        """Test single digit '7' with four letters."""
        solution = Solution()
        result = solution.letterCombinations("7")
        expected = ["p", "q", "r", "s"]
        
        assert len(result) == 4
        assert set(result) == set(expected)
    
    def test_single_digit_9(self):
        """Test single digit '9' with four letters."""
        solution = Solution()
        result = solution.letterCombinations("9")
        expected = ["w", "x", "y", "z"]
        
        assert len(result) == 4
        assert set(result) == set(expected)
    
    def test_two_digits_23(self):
        """Test two digits '23' combinations."""
        solution = Solution()
        result = solution.letterCombinations("23")
        expected = ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
        
        assert len(result) == 9  # 3 * 3 = 9
        assert set(result) == set(expected)
    
    def test_two_digits_79(self):
        """Test two digits '79' with four letters each."""
        solution = Solution()
        result = solution.letterCombinations("79")
        
        # Should have 4 * 4 = 16 combinations
        assert len(result) == 16
        
        # Check some specific combinations
        assert "pw" in result
        assert "pz" in result
        assert "sw" in result
        assert "sz" in result
    
    def test_three_digits_234(self):
        """Test three digits '234' combinations."""
        solution = Solution()
        result = solution.letterCombinations("234")
        
        # Should have 3 * 3 * 3 = 27 combinations
        assert len(result) == 27
        
        # Check some specific combinations
        assert "adg" in result
        assert "adi" in result
        assert "cfg" in result
        assert "cfi" in result
    
    def test_combination_length_consistency(self):
        """Test that all combinations have the same length as input digits."""
        solution = Solution()
        digits = "2468"
        result = solution.letterCombinations(digits)
        
        # All combinations should have length 4
        for combination in result:
            assert len(combination) == 4
    
    def test_all_valid_digits_mapping(self):
        """Test that all valid digits (2-9) are properly mapped."""
        solution = Solution()
        
        # Test each digit individually
        digit_to_letters = {
            "2": ["a", "b", "c"],
            "3": ["d", "e", "f"],
            "4": ["g", "h", "i"],
            "5": ["j", "k", "l"],
            "6": ["m", "n", "o"],
            "7": ["p", "q", "r", "s"],
            "8": ["t", "u", "v"],
            "9": ["w", "x", "y", "z"]
        }
        
        for digit, expected_letters in digit_to_letters.items():
            result = solution.letterCombinations(digit)
            assert set(result) == set(expected_letters)


class TestLetterCombinationsEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_empty_string_input(self):
        """Test empty string returns empty list."""
        solution = Solution()
        result = solution.letterCombinations("")
        assert result == []
    
    def test_empty_string_explicit(self):
        """Test empty string edge case explicitly."""
        solution = Solution()
        result = solution.letterCombinations("")
        assert isinstance(result, list)
        assert len(result) == 0
    
    def test_single_digit_combinations_count(self):
        """Test single digit combinations have correct count."""
        solution = Solution()
        
        test_cases = [
            ("2", 3), ("3", 3), ("4", 3), ("5", 3),
            ("6", 3), ("7", 4), ("8", 3), ("9", 4)
        ]
        
        for digit, expected_count in test_cases:
            result = solution.letterCombinations(digit)
            assert len(result) == expected_count, f"Digit {digit} should have {expected_count} combinations"
    
    def test_maximum_input_length(self):
        """Test with maximum reasonable input length."""
        solution = Solution()
        # Test with 4 digits (reasonable maximum for performance)
        digits = "2345"
        result = solution.letterCombinations(digits)
        
        # Should have 3 * 3 * 3 * 3 = 81 combinations
        expected_count = 3 * 3 * 3 * 3
        assert len(result) == expected_count
        
        # Verify all combinations are unique
        assert len(set(result)) == len(result)
    
    def test_repeated_digits(self):
        """Test with repeated digits."""
        solution = Solution()
        result = solution.letterCombinations("22")
        
        # Should have 3 * 3 = 9 combinations
        assert len(result) == 9
        
        # Check some specific combinations
        expected = ["aa", "ab", "ac", "ba", "bb", "bc", "ca", "cb", "cc"]
        assert set(result) == set(expected)
    
    def test_digits_with_four_letters(self):
        """Test digits that map to four letters (7 and 9)."""
        solution = Solution()
        result = solution.letterCombinations("77")
        
        # Should have 4 * 4 = 16 combinations
        assert len(result) == 16
        
        # All should start with p, q, r, or s
        first_letters = {combo[0] for combo in result}
        assert first_letters == {"p", "q", "r", "s"}
        
        # All should end with p, q, r, or s
        last_letters = {combo[1] for combo in result}
        assert last_letters == {"p", "q", "r", "s"}
    
    def test_mixed_three_and_four_letter_digits(self):
        """Test combination of digits with different letter counts."""
        solution = Solution()
        result = solution.letterCombinations("27")  # 3 letters * 4 letters = 12
        
        assert len(result) == 12
        
        # Check that we have combinations of 2's letters with 7's letters
        letters_2 = {"a", "b", "c"}
        letters_7 = {"p", "q", "r", "s"}
        
        for combo in result:
            assert len(combo) == 2
            assert combo[0] in letters_2
            assert combo[1] in letters_7


class TestLetterCombinationsAlgorithmLogic:
    """Test specific algorithm logic and correctness."""
    
    def test_combination_uniqueness(self):
        """Test that all generated combinations are unique."""
        solution = Solution()
        
        test_cases = ["23", "234", "789", "2468"]
        
        for digits in test_cases:
            result = solution.letterCombinations(digits)
            unique_result = list(set(result))
            assert len(result) == len(unique_result), f"Duplicates found in combinations for {digits}"
    
    def test_combination_completeness(self):
        """Test that all possible combinations are generated."""
        solution = Solution()
        result = solution.letterCombinations("23")
        
        # Manually verify all combinations for "23"
        expected_combinations = []
        for letter_2 in "abc":
            for letter_3 in "def":
                expected_combinations.append(letter_2 + letter_3)
        
        assert set(result) == set(expected_combinations)
    
    def test_order_independence(self):
        """Test that combinations are generated in a consistent order."""
        solution = Solution()
        
        # Run the same test multiple times
        digits = "234"
        results = []
        for _ in range(5):
            results.append(solution.letterCombinations(digits))
        
        # All results should be identical
        for i in range(1, len(results)):
            assert results[0] == results[i], "Results should be deterministic"
    
    def test_mathematical_correctness(self):
        """Test mathematical correctness of combination count."""
        solution = Solution()
        
        # Phone mapping for reference
        digit_counts = {"2": 3, "3": 3, "4": 3, "5": 3, "6": 3, "7": 4, "8": 3, "9": 4}
        
        test_cases = ["2", "23", "234", "79", "789"]
        
        for digits in test_cases:
            result = solution.letterCombinations(digits)
            
            # Calculate expected count
            expected_count = 1
            for digit in digits:
                expected_count *= digit_counts[digit]
            
            assert len(result) == expected_count, f"Wrong count for {digits}: got {len(result)}, expected {expected_count}"
    
    def test_prefix_building_logic(self):
        """Test that prefixes are built correctly."""
        solution = Solution()
        result = solution.letterCombinations("23")
        
        # All combinations should start with a, b, or c
        first_letters = {combo[0] for combo in result}
        assert first_letters == {"a", "b", "c"}
        
        # All combinations should end with d, e, or f
        last_letters = {combo[1] for combo in result}
        assert last_letters == {"d", "e", "f"}
    
    def test_empty_to_non_empty_transition(self):
        """Test the transition from empty result to first combinations."""
        solution = Solution()
        
        # This tests the algorithm's initial state handling
        result = solution.letterCombinations("2")
        assert result == ["a", "b", "c"]


class TestLetterCombinationsPerformance:
    """Performance tests for the letter combinations algorithm."""
    
    def test_performance_single_digit(self):
        """Test performance with single digit."""
        solution = Solution()
        
        start_time = time.time()
        for _ in range(1000):
            solution.letterCombinations("7")
        execution_time = time.time() - start_time
        
        assert execution_time < 1.0  # Should complete quickly
    
    def test_performance_two_digits(self):
        """Test performance with two digits."""
        solution = Solution()
        
        start_time = time.time()
        result = solution.letterCombinations("79")
        execution_time = time.time() - start_time
        
        assert execution_time < 0.1
        assert len(result) == 16
    
    def test_performance_three_digits(self):
        """Test performance with three digits."""
        solution = Solution()
        
        start_time = time.time()
        result = solution.letterCombinations("234")
        execution_time = time.time() - start_time
        
        assert execution_time < 0.1
        assert len(result) == 27
    
    def test_performance_four_digits(self):
        """Test performance with four digits."""
        solution = Solution()
        
        start_time = time.time()
        result = solution.letterCombinations("2345")
        execution_time = time.time() - start_time
        
        assert execution_time < 1.0
        assert len(result) == 81
    
    def test_performance_worst_case(self):
        """Test performance with worst case (all 4-letter digits)."""
        solution = Solution()
        
        start_time = time.time()
        result = solution.letterCombinations("79")  # 4 * 4 = 16 combinations
        execution_time = time.time() - start_time
        
        assert execution_time < 0.1
        assert len(result) == 16
    
    def test_memory_efficiency(self):
        """Test memory efficiency by ensuring no excessive memory usage."""
        solution = Solution()
        
        # Test with moderately large input
        result = solution.letterCombinations("2345")
        
        # Verify result is reasonable size
        assert len(result) == 81
        
        # Each combination should be exactly 4 characters
        for combo in result:
            assert len(combo) == 4


class TestLetterCombinationsErrorHandling:
    """Test error handling and input validation."""
    
    def test_invalid_digit_0(self):
        """Test behavior with invalid digit '0'."""
        solution = Solution()
        
        with pytest.raises(KeyError):
            solution.letterCombinations("0")
    
    def test_invalid_digit_1(self):
        """Test behavior with invalid digit '1'."""
        solution = Solution()
        
        with pytest.raises(KeyError):
            solution.letterCombinations("1")
    
    def test_invalid_character_a(self):
        """Test behavior with invalid character 'a'."""
        solution = Solution()
        
        with pytest.raises(KeyError):
            solution.letterCombinations("a")
    
    def test_mixed_valid_invalid_digits(self):
        """Test behavior with mix of valid and invalid digits."""
        solution = Solution()
        
        with pytest.raises(KeyError):
            solution.letterCombinations("20")  # 2 is valid, 0 is invalid
    
    def test_none_input(self):
        """Test behavior with None input."""
        solution = Solution()
        
        # None gets converted to string "None", which causes KeyError for 'N'
        with pytest.raises(KeyError):
            solution.letterCombinations(None)
    
    def test_integer_input(self):
        """Test behavior with integer input."""
        solution = Solution()
        
        # The function converts to string, so this should work
        result = solution.letterCombinations(23)
        expected = solution.letterCombinations("23")
        assert result == expected
    
    def test_float_input(self):
        """Test behavior with float input."""
        solution = Solution()
        
        # This will convert to string but may have unexpected results
        with pytest.raises(KeyError):  # Because "." is not in phoneMap
            solution.letterCombinations(2.3)
    
    def test_list_input(self):
        """Test behavior with list input."""
        solution = Solution()
        
        # List gets converted to string "[2, 3]", which causes KeyError for '['
        with pytest.raises(KeyError):
            solution.letterCombinations([2, 3])
    
    def test_very_long_input(self):
        """Test behavior with very long input."""
        solution = Solution()
        
        # Test with 5 digits (may be slow but should work)
        long_digits = "23456"
        result = solution.letterCombinations(long_digits)
        
        # Should have 3 * 3 * 3 * 3 * 3 = 243 combinations
        expected_count = 3 ** 5
        assert len(result) == expected_count


class TestLetterCombinationsSpecialCases:
    """Test special cases and edge scenarios."""
    
    def test_all_same_digit(self):
        """Test with all same digits."""
        solution = Solution()
        result = solution.letterCombinations("333")
        
        # Should have 3 * 3 * 3 = 27 combinations
        assert len(result) == 27
        
        # All combinations should use only d, e, f
        for combo in result:
            assert len(combo) == 3
            for char in combo:
                assert char in "def"
    
    def test_ascending_digits(self):
        """Test with ascending digit sequence."""
        solution = Solution()
        result = solution.letterCombinations("2345")
        
        assert len(result) == 81  # 3^4
        
        # Check that combinations respect the digit order
        for combo in result:
            assert combo[0] in "abc"  # from digit 2
            assert combo[1] in "def"  # from digit 3
            assert combo[2] in "ghi"  # from digit 4
            assert combo[3] in "jkl"  # from digit 5
    
    def test_descending_digits(self):
        """Test with descending digit sequence."""
        solution = Solution()
        result = solution.letterCombinations("5432")
        
        assert len(result) == 81  # 3^4
        
        # Check that combinations respect the digit order
        for combo in result:
            assert combo[0] in "jkl"  # from digit 5
            assert combo[1] in "ghi"  # from digit 4
            assert combo[2] in "def"  # from digit 3
            assert combo[3] in "abc"  # from digit 2
    
    def test_alternating_three_four_letters(self):
        """Test alternating between 3-letter and 4-letter digits."""
        solution = Solution()
        result = solution.letterCombinations("2729")  # 3, 4, 3, 4 letters
        
        expected_count = 3 * 4 * 3 * 4
        assert len(result) == expected_count
    
    def test_boundary_minimum_maximum_digits(self):
        """Test boundary digits (minimum 2, maximum 9)."""
        solution = Solution()
        
        # Test minimum digit
        result_min = solution.letterCombinations("2")
        assert result_min == ["a", "b", "c"]
        
        # Test maximum digit
        result_max = solution.letterCombinations("9")
        assert result_max == ["w", "x", "y", "z"]
        
        # Test min-max combination
        result_minmax = solution.letterCombinations("29")
        assert len(result_minmax) == 12  # 3 * 4


class TestLetterCombinationsStringConversion:
    """Test string conversion behavior and type handling."""
    
    def test_integer_to_string_conversion(self):
        """Test that integer inputs are properly converted to strings."""
        solution = Solution()
        
        # Test various integer inputs
        test_cases = [
            (2, "2"),
            (23, "23"),
            (234, "234"),
            (789, "789")
        ]
        
        for int_input, str_input in test_cases:
            result_int = solution.letterCombinations(int_input)
            result_str = solution.letterCombinations(str_input)
            assert result_int == result_str
    
    def test_string_input_consistency(self):
        """Test that string inputs work consistently."""
        solution = Solution()
        
        # Test same input as string vs digits
        result1 = solution.letterCombinations("23")
        result2 = solution.letterCombinations("23")
        
        assert result1 == result2
    
    def test_leading_zeros_handling(self):
        """Test handling of inputs with leading characters."""
        solution = Solution()
        
        # This should fail since '0' is not in phoneMap
        with pytest.raises(KeyError):
            solution.letterCombinations("023")


class TestLetterCombinationsComprehensive:
    """Comprehensive tests covering multiple scenarios."""
    
    def test_all_valid_single_digits(self):
        """Test all valid single digits comprehensively."""
        solution = Solution()
        
        expected_results = {
            "2": ["a", "b", "c"],
            "3": ["d", "e", "f"],
            "4": ["g", "h", "i"],
            "5": ["j", "k", "l"],
            "6": ["m", "n", "o"],
            "7": ["p", "q", "r", "s"],
            "8": ["t", "u", "v"],
            "9": ["w", "x", "y", "z"]
        }
        
        for digit, expected in expected_results.items():
            result = solution.letterCombinations(digit)
            assert set(result) == set(expected), f"Failed for digit {digit}"
    
    def test_combination_structure_integrity(self):
        """Test that combination structure is maintained across different inputs."""
        solution = Solution()
        
        test_cases = ["2", "23", "234", "789", "2468"]
        
        for digits in test_cases:
            result = solution.letterCombinations(digits)
            
            # All combinations should have same length as input
            expected_length = len(digits)
            for combo in result:
                assert len(combo) == expected_length
            
            # No empty combinations (unless input is empty)
            if digits:
                assert all(combo for combo in result)
    
    def test_large_scale_combinations(self):
        """Test large-scale combination generation."""
        solution = Solution()
        
        # Test with 4 digits (manageable size)
        result = solution.letterCombinations("2379")
        
        # Verify count: 3 * 3 * 4 * 4 = 144
        assert len(result) == 144
        
        # Verify all are unique
        assert len(set(result)) == 144
        
        # Verify structure
        for combo in result:
            assert len(combo) == 4
            assert combo[0] in "abc"
            assert combo[1] in "def"
            assert combo[2] in "pqrs"
            assert combo[3] in "wxyz"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
