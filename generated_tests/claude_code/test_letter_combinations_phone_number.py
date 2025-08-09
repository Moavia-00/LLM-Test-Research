import pytest
import time
from itertools import product
from leetcode_problems.letter_combinations_phone_number import Solution


class TestLetterCombinationsPhoneNumber:
    """
    Test suite for the Letter Combinations of a Phone Number implementation.
    
    This tests the generation of all possible letter combinations that the 
    phone number could represent based on traditional phone keypad mapping.
    
    Phone keypad mapping:
    2: abc, 3: def, 4: ghi, 5: jkl, 6: mno, 7: pqrs, 8: tuv, 9: wxyz
    """
    
    def setup_method(self):
        self.solution = Solution()
        self.phone_map = {
            '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl', 
            '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
        }

    def test_empty_string_input(self):
        """Test with empty string input"""
        result = self.solution.letterCombinations("")
        assert result == []
        assert isinstance(result, list)

    def test_single_digit_combinations(self):
        """Test combinations for single digits"""
        # Test digit 2
        result = self.solution.letterCombinations("2")
        expected = ["a", "b", "c"]
        assert sorted(result) == sorted(expected)
        assert len(result) == 3
        
        # Test digit 3
        result = self.solution.letterCombinations("3")
        expected = ["d", "e", "f"]
        assert sorted(result) == sorted(expected)
        assert len(result) == 3
        
        # Test digit 7 (4 letters)
        result = self.solution.letterCombinations("7")
        expected = ["p", "q", "r", "s"]
        assert sorted(result) == sorted(expected)
        assert len(result) == 4
        
        # Test digit 9 (4 letters)
        result = self.solution.letterCombinations("9")
        expected = ["w", "x", "y", "z"]
        assert sorted(result) == sorted(expected)
        assert len(result) == 4

    def test_two_digit_combinations(self):
        """Test combinations for two digits"""
        # Test "23" - should have 3 * 3 = 9 combinations
        result = self.solution.letterCombinations("23")
        expected = ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]
        assert sorted(result) == sorted(expected)
        assert len(result) == 9
        
        # Test "79" - should have 4 * 4 = 16 combinations
        result = self.solution.letterCombinations("79")
        assert len(result) == 16
        
        # Verify some expected combinations for "79"
        assert "pw" in result
        assert "pz" in result
        assert "sw" in result
        assert "sz" in result

    def test_three_digit_combinations(self):
        """Test combinations for three digits"""
        # Test "234" - should have 3 * 3 * 3 = 27 combinations
        result = self.solution.letterCombinations("234")
        assert len(result) == 27
        
        # Verify some expected combinations
        assert "adg" in result
        assert "cfi" in result
        assert "beh" in result
        
        # Test that all combinations are unique
        assert len(result) == len(set(result))
        
        # Test that all combinations have correct length
        assert all(len(combo) == 3 for combo in result)

    def test_four_digit_combinations(self):
        """Test combinations for four digits"""
        # Test "2345" - should have 3 * 3 * 3 * 3 = 81 combinations
        result = self.solution.letterCombinations("2345")
        assert len(result) == 81
        
        # Verify some expected combinations
        assert "adgj" in result
        assert "cfil" in result
        assert "behk" in result
        
        # Test uniqueness and length
        assert len(result) == len(set(result))
        assert all(len(combo) == 4 for combo in result)

    def test_digits_with_four_letters(self):
        """Test digits that map to 4 letters (7 and 9)"""
        # Test "77" - should have 4 * 4 = 16 combinations
        result = self.solution.letterCombinations("77")
        assert len(result) == 16
        
        # Verify some combinations
        assert "pp" in result
        assert "ps" in result
        assert "sp" in result
        assert "ss" in result
        
        # Test "99" - should have 4 * 4 = 16 combinations
        result = self.solution.letterCombinations("99")
        assert len(result) == 16
        
        # Test "789" - should have 4 * 3 * 4 = 48 combinations
        result = self.solution.letterCombinations("789")
        assert len(result) == 48

    def test_mixed_digit_lengths(self):
        """Test combinations with mixed letter counts per digit"""
        # Test "27" - 3 letters * 4 letters = 12 combinations
        result = self.solution.letterCombinations("27")
        assert len(result) == 12
        
        # Test "79" - 4 letters * 4 letters = 16 combinations
        result = self.solution.letterCombinations("79")
        assert len(result) == 16
        
        # Test "372" - 3 * 4 * 3 = 36 combinations
        result = self.solution.letterCombinations("372")
        assert len(result) == 36

    def test_all_valid_digits(self):
        """Test that all valid digits (2-9) work correctly"""
        for digit in "23456789":
            result = self.solution.letterCombinations(digit)
            expected_length = len(self.phone_map[digit])
            assert len(result) == expected_length
            
            # Verify all letters from the digit are present
            for letter in self.phone_map[digit]:
                assert letter in result

    def test_combination_correctness_mathematical_validation(self):
        """Test mathematical correctness of combination counts"""
        test_cases = [
            ("2", 3),
            ("23", 9),
            ("234", 27),
            ("2345", 81),
            ("7", 4),
            ("79", 16),
            ("789", 48),
            ("27", 12),
            ("372", 36)
        ]
        
        for digits, expected_count in test_cases:
            result = self.solution.letterCombinations(digits)
            assert len(result) == expected_count, f"For digits '{digits}', expected {expected_count} combinations but got {len(result)}"

    def test_combination_content_validation(self):
        """Test that combinations contain correct letters"""
        result = self.solution.letterCombinations("23")
        
        # All combinations should be exactly 2 characters long
        assert all(len(combo) == 2 for combo in result)
        
        # First character should be from digit 2 (abc)
        assert all(combo[0] in "abc" for combo in result)
        
        # Second character should be from digit 3 (def)
        assert all(combo[1] in "def" for combo in result)
        
        # Should contain all possible combinations
        expected_first_chars = set(combo[0] for combo in result)
        expected_second_chars = set(combo[1] for combo in result)
        assert expected_first_chars == {"a", "b", "c"}
        assert expected_second_chars == {"d", "e", "f"}

    def test_order_independence_validation(self):
        """Test that result contains all expected combinations regardless of order"""
        result = self.solution.letterCombinations("24")
        
        # Generate expected combinations manually
        digit2_letters = "abc"
        digit4_letters = "ghi"
        expected = []
        for char1 in digit2_letters:
            for char2 in digit4_letters:
                expected.append(char1 + char2)
        
        # Should have same combinations (order doesn't matter)
        assert sorted(result) == sorted(expected)

    def test_string_vs_integer_input_handling(self):
        """Test that the implementation handles string conversion correctly"""
        # The code converts digits to string, so test various inputs
        result_string = self.solution.letterCombinations("23")
        
        # Test edge case where digits might be passed as different types
        # Note: The implementation does str(digits), so this tests that behavior
        assert len(result_string) == 9

    def test_performance_with_longer_sequences(self):
        """Test performance characteristics with longer digit sequences"""
        # Test 5 digits - should still be manageable
        start_time = time.time()
        result = self.solution.letterCombinations("23456")
        duration = time.time() - start_time
        
        # Should have 3^5 = 243 combinations
        assert len(result) == 243
        
        # Should complete in reasonable time
        assert duration < 1.0, f"Processing took too long: {duration} seconds"
        
        # Test 6 digits - 3^5 * 4 = 243 * 4 = 972 combinations
        start_time = time.time()
        result = self.solution.letterCombinations("234567")
        duration = time.time() - start_time
        
        assert len(result) == 972
        assert duration < 2.0, f"Processing took too long: {duration} seconds"

    def test_memory_efficiency_validation(self):
        """Test memory usage patterns and efficiency"""
        # Test that results don't contain duplicate entries (memory waste)
        result = self.solution.letterCombinations("2345")
        assert len(result) == len(set(result)), "Result contains duplicates"
        
        # Test that all strings are of expected length
        expected_length = 4
        assert all(len(combo) == expected_length for combo in result)

    def test_edge_case_longest_reasonable_input(self):
        """Test edge cases with longer inputs"""
        # Test 7 digits (getting into larger combination space)
        result = self.solution.letterCombinations("2345678")
        expected_count = 3 * 3 * 3 * 3 * 3 * 4 * 3  # 3^5 * 4 * 3 = 243 * 12 = 2916
        assert len(result) == expected_count
        
        # Verify all combinations are correct length
        assert all(len(combo) == 7 for combo in result)

    def test_boundary_single_character_results(self):
        """Test boundary conditions for single character results"""
        for digit in "23456789":
            result = self.solution.letterCombinations(digit)
            # Each result should be single character
            assert all(len(combo) == 1 for combo in result)
            # Should match expected letters
            expected_letters = list(self.phone_map[digit])
            assert sorted(result) == sorted(expected_letters)

    def test_algorithmic_correctness_cross_validation(self):
        """Cross-validate algorithm correctness using itertools.product"""
        test_cases = ["23", "234", "79", "2345"]
        
        for digits in test_cases:
            result = self.solution.letterCombinations(digits)
            
            # Generate expected result using itertools.product
            letter_groups = [self.phone_map[d] for d in digits]
            expected = [''.join(combo) for combo in product(*letter_groups)]
            
            # Should have same combinations
            assert sorted(result) == sorted(expected)
            assert len(result) == len(expected)


