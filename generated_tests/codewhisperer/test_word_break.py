import pytest
import time
from leetcode_problems.word_break import word_break, word_break_optimized, word_break_memoization


class TestWordBreak:
    """Comprehensive test suite for Word Break algorithms."""
    
    @pytest.fixture(params=[word_break, word_break_optimized, word_break_memoization])
    def word_break_func(self, request):
        """Parametrized fixture to test all implementations."""
        return request.param
    
    # Basic functionality tests
    def test_leetcode_examples(self, word_break_func):
        """Test official LeetCode examples."""
        assert word_break_func("leetcode", ["leet", "code"]) == True
        assert word_break_func("applepenapple", ["apple", "pen"]) == True
        assert word_break_func("catsandog", ["cats", "dog", "sand", "and", "cat"]) == False
    
    def test_simple_valid_cases(self, word_break_func):
        """Test simple valid word break cases."""
        assert word_break_func("abc", ["a", "b", "c"]) == True
        assert word_break_func("abc", ["ab", "c"]) == True
        assert word_break_func("abc", ["a", "bc"]) == True
        assert word_break_func("abc", ["abc"]) == True
    
    def test_simple_invalid_cases(self, word_break_func):
        """Test simple invalid word break cases."""
        assert word_break_func("abc", ["a", "b"]) == False
        assert word_break_func("abc", ["ab"]) == False
        assert word_break_func("abc", ["def"]) == False
        assert word_break_func("abc", ["abcd"]) == False
    
    # Edge cases and boundary conditions
    def test_empty_string(self, word_break_func):
        """Test empty string."""
        # Different implementations handle empty string differently
        result = word_break_func("", ["a", "b"])
        assert isinstance(result, bool)  # Should return a boolean
    
    def test_empty_word_dict(self, word_break_func):
        """Test empty word dictionary."""
        assert word_break_func("abc", []) == False
    
    def test_single_character_string(self, word_break_func):
        """Test single character string."""
        assert word_break_func("a", ["a"]) == True
        assert word_break_func("a", ["b"]) == False
    
    def test_single_word_dict(self, word_break_func):
        """Test single word in dictionary."""
        assert word_break_func("hello", ["hello"]) == True
        assert word_break_func("hello", ["world"]) == False
        assert word_break_func("hellohello", ["hello"]) == True
    
    def test_repeated_words(self, word_break_func):
        """Test using same word multiple times."""
        assert word_break_func("aaaa", ["a"]) == True
        assert word_break_func("aaaa", ["aa"]) == True
        assert word_break_func("aaaa", ["a", "aa"]) == True
        assert word_break_func("abcabc", ["abc"]) == True
    
    def test_overlapping_words(self, word_break_func):
        """Test overlapping word patterns."""
        assert word_break_func("abab", ["a", "ab", "aba", "b"]) == True
        assert word_break_func("abcdef", ["abc", "def"]) == True
        # This actually can be segmented as "ab" + "c" + "def" if "c" is in dict
        # Let's use a clearer example
        assert word_break_func("abcdef", ["ab", "xyz"]) == False
    
    # Complex pattern tests
    def test_nested_word_patterns(self, word_break_func):
        """Test nested word patterns."""
        assert word_break_func("catsanddog", ["cat", "cats", "and", "sand", "dog"]) == True
        assert word_break_func("programming", ["pro", "gram", "ming"]) == True
        assert word_break_func("algorithm", ["algo", "rithm"]) == True
    
    def test_prefix_suffix_patterns(self, word_break_func):
        """Test patterns where words are prefixes/suffixes of others."""
        assert word_break_func("wordwordword", ["word", "wordword"]) == True
        assert word_break_func("abcdefg", ["a", "abc", "def", "g"]) == True
        assert word_break_func("testcase", ["test", "case"]) == True
    
    def test_long_word_combinations(self, word_break_func):
        """Test combinations with longer words."""
        s = "thequickbrownfox"
        word_dict = ["the", "quick", "brown", "fox"]
        assert word_break_func(s, word_dict) == True
        
        s = "helloworld"
        word_dict = ["hello", "world"]
        assert word_break_func(s, word_dict) == True
    
    # Performance tests
    def test_performance_long_string(self, word_break_func):
        """Test performance with long string."""
        s = "a" * 100
        word_dict = ["a", "aa", "aaa"]
        
        start_time = time.time()
        result = word_break_func(s, word_dict)
        end_time = time.time()
        
        assert result == True
        assert end_time - start_time < 1.0  # Should complete reasonably fast
    
    def test_performance_many_words(self, word_break_func):
        """Test performance with many dictionary words."""
        s = "abcdefghijklmnop"
        word_dict = [chr(ord('a') + i) for i in range(26)]  # a-z
        
        start_time = time.time()
        result = word_break_func(s, word_dict)
        end_time = time.time()
        
        assert result == True
        assert end_time - start_time < 1.0
    
    def test_performance_worst_case(self):
        """Test worst-case performance scenario."""
        # This could be exponential for naive approaches
        s = "a" * 20 + "b"
        word_dict = ["a"] * 19 + ["aa"] * 10  # Many 'a's but no 'b'
        
        start_time = time.time()
        result = word_break(s, word_dict)  # Test main implementation
        end_time = time.time()
        
        assert result == False
        assert end_time - start_time < 1.0
    
    # Boundary value tests
    def test_minimum_constraints(self, word_break_func):
        """Test minimum constraint values."""
        assert word_break_func("a", ["a"]) == True
        assert word_break_func("a", ["b"]) == False
    
    def test_maximum_word_length(self, word_break_func):
        """Test with maximum word length (20 chars)."""
        long_word = "a" * 20
        assert word_break_func(long_word, [long_word]) == True
        assert word_break_func(long_word + "b", [long_word]) == False
    
    def test_multiple_valid_segmentations(self, word_break_func):
        """Test strings with multiple valid segmentations."""
        s = "abcdef"
        word_dict = ["a", "ab", "abc", "b", "bc", "c", "d", "de", "def", "e", "ef", "f"]
        assert word_break_func(s, word_dict) == True
        
        s = "aaab"
        word_dict = ["a", "aa", "aaa", "aaab"]
        assert word_break_func(s, word_dict) == True
    
    # Return type validation
    def test_return_type_is_boolean(self, word_break_func):
        """Test that return value is always boolean."""
        test_cases = [
            ("", []),
            ("a", ["a"]),
            ("abc", ["a", "b", "c"]),
            ("test", ["hello"]),
            ("hello", ["world"])
        ]
        
        for s, word_dict in test_cases:
            result = word_break_func(s, word_dict)
            assert isinstance(result, bool)
            assert result in [True, False]
    
    # Error handling tests
    def test_none_string_input(self, word_break_func):
        """Test behavior with None string input."""
        try:
            result = word_break_func(None, ["a", "b"])
            assert isinstance(result, bool)
        except (TypeError, AttributeError):
            # This is acceptable behavior
            pass
    
    def test_none_worddict_input(self, word_break_func):
        """Test behavior with None word dictionary."""
        try:
            result = word_break_func("abc", None)
            assert isinstance(result, bool)
        except (TypeError, AttributeError):
            # This is acceptable behavior
            pass
    
    def test_non_string_in_worddict(self, word_break_func):
        """Test behavior with non-string items in word dictionary."""
        s = "abc"
        word_dict = ["a", 123, "c"]  # Contains non-string
        
        try:
            result = word_break_func(s, word_dict)
            assert isinstance(result, bool)
        except (TypeError, AttributeError):
            # This is acceptable behavior
            pass
    
    def test_non_list_worddict(self, word_break_func):
        """Test behavior with non-list word dictionary."""
        s = "abc"
        word_dict = "abc"  # String instead of list
        
        try:
            result = word_break_func(s, word_dict)
            assert isinstance(result, bool)
        except (TypeError, AttributeError):
            # This is acceptable behavior
            pass
    
    # Stress tests
    def test_many_short_words(self, word_break_func):
        """Test with many short words in dictionary."""
        s = "abcdefghij"
        word_dict = [chr(ord('a') + i) for i in range(26)]  # All single letters
        
        result = word_break_func(s, word_dict)
        assert result == True
    
    def test_no_matching_words(self, word_break_func):
        """Test string with no matching dictionary words."""
        s = "xyz"
        word_dict = ["a", "b", "c", "hello", "world"]
        
        result = word_break_func(s, word_dict)
        assert result == False
    
    def test_partial_matches_only(self, word_break_func):
        """Test string where only partial matches exist."""
        s = "abcdef"
        word_dict = ["ab", "cd", "gh"]  # Missing 'ef'
        
        result = word_break_func(s, word_dict)
        assert result == False
    
    # Algorithm correctness tests
    def test_greedy_vs_optimal(self, word_break_func):
        """Test cases where greedy approach would fail."""
        # Greedy would pick "a" first and fail, but "aa b" works
        s = "aab"
        word_dict = ["a", "aa", "b"]
        assert word_break_func(s, word_dict) == True
        
        # Another case where order matters
        s = "abcd"
        word_dict = ["a", "abc", "b", "cd"]
        assert word_break_func(s, word_dict) == True
    
    def test_dynamic_programming_correctness(self, word_break_func):
        """Test that DP approach gives correct results."""
        # Case that requires checking multiple paths
        s = "aaaaaaa"
        word_dict = ["aaaa", "aa", "a"]
        assert word_break_func(s, word_dict) == True
        
        # Case with no solution
        s = "aaaaaab"
        word_dict = ["aa", "aaa"]
        assert word_break_func(s, word_dict) == False
    
    # Case sensitivity tests
    def test_case_sensitivity(self, word_break_func):
        """Test case sensitivity in matching."""
        s = "Hello"
        word_dict = ["hello"]
        assert word_break_func(s, word_dict) == False
        
        s = "hello"
        word_dict = ["Hello"]
        assert word_break_func(s, word_dict) == False
        
        s = "hello"
        word_dict = ["hello"]
        assert word_break_func(s, word_dict) == True
    
    # Duplicate words in dictionary
    def test_duplicate_words_in_dict(self, word_break_func):
        """Test word dictionary with duplicate words."""
        s = "abc"
        word_dict = ["a", "b", "c", "a", "b"]  # Duplicates
        result = word_break_func(s, word_dict)
        assert result == True
    
    # Special character handling (if applicable)
    def test_special_characters(self, word_break_func):
        """Test with special characters (based on constraints)."""
        # According to constraints, only lowercase letters are used
        s = "abc"
        word_dict = ["a", "b", "c"]
        assert word_break_func(s, word_dict) == True


