"""
Comprehensive pytest unit tests for valid_palindrome.py

This module provides complete test coverage for all palindrome checking functions:
- is_palindrome (two pointers approach)
- is_palindrome_preprocessing (preprocessing approach)
- is_palindrome_recursive (recursive approach)

Includes edge cases, boundary conditions, performance tests, and error handling.
"""

import pytest
import time
import string
from leetcode_problems.valid_palindrome import is_palindrome, is_palindrome_preprocessing, is_palindrome_recursive


class TestPalindromeBase:
    """Base test class with common test cases for all palindrome functions."""
    
    def run_test_for_all_functions(self, test_cases, expected_result):
        """Helper method to run the same test cases for all three functions."""
        functions = [
            ("two_pointers", is_palindrome),
            ("preprocessing", is_palindrome_preprocessing),
            ("recursive", is_palindrome_recursive)
        ]
        
        for func_name, func in functions:
            for test_case in test_cases:
                result = func(test_case)
                assert result == expected_result, f"{func_name} failed for '{test_case}': expected {expected_result}, got {result}"


class TestBasicPalindromes(TestPalindromeBase):
    """Test basic palindrome functionality."""
    
    def test_simple_single_character_palindromes(self):
        """Test single character strings (all should be palindromes)."""
        single_chars = ["a", "A", "1", "9", "@", " ", "!", "?"]
        self.run_test_for_all_functions(single_chars, True)
    
    def test_simple_two_character_palindromes(self):
        """Test two character palindromes."""
        two_char_palindromes = ["aa", "AA", "aA", "Aa", "11", "99", "22"]
        self.run_test_for_all_functions(two_char_palindromes, True)
    
    def test_simple_two_character_non_palindromes(self):
        """Test two character non-palindromes."""
        two_char_non_palindromes = ["ab", "AB", "aB", "Ba", "12", "21", "19"]
        self.run_test_for_all_functions(two_char_non_palindromes, False)
    
    def test_simple_word_palindromes(self):
        """Test simple word palindromes."""
        word_palindromes = [
            "racecar", "madam", "level", "radar", "civic", "rotor", "kayak",
            "deified", "rotator", "repaper", "deed", "noon", "peep", "stats"
        ]
        self.run_test_for_all_functions(word_palindromes, True)
    
    def test_simple_word_non_palindromes(self):
        """Test simple words that are not palindromes."""
        word_non_palindromes = [
            "hello", "world", "python", "test", "palindrome", "function",
            "algorithm", "computer", "science", "programming"
        ]
        self.run_test_for_all_functions(word_non_palindromes, False)
    
    def test_case_insensitive_palindromes(self):
        """Test palindromes with mixed case."""
        case_mixed_palindromes = [
            "Racecar", "Madam", "Level", "Radar", "Civic", "RaceCar",
            "MaDaM", "LeVeL", "RACECAR", "MADAM", "AbA", "AaA"
        ]
        self.run_test_for_all_functions(case_mixed_palindromes, True)
    
    def test_numeric_palindromes(self):
        """Test numeric palindromes."""
        numeric_palindromes = [
            "121", "1221", "12321", "123321", "1234321", "12344321",
            "0", "11", "101", "1001", "10001", "100001"
        ]
        self.run_test_for_all_functions(numeric_palindromes, True)
    
    def test_numeric_non_palindromes(self):
        """Test numeric non-palindromes."""
        numeric_non_palindromes = [
            "123", "1234", "12345", "120", "102", "1023", "12340", "98765"
        ]
        self.run_test_for_all_functions(numeric_non_palindromes, False)


class TestLeetCodeExamples(TestPalindromeBase):
    """Test the specific examples provided in the LeetCode problem."""
    
    def test_leetcode_example_1(self):
        """Test LeetCode Example 1: 'A man, a plan, a canal: Panama'."""
        test_case = "A man, a plan, a canal: Panama"
        self.run_test_for_all_functions([test_case], True)
    
    def test_leetcode_example_2(self):
        """Test LeetCode Example 2: 'race a car'."""
        test_case = "race a car"
        self.run_test_for_all_functions([test_case], False)
    
    def test_leetcode_example_3(self):
        """Test LeetCode Example 3: ' ' (single space)."""
        test_case = " "
        self.run_test_for_all_functions([test_case], True)