class TestLetterCombinationsErrorHandling:
    """
    Test suite for error handling and edge cases that might cause failures.
    """
    
    def setup_method(self):
        self.solution = Solution()

    def test_invalid_digit_handling(self):
        """Test behavior with invalid digits"""
        # The original implementation will raise KeyError for invalid digits
        invalid_digits = ["0", "1", "01", "10", "a", "2a", "2 3"]
        
        for invalid_input in invalid_digits:
            if any(d in "01" or not d.isdigit() for d in invalid_input if d.strip()):
                # These should raise KeyError due to missing mapping
                with pytest.raises(KeyError):
                    self.solution.letterCombinations(invalid_input)

    def test_none_input_handling(self):
        """Test behavior with None input"""
        # The implementation does str(digits), so None becomes "None"
        # This will cause KeyError when trying to access phoneMap["N"]
        with pytest.raises(KeyError):
            self.solution.letterCombinations(None)

    def test_numeric_input_handling(self):
        """Test behavior with numeric (non-string) input"""
        # Test integer input - gets converted to string
        result = self.solution.letterCombinations(23)
        expected = self.solution.letterCombinations("23")
        assert result == expected

    def test_whitespace_handling(self):
        """Test behavior with whitespace in input"""
        # Whitespace characters will cause KeyError
        with pytest.raises(KeyError):
            self.solution.letterCombinations(" ")
        
        with pytest.raises(KeyError):
            self.solution.letterCombinations("2 3")

    def test_edge_case_empty_after_conversion(self):
        """Test edge cases around empty string handling"""
        # Empty string
        result = self.solution.letterCombinations("")
        assert result == []
        
        # String that becomes empty after processing
        result = self.solution.letterCombinations("")
        assert result == []


