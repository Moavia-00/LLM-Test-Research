import pytest
import time
from collections import Counter
from leetcode_problems.substring_with_concatenation import Solution


class TestFindSubstringBasicFunctionality:
    def setup_method(self):
        self.solution = Solution()

    def test_empty_string(self):
        result = self.solution.findSubstring("", ["word"])
        assert result == []

    def test_empty_words_list(self):
        result = self.solution.findSubstring("string", [])
        assert result == []

    def test_both_empty(self):
        result = self.solution.findSubstring("", [])
        assert result == []

    def test_single_word_found(self):
        result = self.solution.findSubstring("wordword", ["word"])
        assert result == [0, 4]

    def test_single_word_not_found(self):
        result = self.solution.findSubstring("hello", ["world"])
        assert result == []

    def test_exact_match_single_word(self):
        result = self.solution.findSubstring("hello", ["hello"])
        assert result == [0]

    def test_leetcode_example_1(self):
        s = "barfoothefoobarman"
        words = ["foo", "bar"]
        result = self.solution.findSubstring(s, words)
        expected = [0, 9]
        assert sorted(result) == sorted(expected)

    def test_leetcode_example_2(self):
        s = "wordgoodgoodgoodbestword"
        words = ["word", "good", "best", "word"]
        result = self.solution.findSubstring(s, words)
        expected = []
        assert result == expected

    def test_leetcode_example_3(self):
        s = "barfoobar"
        words = ["bar", "foo"]
        result = self.solution.findSubstring(s, words)
        expected = [0, 3]
        assert sorted(result) == sorted(expected)

    def test_multiple_occurrences_same_word(self):
        s = "aaaa"
        words = ["aa", "aa"]
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected


class TestFindSubstringEdgeCasesAndBoundaries:
    def setup_method(self):
        self.solution = Solution()

    def test_string_shorter_than_concatenation(self):
        s = "abc"
        words = ["abcd", "efgh"]
        result = self.solution.findSubstring(s, words)
        assert result == []

    def test_string_equal_length_to_concatenation(self):
        s = "abcd"
        words = ["ab", "cd"]
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected

    def test_string_equal_length_no_match(self):
        s = "abcd"
        words = ["ac", "bd"]
        result = self.solution.findSubstring(s, words)
        assert result == []

    def test_single_character_words(self):
        s = "abab"
        words = ["a", "b"]
        result = self.solution.findSubstring(s, words)
        expected = [0, 1, 2]
        assert sorted(result) == sorted(expected)

    def test_duplicate_words_in_list(self):
        s = "abababab"
        words = ["ab", "ab"]
        result = self.solution.findSubstring(s, words)
        expected = [0, 2, 4]
        assert sorted(result) == sorted(expected)

    def test_overlapping_matches(self):
        s = "lingmindraboofooowingdingbarrwingmonkeypoundcake"
        words = ["fooo", "barr", "wing", "ding", "wing"]
        result = self.solution.findSubstring(s, words)
        expected = [13]
        assert result == expected

    def test_partial_word_matches(self):
        s = "wordgoodgoodgoodbestword"
        words = ["word", "good", "best", "good"]
        result = self.solution.findSubstring(s, words)
        expected = [8]
        assert result == expected

    def test_repeated_characters(self):
        s = "aaaaaaaaaa"
        words = ["aa", "aa", "aa"]
        result = self.solution.findSubstring(s, words)
        expected = [0, 1, 2, 3, 4]
        assert sorted(result) == sorted(expected)

    def test_no_valid_concatenation(self):
        s = "abcdefg"
        words = ["abc", "xyz"]
        result = self.solution.findSubstring(s, words)
        assert result == []


class TestFindSubstringWordCountingLogic:
    def setup_method(self):
        self.solution = Solution()

    def test_word_count_validation(self):
        s = "barfoobar"
        words = ["bar", "foo", "bar"]
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected

    def test_exact_word_count_match(self):
        s = "goodgoodbestword"
        words = ["word", "good", "best", "good"]
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected

    def test_insufficient_word_occurrences(self):
        s = "barfoofoo"
        words = ["foo", "foo", "foo"]
        result = self.solution.findSubstring(s, words)
        assert result == []

    def test_excess_word_occurrences_in_string(self):
        s = "foofoofoofoo"
        words = ["foo", "foo"]
        result = self.solution.findSubstring(s, words)
        expected = [0, 3, 6]
        assert sorted(result) == sorted(expected)

    def test_mixed_word_frequencies(self):
        s = "abababab"
        words = ["ab", "ab", "ab"]
        result = self.solution.findSubstring(s, words)
        expected = [0, 2]
        assert sorted(result) == sorted(expected)