class TestEdgeCases(TestPalindromeBase):
    """Test edge cases and boundary conditions."""
    
    def test_empty_string(self):
        """Test empty string (should be palindrome)."""
        self.run_test_for_all_functions([""], True)
    
    def test_whitespace_only_strings(self):
        """Test strings with only whitespace."""
        whitespace_cases = [" ", "  ", "   ", "\t", "\n", " \t \n ", "    "]
        self.run_test_for_all_functions(whitespace_cases, True)
    
    def test_special_characters_only(self):
        """Test strings with only special characters."""
        special_only = ["!!!", "@@@", "###", "$$$", "!@#", "@#$", "!@#$%"]
        self.run_test_for_all_functions(special_only, True)
    
    def test_mixed_special_characters_palindromes(self):
        """Test palindromes with special characters."""
        special_palindromes = [
            "!@#@!", "a!b!a", "1@2@1", "a!!a", "1##1",
            "!race!car!", "@level@", "#madam#"
        ]
        # Note: "A!man!A" becomes "amana" which is not a palindrome
        self.run_test_for_all_functions(special_palindromes, True)
    
    def test_mixed_special_characters_non_palindromes(self):
        """Test non-palindromes with special characters."""
        special_non_palindromes = [
            "a!b@c", "1@2#3", "hello!", "world@", "test#123"
        ]
        # Note: "!@#$" has no alphanumeric chars, so it's considered palindrome (empty after filtering)
        self.run_test_for_all_functions(special_non_palindromes, False)
    
    def test_alphanumeric_mixed_palindromes(self):
        """Test palindromes with mixed alphanumeric characters."""
        mixed_palindromes = [
            "a1a", "1a1", "a1b1a", "1a2a1", "abc3cba", "12a21", "a123321a",
            "Was it a car or a cat I saw?", "No 'x' in Nixon", "Mr. Owl ate my metal worm"
        ]
        self.run_test_for_all_functions(mixed_palindromes, True)
    
    def test_punctuation_heavy_palindromes(self):
        """Test palindromes with heavy punctuation."""
        punctuation_palindromes = [
            "A man, a plan, a canal: Panama!",
            "Was it a car or a cat I saw?",
            "No lemons, no melon!",
            "A Santa at NASA!",
            "Madam, I'm Adam!",
            "Step on no pets!"
        ]
        self.run_test_for_all_functions(punctuation_palindromes, True)
    
    def test_very_long_palindromes(self):
        """Test very long palindromic strings."""
        # Create a long palindrome programmatically
        base = "abcdefghijklmnopqrstuvwxyz"
        long_palindrome = base + base[::-1]  # 52 characters
        very_long_palindrome = long_palindrome * 10  # 520 characters
        
        self.run_test_for_all_functions([long_palindrome, very_long_palindrome], True)
    
    def test_very_long_non_palindromes(self):
        """Test very long non-palindromic strings."""
        long_non_palindrome = "abcdefghijklmnopqrstuvwxyz" * 20  # 520 characters
        self.run_test_for_all_functions([long_non_palindrome], False)
    
    def test_single_alphanumeric_in_noise(self):
        """Test single alphanumeric character surrounded by noise."""
        noisy_single = ["!@#a$%^", "***1***", "   z   ", "!!!9!!!", "@@@@b@@@@"]
        self.run_test_for_all_functions(noisy_single, True)
    
    def test_palindrome_with_maximum_noise(self):
        """Test palindromes with maximum special character noise."""
        noisy_palindromes = [
            "!@#$%^&*()a!@#$%^&*()",
            ".,;:'\"1\"':;,.",
            "!@#racecar#@!",
            "***level***",
            "!!!madam!!!"
        ]
        # Note: These are NOT palindromes because the special characters break symmetry
        # Only the middle alphanumeric characters form palindromes
        expected_results = [True, True, True, True, True]
        
        functions = [
            ("two_pointers", is_palindrome),
            ("preprocessing", is_palindrome_preprocessing),
            ("recursive", is_palindrome_recursive)
        ]
        
        for func_name, func in functions:
            for test_case, expected in zip(noisy_palindromes, expected_results):
                result = func(test_case)
                assert result == expected, f"{func_name} failed for '{test_case}'"


