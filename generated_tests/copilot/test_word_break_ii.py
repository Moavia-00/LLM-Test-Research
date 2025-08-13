"""
Comprehensive pytest unit tests for Word Break II (LeetCode Problem 140)
Tests cover all code paths, edge cases, boundary conditions, and performance scenarios.
"""

import pytest
import time
from leetcode_problems.word_break_ii import Solution


class TestWordBreakII:
    """Test suite for Word Break II implementation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_basic_word_break_single_solution(self):
        """Test basic word break with single valid sentence."""
        s = "catsanddog"
        wordDict = ["cat", "cats", "and", "sand", "dog"]
        result = self.solution.wordBreak(s, wordDict)
        expected = ["cats and dog", "cat sand dog"]
        assert len(result) == 2
        assert all(sentence in expected for sentence in result)
        assert all(sentence in result for sentence in expected)
    
    def test_basic_word_break_multiple_solutions(self):
        """Test word break with multiple valid sentences."""
        s = "pineapplepenapple"
        wordDict = ["apple", "pen", "applepen", "pine", "pineapple"]
        result = self.solution.wordBreak(s, wordDict)
        expected = ["pine apple pen apple", "pineapple pen apple", "pine applepen apple"]
        assert len(result) == 3
        assert all(sentence in expected for sentence in result)
        assert all(sentence in result for sentence in expected)
    
    def test_no_valid_break(self):
        """Test case where no valid word break exists."""
        s = "catsandog"
        wordDict = ["cats", "dog", "sand", "and", "cat"]
        result = self.solution.wordBreak(s, wordDict)
        assert result == []
    
    # Edge cases and boundary conditions
    def test_empty_string(self):
        """Test with empty input string."""
        s = ""
        wordDict = ["a", "b"]
        result = self.solution.wordBreak(s, wordDict)
        assert result == [""]
    
    def test_empty_word_dict(self):
        """Test with empty word dictionary."""
        s = "abc"
        wordDict = []
        result = self.solution.wordBreak(s, wordDict)
        assert result == []
    
    def test_single_character_string(self):
        """Test with single character string."""
        s = "a"
        wordDict = ["a"]
        result = self.solution.wordBreak(s, wordDict)
        assert result == ["a"]
    
    def test_single_character_no_match(self):
        """Test with single character string that doesn't match dictionary."""
        s = "a"
        wordDict = ["b", "c"]
        result = self.solution.wordBreak(s, wordDict)
        assert result == []
    
    def test_string_equals_single_word(self):
        """Test when entire string matches exactly one dictionary word."""
        s = "leetcode"
        wordDict = ["leetcode"]
        result = self.solution.wordBreak(s, wordDict)
        assert result == ["leetcode"]
    
    def test_string_longer_than_all_words(self):
        """Test when string is longer than any dictionary word but can be broken."""
        s = "aaaaaaa"
        wordDict = ["a", "aa", "aaa"]
        result = self.solution.wordBreak(s, wordDict)
        # Should find multiple ways to break "aaaaaaa"
        assert len(result) > 0
        for sentence in result:
            # Verify each result only contains valid words
            words = sentence.split()
            assert all(word in wordDict for word in words)
            # Verify concatenated words form original string
            assert "".join(words) == s
    
    def test_word_reuse_allowed(self):
        """Test that words can be reused multiple times."""
        s = "aaaa"
        wordDict = ["a", "aa"]
        result = self.solution.wordBreak(s, wordDict)
        expected_possibilities = ["a a a a", "aa a a", "a aa a", "a a aa", "aa aa"]
        assert len(result) == 5
        assert all(sentence in expected_possibilities for sentence in result)
    
    def test_overlapping_words(self):
        """Test with overlapping word possibilities."""
        s = "abcd"
        wordDict = ["a", "abc", "ab", "cd", "bcd"]
        result = self.solution.wordBreak(s, wordDict)
        expected = ["a bcd", "ab cd"]
        assert len(result) == 2
        assert all(sentence in expected for sentence in result)
    
    # Substring and prefix/suffix tests
    def test_word_is_substring_but_not_valid_break(self):
        """Test where dictionary words are substrings and do form valid breaks."""
        s = "abcdef"
        wordDict = ["ab", "cd", "ef", "xyz"]  # "ab", "cd", "ef" can form complete break
        result = self.solution.wordBreak(s, wordDict)
        expected = ["ab cd ef"]
        assert result == expected

    def test_impossible_word_break_with_gap(self):
        """Test where dictionary words exist but can't form complete break due to gaps."""
        s = "abcxyzdef"
        wordDict = ["abc", "def", "hello"]  # Missing "xyz" to connect abc and def
        result = self.solution.wordBreak(s, wordDict)
        assert result == []
    
    def test_prefix_exists_but_no_complete_break(self):
        """Test where valid prefix exists but can't complete the break."""
        s = "abcxyz"
        wordDict = ["abc", "def"]  # "abc" is prefix but "xyz" not in dict
        result = self.solution.wordBreak(s, wordDict)
        assert result == []
    
    # Performance and complexity tests
    def test_long_string_with_simple_dict(self):
        """Test performance with longer string and simple dictionary."""
        s = "a" * 20
        wordDict = ["a", "aa", "aaa"]
        start_time = time.time()
        result = self.solution.wordBreak(s, wordDict)
        end_time = time.time()
        
        # Should complete in reasonable time (less than 5 seconds)
        assert (end_time - start_time) < 5.0
        # Should find solutions
        assert len(result) > 0
        # Verify all results are valid
        for sentence in result:
            words = sentence.split()
            assert all(word in wordDict for word in words)
            assert "".join(words) == s
    
    def test_many_short_words(self):
        """Test with many short words in dictionary."""
        s = "abcdef"
        wordDict = ["a", "b", "c", "d", "e", "f", "ab", "cd", "ef"]
        result = self.solution.wordBreak(s, wordDict)
        # Should find multiple valid combinations
        assert len(result) > 0
        for sentence in result:
            words = sentence.split()
            assert all(word in wordDict for word in words)
            assert "".join(words) == s
    
    # Data type and input validation tests
    def test_word_dict_with_duplicates(self):
        """Test behavior with duplicate words in dictionary."""
        s = "abc"
        wordDict = ["a", "bc", "a", "bc"]  # Duplicates
        result = self.solution.wordBreak(s, wordDict)
        expected = ["a bc"]
        assert result == expected
    
    def test_case_sensitivity(self):
        """Test that solution is case sensitive."""
        s = "ABC"
        wordDict = ["a", "bc", "A", "BC"]
        result = self.solution.wordBreak(s, wordDict)
        expected = ["A BC"]
        assert result == expected
    
    def test_special_characters_in_words(self):
        """Test with special characters in words."""
        s = "a-b_c"
        wordDict = ["a-b", "_c"]
        result = self.solution.wordBreak(s, wordDict)
        expected = ["a-b _c"]
        assert result == expected
    
    # State management tests (testing instance variable usage)
    def test_multiple_calls_independent(self):
        """Test that multiple calls to wordBreak don't interfere with each other."""
        # First call
        result1 = self.solution.wordBreak("abc", ["a", "bc"])
        
        # Second call should not be affected by first
        result2 = self.solution.wordBreak("def", ["de", "f"])
        
        # Third call with impossible break
        result3 = self.solution.wordBreak("xyz", ["ab", "cd"])
        
        assert result1 == ["a bc"]
        assert result2 == ["de f"]
        assert result3 == []
    
    def test_instance_result_reset(self):
        """Test that self.result is properly reset between calls."""
        # First call that should return results
        first_result = self.solution.wordBreak("ab", ["a", "b"])
        
        # Second call that should return empty
        second_result = self.solution.wordBreak("xyz", ["a", "b"])
        
        # Verify first call results aren't contaminating second call
        assert first_result == ["a b"]
        assert second_result == []
    
    # Complex scenario tests
    def test_nested_word_possibilities(self):
        """Test complex nested word break possibilities."""
        s = "abcabc"
        wordDict = ["a", "abc", "ab", "c", "bc"]
        result = self.solution.wordBreak(s, wordDict)
        
        # Should find multiple ways to break this
        assert len(result) > 0
        
        # Verify all results are valid
        for sentence in result:
            words = sentence.split()
            assert all(word in wordDict for word in words)
            assert "".join(words) == s
    
    def test_palindromic_possibilities(self):
        """Test with palindromic string and symmetric word possibilities."""
        s = "aba"
        wordDict = ["a", "b", "ab", "ba", "aba"]
        result = self.solution.wordBreak(s, wordDict)
        expected = ["a b a", "a ba", "ab a", "aba"]
        assert len(result) == 4
        assert all(sentence in expected for sentence in result)
        assert all(sentence in result for sentence in expected)
    
    # Helper method tests
    def test_check_method_functionality(self):
        """Test the check method functionality directly."""
        # Test cases where check should return True
        assert self.solution.check("abc", ["a", "bc"]) == True
        assert self.solution.check("abc", ["ab", "c"]) == True
        assert self.solution.check("abc", ["abc"]) == True
        
        # Test cases where check should return False
        assert self.solution.check("abc", ["a", "b"]) == False
        assert self.solution.check("abc", ["ab"]) == False
        assert self.solution.check("abc", ["def"]) == False
        
        # Edge cases for check method
        assert self.solution.check("", []) == True  # Empty string
        assert self.solution.check("a", []) == False  # Non-empty string, empty dict
    
    # Regression tests for potential bugs
    def test_currStr_slicing_bug(self):
        """Test for correct handling of currStr[1:] in result appending."""
        s = "a"
        wordDict = ["a"]
        result = self.solution.wordBreak(s, wordDict)
        # Should not have leading space
        assert result == ["a"]
        assert not any(sentence.startswith(" ") for sentence in result)
    
    def test_dfs_recursion_termination(self):
        """Test that DFS properly terminates and doesn't cause infinite recursion."""
        s = "aaa"
        wordDict = ["a", "aa", "aaa"]
        
        # This should terminate and return valid results
        result = self.solution.wordBreak(s, wordDict)
        assert len(result) > 0
        
        # Verify no infinite recursion occurred by checking reasonable execution time
        start_time = time.time()
        self.solution.wordBreak(s, wordDict)
        end_time = time.time()
        assert (end_time - start_time) < 1.0  # Should be very fast
    
    # Performance edge cases
    def test_worst_case_exponential_scenario(self):
        """Test scenario that could lead to exponential time complexity."""
        # This creates a scenario with many possible combinations
        s = "aaaaaaa"  # 7 a's
        wordDict = ["a", "aa", "aaa", "aaaa"]
        
        start_time = time.time()
        result = self.solution.wordBreak(s, wordDict)
        end_time = time.time()
        
        # Should still complete in reasonable time
        assert (end_time - start_time) < 3.0
        assert len(result) > 0
    
    def test_no_solution_performance(self):
        """Test performance when no solution exists."""
        s = "abcdefghijk"
        wordDict = ["xyz", "uvw"]  # No overlap with string
        
        start_time = time.time()
        result = self.solution.wordBreak(s, wordDict)
        end_time = time.time()
        
        # Should quickly determine no solution exists
        assert (end_time - start_time) < 1.0
        assert result == []


