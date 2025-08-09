import pytest
import time
from leetcode_problems.longest_palindromic_substring import (
    longest_palindrome, 
    longest_palindrome_dp, 
    longest_palindrome_manacher
)


class TestLongestPalindromeBasic:
    """Test basic functionality for expand around centers approach."""
    
    def test_example_cases(self):
        assert longest_palindrome("babad") in ["bab", "aba"]
        assert longest_palindrome("cbbd") == "bb"
    
    def test_single_character(self):
        assert longest_palindrome("a") == "a"
        assert longest_palindrome("z") == "z"
    
    def test_two_characters_palindrome(self):
        assert longest_palindrome("aa") == "aa"
        assert longest_palindrome("bb") == "bb"
    
    def test_two_characters_non_palindrome(self):
        assert longest_palindrome("ab") in ["a", "b"]
        assert longest_palindrome("xy") in ["x", "y"]
    
    def test_all_same_characters(self):
        assert longest_palindrome("aaaa") == "aaaa"
        assert longest_palindrome("bbbb") == "bbbb"
    
    def test_odd_length_palindrome(self):
        assert longest_palindrome("racecar") == "racecar"
        assert longest_palindrome("level") == "level"
    
    def test_even_length_palindrome(self):
        assert longest_palindrome("abba") == "abba"
        assert longest_palindrome("deed") == "deed"
    
    def test_palindrome_at_beginning(self):
        assert longest_palindrome("abaxyz") == "aba"
    
    def test_palindrome_at_end(self):
        assert longest_palindrome("xyzaba") == "aba"
    
    def test_palindrome_in_middle(self):
        assert longest_palindrome("xyzabaxyz") == "aba"
    
    def test_multiple_palindromes_same_length(self):
        result = longest_palindrome("abacabad")
        assert result == "abacaba"
    
    def test_no_palindrome_longer_than_one(self):
        result = longest_palindrome("abcdef")
        assert len(result) == 1
        assert result in "abcdef"
    
    def test_digits_and_letters(self):
        assert longest_palindrome("a1b1a") == "a1b1a"
        assert longest_palindrome("12321") == "12321"


class TestLongestPalindromeDp:
    """Test dynamic programming approach."""
    
    def test_example_cases(self):
        assert longest_palindrome_dp("babad") in ["bab", "aba"]
        assert longest_palindrome_dp("cbbd") == "bb"
    
    def test_single_character(self):
        assert longest_palindrome_dp("a") == "a"
        assert longest_palindrome_dp("z") == "z"
    
    def test_two_characters_palindrome(self):
        assert longest_palindrome_dp("aa") == "aa"
        assert longest_palindrome_dp("bb") == "bb"
    
    def test_two_characters_non_palindrome(self):
        assert longest_palindrome_dp("ab") in ["a", "b"]
        assert longest_palindrome_dp("xy") in ["x", "y"]
    
    def test_all_same_characters(self):
        assert longest_palindrome_dp("aaaa") == "aaaa"
        assert longest_palindrome_dp("bbbb") == "bbbb"
    
    def test_odd_length_palindrome(self):
        assert longest_palindrome_dp("racecar") == "racecar"
        assert longest_palindrome_dp("level") == "level"
    
    def test_even_length_palindrome(self):
        assert longest_palindrome_dp("abba") == "abba"
        assert longest_palindrome_dp("deed") == "deed"
    
    def test_palindrome_at_beginning(self):
        assert longest_palindrome_dp("abaxyz") == "aba"
    
    def test_palindrome_at_end(self):
        assert longest_palindrome_dp("xyzaba") == "aba"
    
    def test_palindrome_in_middle(self):
        assert longest_palindrome_dp("xyzabaxyz") == "aba"
    
    def test_multiple_palindromes_same_length(self):
        result = longest_palindrome_dp("abacabad")
        assert result == "abacaba"
    
    def test_no_palindrome_longer_than_one(self):
        result = longest_palindrome_dp("abcdef")
        assert len(result) == 1
        assert result in "abcdef"
    
    def test_digits_and_letters(self):
        assert longest_palindrome_dp("a1b1a") == "a1b1a"
        assert longest_palindrome_dp("12321") == "12321"