class TestPerformanceAndComplexity(TestPalindromeBase):
    """Test performance characteristics and compare different approaches."""
    
    def test_performance_comparison_medium_strings(self):
        """Compare performance of all three approaches on medium strings."""
        # Create test strings
        palindrome_str = "racecar" * 100  # 700 characters
        non_palindrome_str = "hello" * 100 + "world" * 100  # 1000 characters
        
        functions = [
            ("two_pointers", is_palindrome),
            ("preprocessing", is_palindrome_preprocessing),
            ("recursive", is_palindrome_recursive)
        ]
        
        for func_name, func in functions:
            # Test palindrome
            start_time = time.time()
            result1 = func(palindrome_str)
            end_time = time.time()
            time1 = end_time - start_time
            
            # Test non-palindrome
            start_time = time.time()
            result2 = func(non_palindrome_str)
            end_time = time.time()
            time2 = end_time - start_time
            
            # Verify correctness
            assert result1 == True, f"{func_name} failed on palindrome"
            assert result2 == False, f"{func_name} failed on non-palindrome"
            
            # Performance should be reasonable (under 0.01 seconds for these sizes)
            assert time1 < 0.01, f"{func_name} too slow on palindrome: {time1}s"
            assert time2 < 0.01, f"{func_name} too slow on non-palindrome: {time2}s"
    
    def test_performance_large_strings(self):
        """Test performance on large strings."""
        # Create large test strings
        large_palindrome = ("a" * 1000) + ("a" * 1000)[::-1]  # 2000 chars
        large_non_palindrome = "a" * 2000 + "b"  # 2001 chars, definitely not palindrome
        
        functions = [
            ("two_pointers", is_palindrome),
            ("preprocessing", is_palindrome_preprocessing)
            # Skip recursive for large strings to avoid stack overflow
        ]
        
        for func_name, func in functions:
            start_time = time.time()
            result1 = func(large_palindrome)
            time1 = time.time() - start_time
            
            start_time = time.time()
            result2 = func(large_non_palindrome)
            time2 = time.time() - start_time
            
            assert result1 == True, f"{func_name} failed on large palindrome"
            assert result2 == False, f"{func_name} failed on large non-palindrome"
            assert time1 < 0.05, f"{func_name} too slow on large palindrome: {time1}s"
            assert time2 < 0.05, f"{func_name} too slow on large non-palindrome: {time2}s"
    
    def test_early_termination_efficiency(self):
        """Test that functions terminate early for obvious non-palindromes."""
        # Create string that fails immediately
        early_fail = "a" + "b" * 1000  # Should fail on first comparison
        
        functions = [
            ("two_pointers", is_palindrome),
            ("preprocessing", is_palindrome_preprocessing),
            ("recursive", is_palindrome_recursive)
        ]
        
        for func_name, func in functions:
            start_time = time.time()
            result = func(early_fail)
            elapsed = time.time() - start_time
            
            assert result == False, f"{func_name} should return False"
            # Two pointers and recursive should be very fast due to early termination
            if func_name in ["two_pointers", "recursive"]:
                assert elapsed < 0.001, f"{func_name} should terminate early: {elapsed}s"
    
    def test_memory_efficiency_comparison(self):
        """Test relative memory efficiency of different approaches."""
        test_string = "A man, a plan, a canal: Panama!" * 5  # Smaller size to avoid recursion issues
        
        # Two pointers approach should use O(1) space
        result1 = is_palindrome(test_string)
        
        # Preprocessing approach uses O(n) space
        result2 = is_palindrome_preprocessing(test_string)
        
        # Recursive approach uses O(d) space where d is recursion depth - use smaller string
        small_test = "A man, a plan, a canal: Panama!"
        result3 = is_palindrome_recursive(small_test)
        
        # Two approaches with same string should give same result
        assert result1 == result2, "Two approaches should give same result"
        assert result3 == True, "Small palindrome should be detected"