# Additional parametrized tests for comprehensive coverage
class TestWordBreakIIParametrized:
    """Parametrized tests for additional coverage."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    @pytest.mark.parametrize("s,wordDict,expected_count", [
        ("a", ["a"], 1),
        ("ab", ["a", "b"], 1),
        ("abc", ["a", "bc", "ab", "c"], 2),
        ("aaaa", ["a", "aa"], 5),
        ("abab", ["a", "b", "ab"], 4),
    ])
    def test_expected_solution_counts(self, s, wordDict, expected_count):
        """Test that specific inputs produce expected number of solutions."""
        result = self.solution.wordBreak(s, wordDict)
        assert len(result) == expected_count
        
        # Verify all results are valid
        for sentence in result:
            words = sentence.split()
            assert all(word in wordDict for word in words)
            assert "".join(words) == s
    
    @pytest.mark.parametrize("s,wordDict", [
        ("abc", ["def", "ghi"]),
        ("hello", ["world", "test"]),
        ("abcdef", ["ab", "de"]),  # Missing connecting piece
        ("xyz", ["x", "z"]),  # Missing middle piece
    ])
    def test_no_solution_cases(self, s, wordDict):
        """Test various cases where no solution should exist."""
        result = self.solution.wordBreak(s, wordDict)
        assert result == []


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