class TestLongestPalindromeManacher:
    """Test Manacher's algorithm approach."""
    
    def test_example_cases(self):
        assert longest_palindrome_manacher("babad") in ["bab", "aba"]
        assert longest_palindrome_manacher("cbbd") == "bb"
    
    def test_single_character(self):
        assert longest_palindrome_manacher("a") == "a"
        assert longest_palindrome_manacher("z") == "z"
    
    def test_two_characters_palindrome(self):
        assert longest_palindrome_manacher("aa") == "aa"
        assert longest_palindrome_manacher("bb") == "bb"
    
    def test_two_characters_non_palindrome(self):
        assert longest_palindrome_manacher("ab") in ["a", "b"]
        assert longest_palindrome_manacher("xy") in ["x", "y"]
    
    def test_all_same_characters(self):
        assert longest_palindrome_manacher("aaaa") == "aaaa"
        assert longest_palindrome_manacher("bbbb") == "bbbb"
    
    def test_odd_length_palindrome(self):
        assert longest_palindrome_manacher("racecar") == "racecar"
        assert longest_palindrome_manacher("level") == "level"
    
    def test_even_length_palindrome(self):
        assert longest_palindrome_manacher("abba") == "abba"
        assert longest_palindrome_manacher("deed") == "deed"
    
    def test_palindrome_at_beginning(self):
        assert longest_palindrome_manacher("abaxyz") == "aba"
    
    def test_palindrome_at_end(self):
        assert longest_palindrome_manacher("xyzaba") == "aba"
    
    def test_palindrome_in_middle(self):
        assert longest_palindrome_manacher("xyzabaxyz") == "aba"
    
    def test_multiple_palindromes_same_length(self):
        result = longest_palindrome_manacher("abacabad")
        assert result == "abacaba"
    
    def test_no_palindrome_longer_than_one(self):
        result = longest_palindrome_manacher("abcdef")
        assert len(result) == 1
        assert result in "abcdef"
    
    def test_digits_and_letters(self):
        assert longest_palindrome_manacher("a1b1a") == "a1b1a"
        assert longest_palindrome_manacher("12321") == "12321"


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_empty_string(self):
        assert longest_palindrome("") == ""
        assert longest_palindrome_dp("") == ""
        assert longest_palindrome_manacher("") == ""
    
    def test_minimum_length_constraint(self):
        assert longest_palindrome("a") == "a"
        assert longest_palindrome_dp("a") == "a"
        assert longest_palindrome_manacher("a") == "a"
    
    def test_special_characters(self):
        assert longest_palindrome("a!a") == "a!a"
        assert longest_palindrome_dp("a!a") == "a!a"
        assert longest_palindrome_manacher("a!a") == "a!a"
    
    def test_mixed_case_letters(self):
        assert longest_palindrome("aAa") == "aAa"
        assert longest_palindrome_dp("aAa") == "aAa"
        assert longest_palindrome_manacher("aAa") == "aAa"
    
    def test_case_sensitivity(self):
        result_expand = longest_palindrome("Aa")
        result_dp = longest_palindrome_dp("Aa")
        result_manacher = longest_palindrome_manacher("Aa")
        
        assert result_expand in ["A", "a"]
        assert result_dp in ["A", "a"]
        assert result_manacher in ["A", "a"]
    
    def test_long_non_palindromic_string(self):
        s = "abcdefghijklmnop"
        assert len(longest_palindrome(s)) == 1
        assert len(longest_palindrome_dp(s)) == 1
        assert len(longest_palindrome_manacher(s)) == 1
    
    def test_alternating_pattern(self):
        s = "ababab"
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            assert result == "ababa"


class TestBoundaryConditions:
    """Test boundary conditions and constraints."""
    
    def test_maximum_constraint_length(self):
        s = "a" * 1000
        assert longest_palindrome(s) == s
        assert longest_palindrome_dp(s) == s
        assert longest_palindrome_manacher(s) == s
    
    def test_palindrome_spans_entire_string(self):
        s = "abcba"
        assert longest_palindrome(s) == s
        assert longest_palindrome_dp(s) == s
        assert longest_palindrome_manacher(s) == s
    
    def test_palindrome_at_string_boundaries(self):
        s = "aba"
        assert longest_palindrome(s) == s
        assert longest_palindrome_dp(s) == s
        assert longest_palindrome_manacher(s) == s
    
    def test_nested_palindromes(self):
        s = "abacaba"
        assert longest_palindrome(s) == s
        assert longest_palindrome_dp(s) == s
        assert longest_palindrome_manacher(s) == s
    
    def test_overlapping_palindromes(self):
        s = "aabaa"
        assert longest_palindrome(s) == s
        assert longest_palindrome_dp(s) == s
        assert longest_palindrome_manacher(s) == s