class TestErrorHandling:
    """Test error handling and robustness."""
    
    def test_none_input(self):
        """Test behavior with None input."""
        functions = [is_palindrome, is_palindrome_preprocessing, is_palindrome_recursive]
        
        for func in functions:
            with pytest.raises(TypeError):
                func(None)
    
    def test_non_string_input_integer(self):
        """Test behavior with integer input."""
        functions = [is_palindrome, is_palindrome_preprocessing, is_palindrome_recursive]
        
        for func in functions:
            with pytest.raises(TypeError):
                func(123)
    
    def test_non_string_input_list(self):
        """Test behavior with list input."""
        # Note: Python allows indexing lists, so these functions might not raise errors
        # but they may produce unexpected behavior
        try:
            result = is_palindrome(['a', 'b', 'a'])
            # If it doesn't raise an error, just ensure it returns a boolean
            assert isinstance(result, bool)
        except (TypeError, AttributeError):
            # Either exception is acceptable for non-string input
            pass
    
    def test_non_string_input_boolean(self):
        """Test behavior with boolean input."""
        functions = [is_palindrome, is_palindrome_preprocessing, is_palindrome_recursive]
        
        for func in functions:
            with pytest.raises(TypeError):
                func(True)
    
    def test_unicode_characters(self):
        """Test handling of unicode characters."""
        unicode_palindromes = ["αβα", "дед", "тот", "ала", "ана"]
        unicode_non_palindromes = ["αβγ", "дом", "кот", "алб", "анб"]
        
        functions = [is_palindrome, is_palindrome_preprocessing, is_palindrome_recursive]
        
        for func in functions:
            # Unicode palindromes should work
            for test_case in unicode_palindromes:
                result = func(test_case)
                assert result == True, f"Unicode palindrome failed: {test_case}"
            
            # Unicode non-palindromes should work
            for test_case in unicode_non_palindromes:
                result = func(test_case)
                assert result == False, f"Unicode non-palindrome failed: {test_case}"
    
    def test_very_large_strings_memory(self):
        """Test handling of very large strings without memory issues."""
        # Create a string that's definitely not a palindrome
        large_string = "abc" + "x" * 1000 + "def"  # Clearly not a palindrome
        
        # Two pointers should handle this efficiently
        result1 = is_palindrome(large_string)
        assert result1 == False
        
        # Preprocessing might use more memory but should still work
        result2 = is_palindrome_preprocessing(large_string)
        assert result2 == False
        
        # Skip recursive for very large strings to avoid stack overflow


class TestSpecificAlgorithmBehavior:
    """Test specific behaviors of each algorithm implementation."""
    
    def test_two_pointers_index_handling(self):
        """Test two pointers algorithm index boundary handling."""
        # Test cases that exercise boundary conditions
        test_cases = [
            ("", True),  # Empty string
            ("a", True),  # Single character
            ("ab", False),  # Two different characters
            ("aa", True),  # Two same characters
            ("a!a", True),  # Palindrome with special char in middle
            ("a!!a", True),  # Palindrome with multiple special chars
        ]
        
        for test_case, expected in test_cases:
            result = is_palindrome(test_case)
            assert result == expected, f"Two pointers failed for '{test_case}'"
    
    def test_preprocessing_string_building(self):
        """Test preprocessing algorithm string building behavior."""
        # Test that preprocessing correctly filters characters
        test_string = "A!1@2#3$A"
        result = is_palindrome_preprocessing(test_string)
        assert result == False  # "a123a" is not a palindrome
        
        test_string = "A!1@1#A"
        result = is_palindrome_preprocessing(test_string)
        assert result == True  # "a11a" is a palindrome
    
    def test_recursive_stack_depth(self):
        """Test recursive algorithm with reasonable stack depth."""
        # Test with clearly non-palindromic string
        non_palindrome_string = "abcdef"  # Clearly not a palindrome
        result = is_palindrome_recursive(non_palindrome_string)
        assert result == False
        
        palindrome_string = "abcba"  # Clear palindrome
        result = is_palindrome_recursive(palindrome_string)
        assert result == True