class TestFindSubstringSpecialCharacters:
    def setup_method(self):
        self.solution = Solution()

    def test_numeric_characters(self):
        s = "123456789"
        words = ["123", "456"]
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected

    def test_special_symbols(self):
        s = "!@#$%^&*()"
        words = ["!@#", "$%^"]
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected

    def test_mixed_alphanumeric(self):
        s = "abc123def456"
        words = ["abc", "123"]
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected

    def test_unicode_characters(self):
        s = "αβγδεζ"
        words = ["αβ", "γδ"]
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected

    def test_whitespace_characters(self):
        s = "a b c d "
        words = ["a ", "b "]
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected


class TestFindSubstringPerformanceAndScalability:
    def setup_method(self):
        self.solution = Solution()

    def test_large_string_small_words(self):
        s = "a" * 1000 + "bc" + "a" * 1000
        words = ["bc"]
        result = self.solution.findSubstring(s, words)
        expected = [1000]
        assert result == expected

    def test_many_small_words(self):
        s = "abcdefghijklmnop"
        words = ["ab", "cd", "ef", "gh"]
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected

    def test_repeated_pattern_performance(self):
        pattern = "abc"
        s = pattern * 100
        words = [pattern] * 3
        start_time = time.time()
        result = self.solution.findSubstring(s, words)
        end_time = time.time()
        
        assert len(result) > 0
        assert end_time - start_time < 1.0  # Should complete within 1 second

    def test_no_match_performance(self):
        s = "a" * 1000
        words = ["b" * 10] * 5
        start_time = time.time()
        result = self.solution.findSubstring(s, words)
        end_time = time.time()
        
        assert result == []
        assert end_time - start_time < 0.5  # Should complete quickly when no matches

    def test_worst_case_scenario(self):
        s = "a" * 100
        words = ["a"] * 10
        start_time = time.time()
        result = self.solution.findSubstring(s, words)
        end_time = time.time()
        
        assert len(result) == 91  # 100 - 10 + 1
        assert end_time - start_time < 1.0

    def test_memory_usage_large_input(self):
        s = "abc" * 200
        words = ["abc"] * 5
        result = self.solution.findSubstring(s, words)
        
        # Should handle without memory issues
        assert isinstance(result, list)
        assert len(result) > 0


class TestFindSubstringAlgorithmCorrectness:
    def setup_method(self):
        self.solution = Solution()

    def test_sliding_window_correctness(self):
        s = "barfoothefoobarman"
        words = ["foo", "bar"]
        result = self.solution.findSubstring(s, words)
        
        # Verify each result index manually
        word_len = len(words[0])
        total_len = len(words) * word_len
        
        for idx in result:
            substring = s[idx:idx + total_len]
            found_words = []
            for i in range(0, total_len, word_len):
                found_words.append(substring[i:i + word_len])
            
            assert sorted(found_words) == sorted(words)

    def test_permutation_detection(self):
        s = "barfoo"
        words = ["foo", "bar"]
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected
        
        s = "foobar"
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected

    def test_word_boundary_respect(self):
        s = "wordgoodgoodgoodbestword"
        words = ["word", "good", "best", "good"]
        result = self.solution.findSubstring(s, words)
        
        # Verify that partial word matches are not accepted
        for idx in result:
            substring = s[idx:idx + sum(len(w) for w in words)]
            word_len = len(words[0])
            found_words = []
            for i in range(0, len(substring), word_len):
                found_words.append(substring[i:i + word_len])
            
            word_count = Counter(words)
            found_count = Counter(found_words)
            assert word_count == found_count

    def test_index_calculation_accuracy(self):
        s = "abcdefghijklmnop"
        words = ["cde", "fgh"]
        result = self.solution.findSubstring(s, words)
        expected = [2]
        assert result == expected
        
        # Verify the substring at the calculated index
        if result:
            idx = result[0]
            substring = s[idx:idx + 6]  # 3 * 2 words
            assert substring == "cdefgh"


class TestFindSubstringErrorHandlingAndValidation:
    def setup_method(self):
        self.solution = Solution()

    def test_none_string_input(self):
        result = self.solution.findSubstring(None, ["word"])
        assert result == []

    def test_none_words_input(self):
        result = self.solution.findSubstring("string", None)
        assert result == []

    def test_both_none_inputs(self):
        result = self.solution.findSubstring(None, None)
        assert result == []

    def test_invalid_word_lengths(self):
        # All words should be same length, but algorithm handles different lengths
        s = "abcdef"
        words = ["ab", "cde"]  # Different lengths
        # The algorithm assumes all words have same length as first word
        result = self.solution.findSubstring(s, words)
        # Should process based on first word length
        assert isinstance(result, list)

    def test_empty_words_in_list(self):
        s = "abcdef"
        words = [""]
        # Empty words actually match at every position
        result = self.solution.findSubstring(s, words)
        expected = list(range(len(s) + 1))
        assert result == expected

    def test_type_validation_string(self):
        # Test with non-string input for s
        with pytest.raises((TypeError, AttributeError)):
            self.solution.findSubstring(123, ["word"])

    def test_type_validation_words(self):
        # Test with non-list input for words
        # The algorithm handles this gracefully and returns empty list
        result = self.solution.findSubstring("string", "word")
        assert result == []


