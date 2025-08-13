import pytest
import time
from leetcode_problems.word_break_ii import Solution


class TestWordBreakII:
    """Comprehensive test suite for Word Break II algorithm."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_simple_word_break(self):
        """Test simple word break cases."""
        s = "catsanddog"
        wordDict = ["cat", "cats", "and", "sand", "dog"]
        result = self.solution.wordBreak(s, wordDict)
        expected = ["cats and dog", "cat sand dog"]
        assert sorted(result) == sorted(expected)
    
    def test_single_word_match(self):
        """Test single word matching entire string."""
        s = "hello"
        wordDict = ["hello", "world"]
        result = self.solution.wordBreak(s, wordDict)
        expected = ["hello"]
        assert result == expected
    
    def test_no_possible_break(self):
        """Test string that cannot be broken."""
        s = "catsandog"
        wordDict = ["cats", "dog", "sand", "and", "cat"]
        result = self.solution.wordBreak(s, wordDict)
        expected = []
        assert result == expected
    
    def test_multiple_solutions(self):
        """Test string with multiple valid breakdowns."""
        s = "pineapplepenapple"
        wordDict = ["apple", "pen", "applepen", "pine", "pineapple"]
        result = self.solution.wordBreak(s, wordDict)
        expected = ["pine apple pen apple", "pineapple pen apple", "pine applepen apple"]
        assert sorted(result) == sorted(expected)
    
    # Edge cases and boundary conditions
    def test_empty_string(self):
        """Test empty string."""
        s = ""
        wordDict = ["a", "b"]
        result = self.solution.wordBreak(s, wordDict)
        expected = [""]
        assert result == expected
    
    def test_empty_word_dict(self):
        """Test empty word dictionary."""
        s = "abc"
        wordDict = []
        result = self.solution.wordBreak(s, wordDict)
        expected = []
        assert result == expected
    
    def test_single_character_string(self):
        """Test single character string."""
        s = "a"
        wordDict = ["a"]
        result = self.solution.wordBreak(s, wordDict)
        expected = ["a"]
        assert result == expected
    
    def test_single_character_no_match(self):
        """Test single character with no match."""
        s = "a"
        wordDict = ["b", "c"]
        result = self.solution.wordBreak(s, wordDict)
        expected = []
        assert result == expected
    
    def test_repeated_words(self):
        """Test using same word multiple times."""
        s = "aaaa"
        wordDict = ["a", "aa"]
        result = self.solution.wordBreak(s, wordDict)
        
        # Verify all results are valid combinations
        assert isinstance(result, list)
        assert len(result) > 0
        
        for sentence in result:
            words = sentence.split()
            reconstructed = "".join(words)
            assert reconstructed == s
            for word in words:
                assert word in wordDict
        
        # Should include some expected combinations
        assert "a a a a" in result
        assert "aa aa" in result
    
    def test_overlapping_words(self):
        """Test overlapping word patterns."""
        s = "abab"
        wordDict = ["a", "ab", "aba", "b"]
        result = self.solution.wordBreak(s, wordDict)
        # Multiple valid combinations possible
        assert isinstance(result, list)
        assert len(result) > 0
        for sentence in result:
            words = sentence.split()
            reconstructed = "".join(words)
            assert reconstructed == s
            for word in words:
                assert word in wordDict
    
    # Complex pattern tests
    def test_nested_word_patterns(self):
        """Test nested word patterns."""
        s = "catsanddogs"
        wordDict = ["cat", "cats", "and", "sand", "dog", "dogs"]
        result = self.solution.wordBreak(s, wordDict)
        expected = ["cats and dogs", "cat sand dogs"]
        assert sorted(result) == sorted(expected)
    
    def test_prefix_suffix_patterns(self):
        """Test patterns where words are prefixes/suffixes of others."""
        s = "wordwordword"
        wordDict = ["word", "wordword"]
        result = self.solution.wordBreak(s, wordDict)
        expected = ["word word word", "wordword word", "word wordword"]
        assert sorted(result) == sorted(expected)
    
    def test_long_word_combinations(self):
        """Test combinations with longer words."""
        s = "programming"
        wordDict = ["pro", "gram", "ming", "program", "programming"]
        result = self.solution.wordBreak(s, wordDict)
        expected = ["programming", "pro gram ming", "program ming"]
        assert sorted(result) == sorted(expected)
    
    # Performance tests
    def test_performance_many_solutions(self):
        """Test performance with many possible solutions."""
        s = "aaaa"
        wordDict = ["a", "aa", "aaa", "aaaa"]
        
        start_time = time.time()
        result = self.solution.wordBreak(s, wordDict)
        end_time = time.time()
        
        assert isinstance(result, list)
        assert len(result) > 0
        assert end_time - start_time < 1.0  # Should complete reasonably fast
    
    def test_performance_no_solution(self):
        """Test performance when no solution exists."""
        s = "abcdefghijk"
        wordDict = ["abc", "def", "ghi", "xyz"]  # Missing 'jk'
        
        start_time = time.time()
        result = self.solution.wordBreak(s, wordDict)
        end_time = time.time()
        
        assert result == []
        assert end_time - start_time < 1.0  # Should terminate quickly
    
    def test_performance_long_string(self):
        """Test performance with longer string."""
        s = "abcdefghijklmnop"
        wordDict = ["a", "abc", "abcd", "def", "gh", "ijk", "lmn", "op"]
        
        start_time = time.time()
        result = self.solution.wordBreak(s, wordDict)
        end_time = time.time()
        
        assert isinstance(result, list)
        assert end_time - start_time < 2.0  # Should complete in reasonable time
    
    # Validation tests
    def test_result_format_validation(self):
        """Test that results are properly formatted."""
        s = "catdog"
        wordDict = ["cat", "dog"]
        result = self.solution.wordBreak(s, wordDict)
        
        assert isinstance(result, list)
        for sentence in result:
            assert isinstance(sentence, str)
            # Check that sentence reconstructs original string
            words = sentence.split()
            reconstructed = "".join(words)
            assert reconstructed == s
            # Check all words are in dictionary
            for word in words:
                assert word in wordDict
    
    def test_no_extra_spaces(self):
        """Test that results don't have extra spaces."""
        s = "abc"
        wordDict = ["a", "b", "c"]
        result = self.solution.wordBreak(s, wordDict)
        
        for sentence in result:
            # Should not start or end with space
            assert not sentence.startswith(" ")
            assert not sentence.endswith(" ")
            # Should not have double spaces
            assert "  " not in sentence
    
    def test_return_type_consistency(self):
        """Test that return type is always a list."""
        test_cases = [
            ("", []),
            ("a", ["a"]),
            ("ab", ["a", "b"]),
            ("xyz", ["a", "b"])  # No solution case
        ]
        
        for s, wordDict in test_cases:
            result = self.solution.wordBreak(s, wordDict)
            assert isinstance(result, list)
    
    # Error handling tests
    def test_none_string_input(self):
        """Test behavior with None string input."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.wordBreak(None, ["a", "b"])
    
    def test_none_worddict_input(self):
        """Test behavior with None word dictionary."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.wordBreak("abc", None)
    
    def test_non_string_in_worddict(self):
        """Test behavior with non-string items in word dictionary."""
        s = "abc"
        wordDict = ["a", 123, "c"]  # Contains non-string
        
        try:
            result = self.solution.wordBreak(s, wordDict)
            assert isinstance(result, list)
        except (TypeError, AttributeError):
            # This is acceptable behavior
            pass
    
    def test_non_list_worddict(self):
        """Test behavior with non-list word dictionary."""
        s = "abc"
        wordDict = "abc"  # String instead of list
        
        try:
            result = self.solution.wordBreak(s, wordDict)
            assert isinstance(result, list)
        except (TypeError, AttributeError):
            # This is acceptable behavior
            pass
    
    # Boundary value tests
    def test_very_short_inputs(self):
        """Test very short inputs."""
        test_cases = [
            ("a", ["a"], ["a"]),
            ("a", ["b"], []),
            ("ab", ["a", "b"], ["a b"]),
            ("ab", ["ab"], ["ab"])
        ]
        
        for s, wordDict, expected in test_cases:
            result = self.solution.wordBreak(s, wordDict)
            assert sorted(result) == sorted(expected)
    
    def test_duplicate_words_in_dict(self):
        """Test word dictionary with duplicate words."""
        s = "abc"
        wordDict = ["a", "b", "c", "a", "b"]  # Duplicates
        result = self.solution.wordBreak(s, wordDict)
        expected = ["a b c"]
        assert result == expected
    
    def test_case_sensitivity(self):
        """Test case sensitivity in matching."""
        s = "ABC"
        wordDict = ["A", "B", "C", "abc"]
        result = self.solution.wordBreak(s, wordDict)
        expected = ["A B C"]
        assert result == expected
        
        # Test lowercase doesn't match uppercase
        s = "abc"
        wordDict = ["A", "B", "C"]
        result = self.solution.wordBreak(s, wordDict)
        expected = []
        assert result == expected
    
    # Stress tests
    def test_many_short_words(self):
        """Test with many short words in dictionary."""
        s = "abcdef"
        wordDict = ["a", "b", "c", "d", "e", "f", "ab", "cd", "ef"]
        result = self.solution.wordBreak(s, wordDict)
        
        assert isinstance(result, list)
        assert len(result) > 0
        # Verify all results are valid
        for sentence in result:
            words = sentence.split()
            reconstructed = "".join(words)
            assert reconstructed == s
    
    def test_exponential_combinations(self):
        """Test case that could lead to exponential combinations."""
        s = "aaaa"
        wordDict = ["a", "aa", "aaa", "aaaa"]
        result = self.solution.wordBreak(s, wordDict)
        
        # Should have multiple valid combinations
        assert len(result) > 1
        # All should be valid
        for sentence in result:
            words = sentence.split()
            reconstructed = "".join(words)
            assert reconstructed == s
    
    # Algorithm correctness tests
    def test_backtracking_correctness(self):
        """Test that backtracking explores all valid paths."""
        s = "abab"
        wordDict = ["a", "ab", "b", "ba"]
        result = self.solution.wordBreak(s, wordDict)
        
        # Should find multiple valid combinations
        valid_combinations = []
        for sentence in result:
            words = sentence.split()
            if "".join(words) == s and all(word in wordDict for word in words):
                valid_combinations.append(sentence)
        
        assert len(valid_combinations) == len(result)
        assert len(result) > 1  # Should have multiple solutions
    
    def test_memoization_effectiveness(self):
        """Test that memoization prevents redundant computation."""
        s = "aaaaaaaaaa"  # 10 a's
        wordDict = ["a", "aa", "aaa"]
        
        start_time = time.time()
        result = self.solution.wordBreak(s, wordDict)
        end_time = time.time()
        
        assert isinstance(result, list)
        # Should complete in reasonable time due to memoization
        assert end_time - start_time < 2.0
    
    # Regression tests
    def test_known_failing_cases(self):
        """Test cases that have historically caused issues."""
        # Case 1: Empty result when solution exists
        s = "cars"
        wordDict = ["car", "ca", "rs"]
        result = self.solution.wordBreak(s, wordDict)
        expected = ["ca rs"]
        assert sorted(result) == sorted(expected)
        
        # Case 2: Missing solutions due to early termination
        s = "abcd"
        wordDict = ["a", "abc", "b", "cd"]
        result = self.solution.wordBreak(s, wordDict)
        expected = ["a b cd", "abc d"] if "d" in wordDict else ["a b cd"]
        # At least one solution should exist
        assert len(result) >= 1
    
    def test_order_independence(self):
        """Test that word dictionary order doesn't affect results."""
        s = "catdog"
        wordDict1 = ["cat", "dog"]
        wordDict2 = ["dog", "cat"]
        
        result1 = self.solution.wordBreak(s, wordDict1)
        result2 = self.solution.wordBreak(s, wordDict2)
        
        assert sorted(result1) == sorted(result2)
    
    # Integration tests
    def test_complex_real_world_example(self):
        """Test complex real-world-like example."""
        s = "thequickbrownfox"
        wordDict = ["the", "quick", "brown", "fox", "qu", "ick", "br", "own", "fo", "x"]
        result = self.solution.wordBreak(s, wordDict)
        
        # Should find at least the obvious solution
        assert "the quick brown fox" in result
        # All results should be valid
        for sentence in result:
            words = sentence.split()
            reconstructed = "".join(words)
            assert reconstructed == s
            for word in words:
                assert word in wordDict


if __name__ == "__main__":
    pytest.main([__file__, "-v"])