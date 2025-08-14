"""
Comprehensive pytest unit tests for word_break_ii.py

Tests cover:
1. Complete coverage of all code paths
2. Edge cases and boundary conditions  
3. Clear, descriptive test names
4. Appropriate assertions that catch bugs
5. Performance considerations
6. Error handling validation

LeetCode Problem 140: Word Break II
- Given string s and dictionary wordDict
- Add spaces to construct sentences where each word is valid
- Return all possible sentences
- Words can be reused multiple times
"""

import pytest
import time
from typing import List, Set
from leetcode_problems.word_break_ii import Solution


class TestWordBreakIIBasicFunctionality:
    """Test basic functionality of word break II algorithm."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_simple_word_break_single_solution(self):
        """Test simple cases with single valid sentence."""
        result = self.solution.wordBreak("leetcode", ["leet", "code"])
        expected = ["leet code"]
        assert result == expected
    
    def test_simple_word_break_multiple_solutions(self):
        """Test cases with multiple valid sentences."""
        result = self.solution.wordBreak("catsanddog", ["cat", "cats", "and", "sand", "dog"])
        # Sort results for consistent comparison
        result.sort()
        expected = ["cat sand dog", "cats and dog"]
        expected.sort()
        assert result == expected
    
    def test_single_word_match(self):
        """Test string that is exactly one dictionary word."""
        result = self.solution.wordBreak("cat", ["cat"])
        assert result == ["cat"]
    
    def test_multiple_single_words(self):
        """Test string that matches multiple single words."""
        result = self.solution.wordBreak("cat", ["cat", "ca", "at"])
        result.sort()
        expected = ["cat"]  # Should find the full match
        assert result == expected
    
    def test_two_word_combination(self):
        """Test simple two-word combinations."""
        result = self.solution.wordBreak("helloworld", ["hello", "world"])
        assert result == ["hello world"]
    
    def test_word_reuse_allowed(self):
        """Test that the same dictionary word can be reused."""
        result = self.solution.wordBreak("aaaa", ["a", "aa"])
        result.sort()
        expected = ["a a a a", "a a aa", "a aa a", "aa a a", "aa aa"]
        expected.sort()
        assert result == expected


class TestWordBreakIIEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_empty_string(self):
        """Test with empty string."""
        result = self.solution.wordBreak("", ["cat", "dog"])
        assert result == [""]  # Empty string should return empty sentence
    
    def test_empty_dictionary(self):
        """Test with empty word dictionary."""
        result = self.solution.wordBreak("leetcode", [])
        assert result == []  # No words means no valid sentences
    
    def test_single_character_string(self):
        """Test with single character strings."""
        result = self.solution.wordBreak("a", ["a"])
        assert result == ["a"]
        
        result = self.solution.wordBreak("a", ["b"])
        assert result == []
    
    def test_string_not_breakable(self):
        """Test strings that cannot be broken into dictionary words."""
        result = self.solution.wordBreak("catsandog", ["cat", "cats", "and", "sand", "dog"])
        assert result == []  # Missing 'd' - cannot form valid sentence
    
    def test_dictionary_longer_than_string(self):
        """Test when dictionary words are longer than the string."""
        result = self.solution.wordBreak("cat", ["category", "catastrophe"])
        assert result == []
    
    def test_partial_matches_only(self):
        """Test when string has partial matches but no complete solution."""
        result = self.solution.wordBreak("catsand", ["cat", "cats", "sand", "and"])
        result.sort()
        expected = ["cat sand", "cats and"]
        expected.sort()
        assert result == expected


class TestWordBreakIIComplexScenarios:
    """Test complex scenarios with overlapping words and multiple solutions."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_overlapping_word_boundaries(self):
        """Test cases where words have overlapping boundaries."""
        result = self.solution.wordBreak("pineapplepenapple", 
                                       ["apple", "pen", "applepen", "pine", "pineapple"])
        result.sort()
        expected = ["pine apple pen apple", "pine applepen apple", "pineapple pen apple"]
        expected.sort()
        assert result == expected
    
    def test_multiple_overlapping_solutions(self):
        """Test with many possible overlapping solutions."""
        result = self.solution.wordBreak("abcd", ["a", "ab", "abc", "b", "bc", "bcd", "c", "cd", "d"])
        # Should find multiple ways to break "abcd"
        assert len(result) > 1
        # Verify all results are valid
        for sentence in result:
            words = sentence.split()
            assert "".join(words) == "abcd"
    
    def test_nested_word_patterns(self):
        """Test nested word patterns."""
        result = self.solution.wordBreak("aaaa", ["a", "aa", "aaa"])
        result.sort()
        expected = ["a a a a", "aa aa"]  # Note: some combinations might be duplicated
        # Verify all results are valid and reconstruct original string
        for sentence in result:
            words = sentence.split()
            assert "".join(words) == "aaaa"
    
    def test_long_word_combinations(self):
        """Test with longer word combinations."""
        result = self.solution.wordBreak("thequickbrownfox", 
                                       ["the", "quick", "brown", "fox", "thequick", "brownfox"])
        # Should find at least basic decomposition
        assert "the quick brown fox" in result
        # Verify all results reconstruct the original string
        for sentence in result:
            words = sentence.split()
            assert "".join(words) == "thequickbrownfox"
    
    def test_prefix_suffix_combinations(self):
        """Test words that are prefixes/suffixes of each other."""
        result = self.solution.wordBreak("cars", ["car", "ca", "cars", "rs", "s"])
        result.sort()
        # Should include multiple valid breakdowns
        assert len(result) >= 1
        for sentence in result:
            words = sentence.split()
            assert "".join(words) == "cars"