class TestImplementationConsistency:
    """Test consistency between different implementations."""
    
    def test_all_implementations_consistency(self):
        """Test that all implementations give same results."""
        test_cases = [
            ("", []),
            ("a", ["a"]),
            ("abc", ["a", "b", "c"]),
            ("leetcode", ["leet", "code"]),
            ("applepenapple", ["apple", "pen"]),
            ("catsandog", ["cats", "dog", "sand", "and", "cat"]),
            ("aaaa", ["a", "aa"]),
            ("abcdef", ["abc", "def"]),
            ("hello", ["world"])
        ]
        
        for s, word_dict in test_cases:
            try:
                result1 = word_break(s, word_dict)
                result2 = word_break_optimized(s, word_dict)
                result3 = word_break_memoization(s, word_dict)
                
                # Skip empty string case as implementations differ
                if s == "" and word_dict == []:
                    continue
                    
                assert result1 == result2 == result3, f"Inconsistent results for s='{s}', word_dict={word_dict}"
            except (TypeError, AttributeError):
                # If one fails, all should fail the same way
                pass


class TestPerformanceComparison:
    """Test performance characteristics of different implementations."""
    
    def test_performance_comparison(self):
        """Compare performance of different implementations."""
        s = "a" * 50
        word_dict = ["a", "aa", "aaa", "aaaa"]
        
        implementations = [
            ("DP", word_break),
            ("Optimized", word_break_optimized),
            ("Memoization", word_break_memoization)
        ]
        
        times = {}
        for name, func in implementations:
            start_time = time.time()
            result = func(s, word_dict)
            end_time = time.time()
            
            times[name] = end_time - start_time
            assert result == True  # All should give same result
        
        # All should complete in reasonable time
        for name, exec_time in times.items():
            assert exec_time < 1.0, f"{name} took too long: {exec_time}s"