class TestLetterCombinationsPerformance:
    """
    Test suite focusing on performance characteristics and scalability.
    """
    
    def setup_method(self):
        self.solution = Solution()

    def test_linear_time_complexity_validation(self):
        """Test that time complexity grows reasonably with input size"""
        # Test increasing input sizes
        test_sizes = [1, 2, 3, 4, 5]
        times = []
        
        for size in test_sizes:
            digits = "2" * size
            start_time = time.time()
            result = self.solution.letterCombinations(digits)
            duration = time.time() - start_time
            times.append(duration)
            
            # Verify correctness
            assert len(result) == 3 ** size

        # Each step should not dramatically increase time (allowing for variance)
        for i in range(1, len(times)):
            # Allow significant variance but catch exponential blowups
            assert times[i] < times[i-1] * 100, f"Time increased too dramatically: {times[i-1]} to {times[i]}"

    def test_memory_usage_patterns(self):
        """Test memory usage patterns"""
        # Test that memory usage is reasonable
        result = self.solution.letterCombinations("23456")
        
        # Should have 3^5 = 243 combinations
        assert len(result) == 243
        
        # Each string should be exactly 5 characters
        total_chars = sum(len(combo) for combo in result)
        expected_chars = 243 * 5
        assert total_chars == expected_chars

    def test_worst_case_performance(self):
        """Test worst-case performance scenarios"""
        # Worst case: digits with 4 letters each (7 and 9)
        worst_case_input = "7799"  # 4^4 = 256 combinations
        
        start_time = time.time()
        result = self.solution.letterCombinations(worst_case_input)
        duration = time.time() - start_time
        
        assert len(result) == 256
        assert duration < 1.0  # Should complete within 1 second

    def test_scalability_limits(self):
        """Test reasonable scalability limits"""
        # Test 8 digits - this creates a large number of combinations
        # but should still be manageable
        large_input = "23456789"  # 3^6 * 4^2 = 729 * 16 = 11,664 combinations
        
        start_time = time.time()
        result = self.solution.letterCombinations(large_input)
        duration = time.time() - start_time
        
        expected_count = 3 * 3 * 3 * 3 * 3 * 3 * 4 * 4  # 11,664
        assert len(result) == expected_count
        assert duration < 5.0  # Should complete within 5 seconds