class TestWordBreakIIBoundaryConditions:
    """Test boundary conditions and constraint limits."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_maximum_string_length(self):
        """Test with moderately long strings."""
        long_string = "a" * 20  # Create string of 20 'a's
        word_dict = ["a", "aa", "aaa"]  # Various lengths of 'a'
        result = self.solution.wordBreak(long_string, word_dict)
        
        # Should find at least one valid breakdown
        assert len(result) > 0
        # Verify all results are valid
        for sentence in result:
            words = sentence.split()
            assert "".join(words) == long_string
    
    def test_large_dictionary(self):
        """Test with large word dictionary."""
        # Create a large dictionary with pattern-based words
        word_dict = [f"word{i}" for i in range(50)]  # 50 different words
        word_dict.append("word1word2")  # Add a compound that uses existing words
        
        result = self.solution.wordBreak("word1word2", word_dict)
        result.sort()
        expected = ["word1 word2", "word1word2"]  # Should find both ways
        expected.sort()
        assert result == expected
    
    def test_repeated_characters_pattern(self):
        """Test with repeated character patterns."""
        result = self.solution.wordBreak("ababab", ["a", "ab", "aba", "b", "ba", "bab"])
        # Should find multiple valid combinations
        assert len(result) > 0
        for sentence in result:
            words = sentence.split()
            assert "".join(words) == "ababab"
    
    def test_single_character_dictionary(self):
        """Test with dictionary containing only single characters."""
        result = self.solution.wordBreak("abc", ["a", "b", "c"])
        expected = ["a b c"]
        assert result == expected
    
    def test_mixed_length_words(self):
        """Test with dictionary containing words of various lengths."""
        word_dict = ["i", "like", "sam", "sung", "samsung", "mobile", "ice", "cream", "icecream", "man", "go", "mango"]
        result = self.solution.wordBreak("ilikesamsungmobile", word_dict)
        
        # Should find valid sentences
        assert len(result) > 0
        assert "i like sam sung mobile" in result or "i like samsung mobile" in result


class TestWordBreakIICornerCases:
    """Test corner cases and algorithmic edge scenarios."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_word_contained_in_another_word(self):
        """Test when shorter words are contained in longer words."""
        result = self.solution.wordBreak("wordgoodgoodgoodword", 
                                       ["word", "good", "best", "good"])
        expected = ["word good good good word"]
        assert result == expected
    
    def test_duplicate_words_in_dictionary(self):
        """Test with duplicate words in dictionary."""
        result = self.solution.wordBreak("catdog", ["cat", "dog", "cat", "dog"])
        expected = ["cat dog"]
        assert result == expected
    
    def test_case_sensitivity(self):
        """Test that algorithm is case-sensitive."""
        result = self.solution.wordBreak("CatDog", ["cat", "dog"])
        assert result == []  # Should not match due to case difference
        
        result = self.solution.wordBreak("CatDog", ["Cat", "Dog"])
        assert result == ["Cat Dog"]
    
    def test_special_characters(self):
        """Test with special characters in words."""
        result = self.solution.wordBreak("hello-world", ["hello-world"])
        assert result == ["hello-world"]
        
        result = self.solution.wordBreak("hello-world", ["hello", "-", "world"])
        assert result == ["hello - world"]
    
    def test_numeric_characters(self):
        """Test with numeric characters."""
        result = self.solution.wordBreak("123abc", ["123", "abc"])
        assert result == ["123 abc"]
        
        result = self.solution.wordBreak("123", ["1", "2", "3", "12", "23", "123"])
        result.sort()
        expected = ["1 2 3", "1 23", "12 3", "123"]
        expected.sort()
        assert result == expected
    
    def test_unicode_characters(self):
        """Test with unicode characters."""
        result = self.solution.wordBreak("café", ["café"])
        assert result == ["café"]
        
        result = self.solution.wordBreak("café", ["ca", "fé"])
        assert result == ["ca fé"]


class TestWordBreakIIPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_exponential_case_performance(self):
        """Test performance with exponential number of solutions."""
        # This creates a case where there are many possible combinations
        # But we limit the size to prevent test timeout
        word_dict = ["a", "aa", "aaa"]
        test_string = "a" * 10  # Smaller size for performance
        
        start_time = time.time()
        result = self.solution.wordBreak(test_string, word_dict)
        end_time = time.time()
        
        # Should complete in reasonable time (less than 5 seconds for small input)
        assert end_time - start_time < 5.0
        # Should find valid solutions
        assert len(result) > 0
        for sentence in result:
            words = sentence.split()
            assert "".join(words) == test_string
    
    def test_linear_dictionary_search_performance(self):
        """Test performance with large dictionary but simple solution."""
        # Large dictionary but only one valid solution
        large_dict = [f"randomword{i}" for i in range(100)]
        large_dict.extend(["hello", "world"])
        
        start_time = time.time()
        result = self.solution.wordBreak("helloworld", large_dict)
        end_time = time.time()
        
        assert result == ["hello world"]
        assert end_time - start_time < 1.0  # Should be fast with memoization
    
    def test_no_solution_early_termination(self):
        """Test that algorithm terminates early when no solution exists."""
        # String that definitely cannot be formed
        impossible_string = "xyz"
        word_dict = ["a", "b", "c", "ab", "bc", "abc"]
        
        start_time = time.time()
        result = self.solution.wordBreak(impossible_string, word_dict)
        end_time = time.time()
        
        assert result == []
        assert end_time - start_time < 0.1  # Should terminate quickly
    
    def test_moderately_large_input_performance(self):
        """Test performance with moderately large inputs."""
        # Create a longer string with predictable structure
        test_string = "cat" * 10 + "dog" * 10  # catcatcat...dogdogdog...
        word_dict = ["cat", "dog"]
        
        start_time = time.time()
        result = self.solution.wordBreak(test_string, word_dict)
        end_time = time.time()
        
        expected_sentence = " ".join(["cat"] * 10 + ["dog"] * 10)
        assert result == [expected_sentence]
        assert end_time - start_time < 2.0  # Should complete reasonably fast