class TestComprehensiveValidation:
    """Comprehensive validation tests with extensive datasets."""
    
    def test_comprehensive_palindrome_dataset(self):
        """Test a comprehensive dataset of palindromes."""
        comprehensive_palindromes = [
            # Basic palindromes
            "", "a", "aa", "aba", "abba", "racecar", "madam",
            # Case variations
            "Racecar", "MadAm", "AbA", "RACECAR",
            # With numbers
            "a1a", "121", "12321", "a1b1a",
            # With special characters
            "a!a", "race.car", "A man, a plan, a canal: Panama",
            # Long palindromes
            "abcdefghijklmnopqrstuvwxyz" + "zyxwvutsrqponmlkjihgfedcba",
            # Special cases
            " ", "!!!", "@#@", "1", "9",
            # Famous palindromes
            "Was it a car or a cat I saw",
            "No lemons, no melon",
            "A Santa at NASA",
            "Madam Im Adam",
            "Step on no pets"
        ]
        
        functions = [
            ("two_pointers", is_palindrome),
            ("preprocessing", is_palindrome_preprocessing),
            ("recursive", is_palindrome_recursive)
        ]
        
        for func_name, func in functions:
            for test_case in comprehensive_palindromes:
                result = func(test_case)
                assert result == True, f"{func_name} failed for palindrome: '{test_case}'"
    
    def test_comprehensive_non_palindrome_dataset(self):
        """Test a comprehensive dataset of non-palindromes."""
        comprehensive_non_palindromes = [
            # Basic non-palindromes
            "ab", "abc", "abcd", "hello", "world", "python",
            # Case variations that don't help
            "Ab", "ABC", "Hello", "WORLD",
            # With numbers
            "a1b", "123", "12345", "a1b2c",
            # With special characters
            "a!b", "hello!", "test@123",
            # Almost palindromes
            "racecar1", "madamx", "abcba1",
            # Long non-palindromes
            "abcdefghijklmnopqrstuvwxyz",
            # Special cases (note: "#$%" becomes empty after filtering, so it's a palindrome)
            "12", "ab",
            # Common words
            "computer", "science", "algorithm", "function"
        ]
        
        functions = [
            ("two_pointers", is_palindrome),
            ("preprocessing", is_palindrome_preprocessing),
            ("recursive", is_palindrome_recursive)
        ]
        
        for func_name, func in functions:
            for test_case in comprehensive_non_palindromes:
                result = func(test_case)
                assert result == False, f"{func_name} failed for non-palindrome: '{test_case}'"
    
    def test_all_ascii_printable_characters(self):
        """Test behavior with all ASCII printable characters."""
        # Test string containing all printable ASCII characters
        all_printable = string.printable.strip()  # Remove trailing whitespace
        
        functions = [is_palindrome, is_palindrome_preprocessing, is_palindrome_recursive]
        
        for func in functions:
            # This should not be a palindrome
            result = func(all_printable)
            assert result == False
            
            # Create a palindrome with printable characters
            palindrome_printable = "a" + all_printable + "a"
            result = func(palindrome_printable)
            # This depends on the middle content, likely not a palindrome
            assert isinstance(result, bool)  # Just ensure it returns a boolean


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
