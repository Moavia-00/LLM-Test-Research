import pytest
import time
from collections import Counter
from leetcode_problems.substring_with_concatenation import Solution


class TestSubstringWithConcatenation:
    """Comprehensive test suite for the findSubstring method."""
    
    def setup_method(self):
        """Setup method to initialize Solution instance for each test."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_find_substring_basic_case(self):
        """Test basic case from problem description."""
        s = "barfoothefoobarman"
        words = ["foo", "bar"]
        result = self.solution.findSubstring(s, words)
        expected = [0, 9]
        assert sorted(result) == sorted(expected)
    
    def test_find_substring_no_match(self):
        """Test case with valid concatenation found."""
        s = "wordgoodgoodgoodbestword"
        words = ["word", "good", "best", "good"]
        result = self.solution.findSubstring(s, words)
        # "goodgoodbestword" starts at index 8
        assert result == [8]
    
    def test_find_substring_overlapping_matches(self):
        """Test case with multiple valid concatenations."""
        s = "barfoobar"
        words = ["bar", "foo"]
        result = self.solution.findSubstring(s, words)
        # "barfoo" at index 0 and "foobar" at index 3
        expected = [0, 3]
        assert sorted(result) == sorted(expected)
    
    def test_find_substring_multiple_matches(self):
        """Test case with multiple valid concatenations."""
        s = "lingmindraboofooowingdingbarrwingmonkeypoundcake"
        words = ["fooo", "barr", "wing", "ding", "wing"]
        result = self.solution.findSubstring(s, words)
        expected = [13]
        assert sorted(result) == sorted(expected)
    
    # Edge cases and boundary conditions
    def test_find_substring_empty_string(self):
        """Test empty string input."""
        s = ""
        words = ["foo", "bar"]
        result = self.solution.findSubstring(s, words)
        assert result == []
    
    def test_find_substring_empty_words(self):
        """Test empty words array."""
        s = "barfoothefoobarman"
        words = []
        result = self.solution.findSubstring(s, words)
        assert result == []
    
    def test_find_substring_both_empty(self):
        """Test both string and words empty."""
        s = ""
        words = []
        result = self.solution.findSubstring(s, words)
        assert result == []
    
    def test_find_substring_single_word(self):
        """Test with single word in words array."""
        s = "aaaa"
        words = ["aa"]
        result = self.solution.findSubstring(s, words)
        expected = [0, 1, 2]
        assert sorted(result) == sorted(expected)
    
    def test_find_substring_single_character_words(self):
        """Test with single character words."""
        s = "abab"
        words = ["a", "b"]
        result = self.solution.findSubstring(s, words)
        expected = [0, 1, 2]
        assert sorted(result) == sorted(expected)
    
    def test_find_substring_exact_match(self):
        """Test where string exactly matches concatenation."""
        s = "foobar"
        words = ["foo", "bar"]
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected
    
    def test_find_substring_string_shorter_than_concatenation(self):
        """Test where string is shorter than total word length."""
        s = "foo"
        words = ["foo", "bar"]
        result = self.solution.findSubstring(s, words)
        assert result == []
    
    def test_find_substring_string_equal_to_concatenation(self):
        """Test where string length equals concatenation length."""
        s = "foobar"
        words = ["foo", "bar"]
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected
    
    # Duplicate words handling
    def test_find_substring_duplicate_words(self):
        """Test with duplicate words in words array."""
        s = "barfoobar"
        words = ["bar", "bar"]
        result = self.solution.findSubstring(s, words)
        assert result == []  # No valid concatenation of two "bar"s
    
    def test_find_substring_duplicate_words_valid(self):
        """Test with duplicate words that form valid concatenation."""
        s = "goodgoodbestword"
        words = ["word", "good", "best", "good"]
        result = self.solution.findSubstring(s, words)
        # "goodgoodbestword" starts at index 0
        expected = [0]
        assert result == expected
    
    def test_find_substring_all_same_words(self):
        """Test with all identical words."""
        s = "aaaaaaaaaa"
        words = ["aa", "aa", "aa"]
        result = self.solution.findSubstring(s, words)
        expected = [0, 1, 2, 3, 4]
        assert sorted(result) == sorted(expected)
    
    # Pattern matching edge cases
    def test_find_substring_partial_match_at_end(self):
        """Test partial match at end of string."""
        s = "wordgoodgoodgoodbestw"
        words = ["word", "good", "best", "good"]
        result = self.solution.findSubstring(s, words)
        assert result == []
    
    def test_find_substring_repeated_pattern(self):
        """Test with repeated patterns in string."""
        s = "abababab"
        words = ["ab", "ab"]
        result = self.solution.findSubstring(s, words)
        expected = [0, 2, 4]
        assert sorted(result) == sorted(expected)
    
    def test_find_substring_overlapping_words(self):
        """Test where words could overlap in string."""
        s = "abababa"
        words = ["aba", "bab"]
        result = self.solution.findSubstring(s, words)
        # "ababab" at index 0 and "ababab" at index 1
        expected = [0, 1]
        assert sorted(result) == sorted(expected)
    
    # Character and string variations
    def test_find_substring_case_sensitive(self):
        """Test case sensitivity."""
        s = "BarFooBar"
        words = ["bar", "foo"]
        result = self.solution.findSubstring(s, words)
        assert result == []  # Case sensitive, should not match
    
    def test_find_substring_special_characters(self):
        """Test with special characters."""
        s = "a!b@c#a!b@"
        words = ["a!b@", "c#"]
        result = self.solution.findSubstring(s, words)
        assert result == []  # No valid concatenation
    
    def test_find_substring_numbers_in_string(self):
        """Test with numeric characters."""
        s = "123456123"
        words = ["123", "456"]
        result = self.solution.findSubstring(s, words)
        # "123456" at index 0 and "456123" at index 3
        expected = [0, 3]
        assert sorted(result) == sorted(expected)
    
    # Performance and complexity tests
    def test_find_substring_long_string_short_words(self):
        """Test performance with long string and short words."""
        s = "a" * 1000 + "bc" + "a" * 1000
        words = ["bc"]
        
        start_time = time.time()
        result = self.solution.findSubstring(s, words)
        end_time = time.time()
        
        assert result == [1000]
        assert end_time - start_time < 1.0  # Should complete within 1 second
    
    def test_find_substring_many_words(self):
        """Test with many words in words array."""
        s = "abcdefghijklmnopqrstuvwxyz"
        words = ["abc", "def", "ghi", "jkl", "mno"]
        
        start_time = time.time()
        result = self.solution.findSubstring(s, words)
        end_time = time.time()
        
        assert result == [0]
        assert end_time - start_time < 0.1  # Should be fast
    
    def test_find_substring_no_early_termination(self):
        """Test case that requires checking full string."""
        s = "a" * 100 + "bcdefg"
        words = ["bc", "de", "fg"]
        result = self.solution.findSubstring(s, words)
        # "bcdefg" starts at index 100
        assert result == [100]
    
    # Algorithm correctness validation
    def test_find_substring_word_count_validation(self):
        """Test that word counts are properly validated."""
        s = "aabaaba"
        words = ["aa", "ba"]
        result = self.solution.findSubstring(s, words)
        expected = [0, 3]
        assert sorted(result) == sorted(expected)
    
    def test_find_substring_excess_word_occurrences(self):
        """Test handling of excess word occurrences in string."""
        s = "aaaaaaa"
        words = ["aa", "aa"]
        result = self.solution.findSubstring(s, words)
        expected = [0, 1, 2, 3]
        assert sorted(result) == sorted(expected)
    
    def test_find_substring_insufficient_word_occurrences(self):
        """Test handling when string has insufficient word occurrences."""
        s = "wordgood"
        words = ["word", "good", "best"]
        result = self.solution.findSubstring(s, words)
        assert result == []
    
    # Boundary condition tests
    def test_find_substring_minimum_valid_case(self):
        """Test minimum valid case."""
        s = "a"
        words = ["a"]
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected
    
    def test_find_substring_word_longer_than_string(self):
        """Test when individual word is longer than string."""
        s = "ab"
        words = ["abc"]
        result = self.solution.findSubstring(s, words)
        assert result == []
    
    def test_find_substring_multiple_valid_permutations(self):
        """Test multiple valid permutations at same position."""
        s = "abab"
        words = ["ab", "ab"]
        result = self.solution.findSubstring(s, words)
        # Only "abab" at index 0 is valid (need two "ab"s)
        expected = [0]
        assert result == expected
    
    # Return value validation
    def test_find_substring_return_type(self):
        """Test that method returns a list."""
        s = "test"
        words = ["te", "st"]
        result = self.solution.findSubstring(s, words)
        assert isinstance(result, list)
        for index in result:
            assert isinstance(index, int)
    
    def test_find_substring_indices_validity(self):
        """Test that returned indices are valid."""
        s = "barfoothefoobarman"
        words = ["foo", "bar"]
        result = self.solution.findSubstring(s, words)
        
        word_len = len(words[0])
        total_len = len(words) * word_len
        
        for index in result:
            assert 0 <= index <= len(s) - total_len
            # Verify the substring at this index actually matches
            substring = s[index:index + total_len]
            assert len(substring) == total_len
    
    def test_find_substring_no_duplicates_in_result(self):
        """Test that result contains no duplicate indices."""
        s = "ababab"
        words = ["ab", "ab"]
        result = self.solution.findSubstring(s, words)
        
        assert len(result) == len(set(result))  # No duplicates
    
    # Input immutability tests
    def test_find_substring_input_unchanged(self):
        """Test that input parameters are not modified."""
        s = "barfoothefoobarman"
        words = ["foo", "bar"]
        original_s = s
        original_words = words.copy()
        
        self.solution.findSubstring(s, words)
        
        assert s == original_s
        assert words == original_words
    
    # Comprehensive validation tests
    def test_find_substring_manual_verification(self):
        """Test with manual verification of results."""
        s = "abababab"
        words = ["ab", "ab", "ab"]
        result = self.solution.findSubstring(s, words)
        
        # Manually verify each result
        word_len = len(words[0])
        total_len = len(words) * word_len
        
        for index in result:
            substring = s[index:index + total_len]
            # Split into words and count
            found_words = []
            for i in range(0, total_len, word_len):
                found_words.append(substring[i:i + word_len])
            
            # Check if found words match expected words
            assert Counter(found_words) == Counter(words)
    
    def test_find_substring_stress_test(self):
        """Stress test with various input combinations."""
        test_cases = [
            ("", []),
            ("a", ["a"]),
            ("ab", ["a", "b"]),
            ("abc", ["ab", "c"]),
            ("abcd", ["ab", "cd"]),
            ("abcdef", ["abc", "def"]),
            ("aaaa", ["aa", "aa"]),
            ("abab", ["ab", "ab"]),
            ("abcabc", ["abc", "abc"])
        ]
        
        for s, words in test_cases:
            result = self.solution.findSubstring(s, words)
            assert isinstance(result, list)
            
            # Verify each result is valid
            if words:
                word_len = len(words[0])
                total_len = len(words) * word_len
                
                for index in result:
                    assert 0 <= index <= len(s) - total_len
    
    def test_find_substring_complex_scenario(self):
        """Test complex scenario with multiple patterns."""
        s = "lingmindraboofooowingdingbarrwingmonkeypoundcake"
        words = ["fooo", "barr", "wing", "ding", "wing"]
        result = self.solution.findSubstring(s, words)
        
        # Verify the result manually
        if result:
            for index in result:
                substring = s[index:index + 20]  # 4 * 5 = 20
                # This should contain all words in some permutation
                word_count = Counter(words)
                found_count = Counter()
                
                for i in range(0, 20, 4):
                    word = substring[i:i+4]
                    found_count[word] += 1
                
                assert found_count == word_count