class TestConsistencyBetweenAlgorithms:
    """Test that all algorithms produce consistent results."""
    
    @pytest.mark.parametrize("test_string", [
        "babad",
        "cbbd", 
        "racecar",
        "abba",
        "a",
        "aa",
        "abc",
        "abcdef",
        "aaaa",
        "abacabad",
        "level",
        "deed",
        "12321",
        "a1b1a",
        "abcba",
        "aabaa"
    ])
    def test_algorithms_consistency(self, test_string):
        result1 = longest_palindrome(test_string)
        result2 = longest_palindrome_dp(test_string)
        result3 = longest_palindrome_manacher(test_string)
        
        assert len(result1) == len(result2) == len(result3)
        
        def is_palindrome(s):
            return s == s[::-1]
        
        assert is_palindrome(result1)
        assert is_palindrome(result2)
        assert is_palindrome(result3)


class TestPerformanceConsiderations:
    """Test performance characteristics and large inputs."""
    
    def test_large_uniform_string(self):
        s = "a" * 500
        
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            assert result == s
            assert len(result) == 500
    
    def test_large_alternating_string(self):
        s = "ab" * 250
        
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            assert len(result) >= 1
            assert result == result[::-1]
    
    def test_large_string_with_small_palindrome(self):
        s = "x" * 100 + "aba" + "y" * 100
        
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            assert result == "x" * 100
    
    def test_performance_comparison(self):
        test_cases = [
            "a" * 100,
            "ab" * 50,
            "abc" * 33 + "a",
            "racecar" * 14 + "xy"
        ]
        
        for test_string in test_cases:
            start = time.time()
            result1 = longest_palindrome(test_string)
            time1 = time.time() - start
            
            start = time.time()
            result2 = longest_palindrome_dp(test_string)
            time2 = time.time() - start
            
            start = time.time()
            result3 = longest_palindrome_manacher(test_string)
            time3 = time.time() - start
            
            assert len(result1) == len(result2) == len(result3)
            
            print(f"String length: {len(test_string)}")
            print(f"Expand centers: {time1:.6f}s")
            print(f"Dynamic programming: {time2:.6f}s")
            print(f"Manacher's: {time3:.6f}s")


class TestErrorHandling:
    """Test error handling and invalid inputs."""
    
    def test_none_input_handling(self):
        assert longest_palindrome(None) == ""
        assert longest_palindrome_dp(None) == ""
        assert longest_palindrome_manacher(None) == ""
    
    def test_non_string_input(self):
        with pytest.raises(TypeError):
            longest_palindrome(123)
        
        with pytest.raises(TypeError):
            longest_palindrome_dp(123)
        
        with pytest.raises(TypeError):
            longest_palindrome_manacher(123)
    
    def test_list_input_behavior(self):
        result1 = longest_palindrome([1, 2, 3])
        result2 = longest_palindrome_dp([1, 2, 3])
        result3 = longest_palindrome_manacher([1, 2, 3])
        
        assert result1 == [1]
        assert result2 == [1]
        assert result3 == [1]


class TestComplexPalindromes:
    """Test complex palindrome patterns."""
    
    def test_palindrome_with_repeated_subpatterns(self):
        s = "ababababa"
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            assert result == s
    
    def test_palindrome_with_single_mismatch(self):
        s = "abcxcba"
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            assert result == "abcxcba"
    
    def test_multiple_palindromes_different_lengths(self):
        s = "abacabadaba"
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            assert result == "abacaba"
    
    def test_palindrome_with_numbers_and_letters(self):
        s = "a1b2b1a"
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            assert result == s
    
    def test_very_long_palindrome(self):
        center = "x"
        sides = "abcdefghij"
        s = sides + center + sides[::-1]
        
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            assert result == s
            assert len(result) == 21


if __name__ == "__main__":
    pytest.main([__file__, "-v"])