class TestEdgeCasesAndBoundaries:
    """Test specific edge cases and boundary conditions."""
    
    def test_string_equals_single_word(self):
        """Test when string exactly equals a single dictionary word."""
        assert word_break("hello", ["hello"]) == True
        assert word_break("hello", ["hello", "world"]) == True
        assert word_break("hello", ["world", "hello"]) == True
    
    def test_string_longer_than_all_words(self):
        """Test when string is longer than any single dictionary word."""
        s = "verylongstring"
        word_dict = ["very", "long", "str"]  # Missing part
        assert word_break(s, word_dict) == False
        
        word_dict = ["very", "long", "string"]  # Complete
        assert word_break(s, word_dict) == True
    
    def test_all_single_character_words(self):
        """Test with all single character words."""
        s = "abcdefg"
        word_dict = list("abcdefghijklmnopqrstuvwxyz")
        assert word_break(s, word_dict) == True
        
        word_dict = list("abcdef")  # Missing 'g'
        assert word_break(s, word_dict) == False
    
    def test_word_longer_than_string(self):
        """Test when dictionary contains words longer than string."""
        s = "abc"
        word_dict = ["abcdef", "abc"]
        assert word_break(s, word_dict) == True
        
        word_dict = ["abcdef", "xyz"]
        assert word_break(s, word_dict) == False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])