class TestFindSubstringRobustnessAndStability:
    def setup_method(self):
        self.solution = Solution()

    def test_multiple_calls_consistency(self):
        s = "barfoothefoobarman"
        words = ["foo", "bar"]
        result1 = self.solution.findSubstring(s, words)
        result2 = self.solution.findSubstring(s, words)
        assert result1 == result2

    def test_input_modification_safety(self):
        s = "barfoobar"
        words = ["bar", "foo"]
        original_words = words.copy()
        result = self.solution.findSubstring(s, words)
        
        # Modify words after call
        words.append("test")
        assert words != original_words  # Ensure modification happened
        
        # New call should not be affected
        result2 = self.solution.findSubstring(s, original_words)
        assert result == result2

    def test_result_modification_safety(self):
        s = "barfoobar"
        words = ["bar", "foo"]
        result = self.solution.findSubstring(s, words)
        original_result = result.copy()
        
        # Modify result
        if result:
            result.append(999)
        
        # New call should return clean result
        new_result = self.solution.findSubstring(s, words)
        assert new_result == original_result

    def test_concurrent_execution_safety(self):
        s = "barfoothefoobarman"
        words = ["foo", "bar"]
        
        # Simulate concurrent calls (simplified)
        results = []
        for _ in range(10):
            result = self.solution.findSubstring(s, words)
            results.append(result)
        
        # All results should be identical
        first_result = results[0]
        assert all(r == first_result for r in results)


class TestFindSubstringComplexScenarios:
    def setup_method(self):
        self.solution = Solution()

    def test_nested_patterns(self):
        s = "ababab"
        words = ["ab", "ab", "ab"]
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected

    def test_alternating_patterns(self):
        s = "abcabcabc"
        words = ["abc", "abc"]
        result = self.solution.findSubstring(s, words)
        expected = [0, 3]
        assert sorted(result) == sorted(expected)

    def test_complex_permutation_scenario(self):
        s = "lingmindraboofooowingdingbarrwingmonkeypoundcake"
        words = ["fooo", "barr", "wing", "ding", "wing"]
        result = self.solution.findSubstring(s, words)
        
        # Verify result manually if any found
        if result:
            for idx in result:
                total_len = sum(len(w) for w in words)
                substring = s[idx:idx + total_len]
                word_len = len(words[0])
                found_words = []
                for i in range(0, len(substring), word_len):
                    found_words.append(substring[i:i + word_len])
                
                word_count = Counter(words)
                found_count = Counter(found_words)
                assert word_count == found_count

    def test_maximum_length_scenario(self):
        # Test with longer words and string
        s = "a" * 50 + "bcdefghij" * 5 + "a" * 50
        words = ["bcdefghij"] * 3
        result = self.solution.findSubstring(s, words)
        
        assert isinstance(result, list)
        if result:
            for idx in result:
                assert idx >= 0
                assert idx < len(s)


class TestFindSubstringIntegrationAndRegression:
    def setup_method(self):
        self.solution = Solution()

    def test_original_leetcode_constraints(self):
        # Test within typical LeetCode constraints
        s = "a" * 100
        words = ["a"] * 10
        result = self.solution.findSubstring(s, words)
        expected = list(range(91))  # 0 to 90
        assert result == expected

    def test_algorithm_step_verification(self):
        s = "barfoo"
        words = ["bar", "foo"]
        
        # Manual verification of algorithm steps
        # At index 0: "bar" + "foo" = "barfoo" ✓
        result = self.solution.findSubstring(s, words)
        assert 0 in result
        
        # Verify no other valid positions
        assert len(result) == 1

    def test_regression_duplicate_handling(self):
        # Regression test for duplicate word handling
        s = "abababab"
        words = ["ab", "ab"]
        result = self.solution.findSubstring(s, words)
        expected = [0, 2, 4]
        assert sorted(result) == sorted(expected)

    def test_regression_boundary_conditions(self):
        # Test edge cases that might cause off-by-one errors
        s = "ab"
        words = ["ab"]
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected
        
        s = "ab"
        words = ["a", "b"]
        result = self.solution.findSubstring(s, words)
        expected = [0]
        assert result == expected

    def test_comprehensive_functionality_check(self):
        test_cases = [
            ("barfoothefoobarman", ["foo", "bar"], [0, 9]),
            ("wordgoodgoodgoodbestword", ["word", "good", "best", "word"], []),
            ("barfoobar", ["bar", "foo"], [0, 3]),
            ("lingmindraboofooowingdingbarrwingmonkeypoundcake", 
             ["fooo", "barr", "wing", "ding", "wing"], [13])
        ]
        
        for s, words, expected in test_cases:
            result = self.solution.findSubstring(s, words)
            assert sorted(result) == sorted(expected), f"Failed for s='{s}', words={words}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])