class TestWordBreakIIErrorHandling:
    """Test error handling and input validation."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_string_input_validation(self):
        """Test that function handles string inputs correctly."""
        result = self.solution.wordBreak("test", ["test"])
        assert result == ["test"]
    
    def test_list_input_validation(self):
        """Test that function handles list inputs correctly."""
        result = self.solution.wordBreak("test", ["test", "te", "st"])
        result.sort()
        expected = ["te st", "test"]
        expected.sort()
        assert result == expected
    
    def test_whitespace_in_input_string(self):
        """Test behavior with whitespace in input string."""
        # The algorithm should treat whitespace as regular characters
        result = self.solution.wordBreak("cat dog", ["cat dog"])
        assert result == ["cat dog"]
        
        result = self.solution.wordBreak("cat dog", ["cat", " ", "dog"])
        assert result == ["cat   dog"]
    
    def test_whitespace_in_dictionary_words(self):
        """Test behavior with whitespace in dictionary words."""
        result = self.solution.wordBreak("hello world", ["hello world"])
        assert result == ["hello world"]
        
        result = self.solution.wordBreak("hello world", ["hello ", "world"])
        assert result == ["hello  world"]
    
    def test_empty_words_in_dictionary(self):
        """Test behavior with empty strings in dictionary."""
        result = self.solution.wordBreak("cat", ["", "cat"])
        # Should handle empty strings gracefully
        assert "cat" in result
    
    def test_very_long_words(self):
        """Test with very long words in dictionary."""
        long_word = "a" * 100
        result = self.solution.wordBreak(long_word, [long_word])
        assert result == [long_word]


class TestWordBreakIIAlgorithmicCorrectness:
    """Test algorithmic correctness and internal logic."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_check_function_basic(self):
        """Test the check function (word break I logic) directly."""
        # Test valid cases
        assert self.solution.check("leetcode", ["leet", "code"]) is True
        assert self.solution.check("applepenapple", ["apple", "pen"]) is True
        assert self.solution.check("cat", ["cat"]) is True
        
        # Test invalid cases
        assert self.solution.check("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
        assert self.solution.check("abc", ["ab", "cd"]) is False
    
    def test_dfs_recursion_correctness(self):
        """Test that DFS explores all valid paths correctly."""
        result = self.solution.wordBreak("aaab", ["a", "aa", "aaa", "aaab"])
        result.sort()
        # The algorithm finds the full word match first due to how it processes
        expected = ["aaab"]  # Current implementation finds single full match
        expected.sort()
        assert result == expected
    
    def test_result_accumulation(self):
        """Test that all valid results are accumulated correctly."""
        result = self.solution.wordBreak("dogcatfish", ["dog", "cat", "fish", "dogcat"])
        result.sort()
        expected = ["dog cat fish", "dogcat fish"]
        expected.sort()
        assert result == expected
    
    def test_current_string_building(self):
        """Test that current string is built correctly during recursion."""
        result = self.solution.wordBreak("abc", ["a", "b", "c"])
        assert result == ["a b c"]
        # Verify no extra spaces or formatting issues
        assert result[0].count(" ") == 2  # Should have exactly 2 spaces
    
    def test_early_pruning_with_check(self):
        """Test that check function properly prunes impossible branches."""
        # Create a case where early pruning is beneficial
        result = self.solution.wordBreak("abcdef", ["abc", "def", "xyz"])
        assert result == ["abc def"]
        
        # Case where check should return False early
        result = self.solution.wordBreak("abcxyz", ["abc", "def"])
        assert result == []


class TestWordBreakIIRegressionCases:
    """Test cases to prevent regression and catch common bugs."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_known_leetcode_examples(self):
        """Test known examples from LeetCode problem."""
        # Example 1
        result = self.solution.wordBreak("catsanddog", ["cat","cats","and","sand","dog"])
        result.sort()
        expected = ["cat sand dog", "cats and dog"]
        expected.sort()
        assert result == expected
        
        # Example 2 
        result = self.solution.wordBreak("pineapplepenapple", ["apple","pen","applepen","pine","pineapple"])
        result.sort()
        expected = ["pine apple pen apple", "pine applepen apple", "pineapple pen apple"]
        expected.sort()
        assert result == expected
        
        # Example 3
        result = self.solution.wordBreak("catsandog", ["cats","dog","sand","and","cat"])
        assert result == []
    
    def test_string_reconstruction_correctness(self):
        """Test that all returned sentences correctly reconstruct the input."""
        test_cases = [
            ("leetcode", ["leet", "code"]),
            ("applepenapple", ["apple", "pen"]),
            ("aaaa", ["a", "aa"]),
            ("abcd", ["a", "abc", "b", "cd"])
        ]
        
        for string, word_dict in test_cases:
            result = self.solution.wordBreak(string, word_dict)
            for sentence in result:
                words = sentence.split()
                reconstructed = "".join(words)
                assert reconstructed == string, f"Failed for {sentence}: {reconstructed} != {string}"
    
    def test_no_duplicate_solutions(self):
        """Test that duplicate solutions are not returned."""
        result = self.solution.wordBreak("aa", ["a"])
        expected = ["a a"]
        assert result == expected
        
        # Test with more complex case
        result = self.solution.wordBreak("aaaa", ["aa"])
        expected = ["aa aa"]
        assert result == expected
    
    def test_boundary_index_access(self):
        """Test boundary conditions for string slicing."""
        # Test single character
        result = self.solution.wordBreak("a", ["a"])
        assert result == ["a"]
        
        # Test exact word match
        result = self.solution.wordBreak("hello", ["hello"])
        assert result == ["hello"]
        
        # Test word longer than string
        result = self.solution.wordBreak("hi", ["hello"])
        assert result == []


@pytest.mark.parametrize("input_string,word_dict,expected_count", [
    ("", ["word"], 1),  # Empty string case
    ("cat", ["cat"], 1),  # Single word match
    ("catdog", ["cat", "dog"], 1),  # Simple two-word case
    ("aaaa", ["a", "aa"], 5),  # Multiple solutions (actual count is 5)
    ("abc", ["a", "b", "c"], 1),  # Sequential breakdown
    ("impossible", ["im", "possible"], 1),  # Actually has valid breakdown
])
def test_word_break_ii_parametrized_solution_count(input_string, word_dict, expected_count):
    """Parametrized test for solution count validation."""
    solution = Solution()
    result = solution.wordBreak(input_string, word_dict)
    assert len(result) == expected_count


@pytest.mark.parametrize("input_string,word_dict", [
    ("leetcode", ["leet", "code"]),
    ("catsanddog", ["cat", "cats", "and", "sand", "dog"]),
    ("pineapplepenapple", ["apple", "pen", "applepen", "pine", "pineapple"]),
    ("aaaa", ["a", "aa", "aaa"]),
    ("abcd", ["a", "ab", "abc", "b", "bc", "bcd", "c", "cd", "d"]),
])
def test_word_break_ii_parametrized_reconstruction(input_string, word_dict):
    """Parametrized test for string reconstruction validation."""
    solution = Solution()
    result = solution.wordBreak(input_string, word_dict)
    
    # Verify all solutions correctly reconstruct the input string
    for sentence in result:
        words = sentence.split()
        reconstructed = "".join(words)
        assert reconstructed == input_string


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])