class TestLetterCombinationsBugDetection:
    """
    Test suite designed to catch common bugs and implementation issues.
    """
    
    def setup_method(self):
        self.solution = Solution()

    def test_off_by_one_errors(self):
        """Test for off-by-one errors in iteration"""
        # Test single digit to ensure all letters are included
        result = self.solution.letterCombinations("7")
        assert len(result) == 4  # Should be exactly 4, not 3 or 5
        assert sorted(result) == ["p", "q", "r", "s"]

    def test_nested_loop_correctness(self):
        """Test nested loop logic correctness"""
        result = self.solution.letterCombinations("22")
        
        # Should have 3 * 3 = 9 combinations
        assert len(result) == 9
        
        # All combinations should be 2 characters
        assert all(len(combo) == 2 for combo in result)
        
        # Should have all combinations of 'a','b','c' with itself
        expected = ["aa", "ab", "ac", "ba", "bb", "bc", "ca", "cb", "cc"]
        assert sorted(result) == sorted(expected)

    def test_result_initialization_bug(self):
        """Test for bugs in result initialization"""
        # The algorithm starts with result = [''] which is correct
        # Test that empty string handling doesn't interfere
        result = self.solution.letterCombinations("2")
        assert len(result) == 3
        assert "" not in result  # Should not contain empty string

    def test_string_concatenation_correctness(self):
        """Test string concatenation logic"""
        result = self.solution.letterCombinations("23")
        
        # All results should be exactly 2 characters
        assert all(len(combo) == 2 for combo in result)
        
        # No result should be empty or too long
        assert all(combo != "" for combo in result)
        assert all(len(combo) <= 2 for combo in result)

    def test_variable_overwriting_bugs(self):
        """Test for variable overwriting bugs"""
        # Test that the algorithm correctly updates result variable
        result = self.solution.letterCombinations("234")
        
        # Should be exactly 27 combinations
        assert len(result) == 27
        
        # All should be 3 characters long
        assert all(len(combo) == 3 for combo in result)

    def test_phone_map_access_correctness(self):
        """Test correct access to phone mapping"""
        # Test that all valid digits can be processed
        for digit in "23456789":
            result = self.solution.letterCombinations(digit)
            assert len(result) > 0
            assert all(isinstance(combo, str) for combo in result)

    def test_edge_case_regression_prevention(self):
        """Test to prevent regression of edge cases"""
        # Test combinations that might cause issues
        edge_cases = [
            ("", []),  # Empty string
            ("2", ["a", "b", "c"]),  # Single digit
            ("23", 9),  # Two digits (count only)
        ]
        
        for digits, expected in edge_cases:
            result = self.solution.letterCombinations(digits)
            if isinstance(expected, list):
                assert sorted(result) == sorted(expected)
            else:
                assert len(result) == expected


class TestLetterCombinationsIntegration:
    """
    Integration test suite for comprehensive validation.
    """
    
    def setup_method(self):
        self.solution = Solution()

    def test_complete_algorithm_integration(self):
        """Test complete algorithm integration"""
        # Test a comprehensive case that exercises all parts
        result = self.solution.letterCombinations("2789")
        
        # Should have 3 * 4 * 3 * 4 = 144 combinations
        assert len(result) == 144
        
        # All combinations should be 4 characters
        assert all(len(combo) == 4 for combo in result)
        
        # First character should be from '2' (abc)
        first_chars = set(combo[0] for combo in result)
        assert first_chars == {"a", "b", "c"}
        
        # Last character should be from '9' (wxyz)
        last_chars = set(combo[-1] for combo in result)
        assert last_chars == {"w", "x", "y", "z"}

    def test_consistency_across_multiple_runs(self):
        """Test consistency across multiple runs"""
        digits = "234"
        
        # Run multiple times
        results = []
        for _ in range(5):
            result = self.solution.letterCombinations(digits)
            results.append(sorted(result))
        
        # All runs should produce identical results
        first_result = results[0]
        for result in results[1:]:
            assert result == first_result

    def test_comprehensive_validation_suite(self):
        """Comprehensive validation of the entire implementation"""
        test_cases = [
            ("", 0),
            ("2", 3),
            ("23", 9),
            ("234", 27),
            ("2345", 81),
            ("7", 4),
            ("79", 16),
            ("789", 48),
            ("23456789", 11664)
        ]
        
        for digits, expected_count in test_cases:
            result = self.solution.letterCombinations(digits)
            
            if expected_count == 0:
                assert result == []
            else:
                assert len(result) == expected_count
                assert all(isinstance(combo, str) for combo in result)
                assert len(set(result)) == len(result)  # No duplicates
                
                if digits:  # Non-empty
                    assert all(len(combo) == len(digits) for combo in result)

    def test_algorithm_mathematical_properties(self):
        """Test mathematical properties of the algorithm"""
        # Test that the number of combinations follows expected pattern
        # For n digits with letters counts [l1, l2, ..., ln], 
        # total combinations = l1 * l2 * ... * ln
        
        phone_map = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl', 
                    '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}
        
        test_inputs = ["23", "234", "789", "2345", "79", "27"]
        
        for digits in test_inputs:
            result = self.solution.letterCombinations(digits)
            
            # Calculate expected count
            expected_count = 1
            for digit in digits:
                expected_count *= len(phone_map[digit])
            
            assert len(result) == expected_count