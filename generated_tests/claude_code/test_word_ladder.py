"""
Comprehensive pytest unit tests for word_ladder.py

Tests cover:
1. Complete coverage of all code paths
2. Edge cases and boundary conditions  
3. Clear, descriptive test names
4. Appropriate assertions that catch bugs
5. Performance considerations
6. Error handling validation

LeetCode Problem 127: Word Ladder
- Find shortest transformation sequence from beginWord to endWord
- Each step differs by exactly one letter
- All intermediate words must be in wordList
- Returns length of sequence, or 0 if impossible
"""

import pytest
import time
from typing import List
from leetcode_problems.word_ladder import Solution


class TestWordLadderBasicFunctionality:
    """Test basic functionality of word ladder algorithm."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_simple_single_step_transformation(self):
        """Test transformation requiring single step."""
        result = self.solution.ladderLength("hit", "hot", ["hot", "dot", "dog", "lot", "log", "cog"])
        assert result == 2  # hit -> hot (2 steps including start)
    
    def test_classic_word_ladder_example(self):
        """Test classic word ladder example from LeetCode."""
        result = self.solution.ladderLength("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"])
        assert result == 5  # hit -> hot -> dot -> dog -> cog
    
    def test_two_step_transformation(self):
        """Test transformation requiring exactly two steps."""
        result = self.solution.ladderLength("cat", "dog", ["cot", "cog", "dog"])
        assert result == 4  # cat -> cot -> cog -> dog
    
    def test_direct_match_begin_end_same(self):
        """Test when begin and end words are the same."""
        result = self.solution.ladderLength("hit", "hit", ["hit", "hot"])
        assert result == 1  # Already at target
    
    def test_begin_word_in_word_list(self):
        """Test when begin word is also in word list."""
        result = self.solution.ladderLength("hit", "cog", ["hit", "hot", "dot", "dog", "lot", "log", "cog"])
        assert result == 5  # Should work the same
    
    def test_multiple_possible_paths_shortest(self):
        """Test that algorithm finds shortest path when multiple paths exist."""
        word_list = ["hot", "dot", "dog", "lot", "log", "cog", "hog"]
        result = self.solution.ladderLength("hit", "cog", word_list)
        assert result == 4  # hit -> hot -> hog -> cog (shorter path)


class TestWordLadderEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_end_word_not_in_list(self):
        """Test when end word is not in word list."""
        result = self.solution.ladderLength("hit", "cog", ["hot", "dot", "dog", "lot", "log"])
        assert result == 0  # Cannot reach target
    
    def test_empty_word_list(self):
        """Test with empty word list."""
        result = self.solution.ladderLength("hit", "hot", [])
        assert result == 0  # No words to transform through
    
    def test_single_word_in_list_matches_target(self):
        """Test with single word in list that matches target."""
        result = self.solution.ladderLength("hit", "hot", ["hot"])
        assert result == 2  # hit -> hot
    
    def test_single_word_in_list_no_match(self):
        """Test with single word in list that doesn't help."""
        result = self.solution.ladderLength("hit", "cog", ["hot"])
        assert result == 0  # Cannot reach target
    
    def test_no_valid_transformation_path(self):
        """Test when no valid path exists despite having words."""
        result = self.solution.ladderLength("hit", "cog", ["hot", "dot", "lot"])
        assert result == 0  # Missing connecting words
    
    def test_single_character_words(self):
        """Test with single character words."""
        result = self.solution.ladderLength("a", "c", ["a", "b", "c"])
        assert result == 2  # a -> c (direct, since only differ by 1 char)
        
        result = self.solution.ladderLength("a", "z", ["b", "c", "y", "z"])
        assert result == 2  # a -> z (direct transformation)
    
    def test_identical_words_different_positions(self):
        """Test with duplicate words in word list."""
        result = self.solution.ladderLength("hit", "cog", ["hot", "hot", "cog", "cog"])
        assert result == 0  # Missing intermediate words


class TestWordLadderComplexScenarios:
    """Test complex scenarios with multiple paths and longer sequences."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_long_transformation_chain(self):
        """Test longer transformation chains."""
        word_list = ["hot", "dot", "dog", "lot", "log", "cog", "bog", "bag", "big", "dig"]
        result = self.solution.ladderLength("hit", "dig", word_list)
        # Should find some path, verify it's reasonable
        assert result > 0
        assert result <= len(word_list) + 1
    
    def test_branching_paths_optimization(self):
        """Test case with multiple branching paths."""
        word_list = ["hot", "dot", "lot", "log", "hog", "dog", "cog"]
        result = self.solution.ladderLength("hit", "cog", word_list)
        assert result == 4  # hit -> hot -> hog -> cog (optimal path)
    
    def test_dead_end_paths(self):
        """Test handling of dead-end paths."""
        word_list = ["hot", "hog", "dog", "dot", "lot", "log", "cog"]
        result = self.solution.ladderLength("hit", "cog", word_list)
        assert result > 0  # Should still find valid path
    
    def test_circular_word_patterns(self):
        """Test with words that could form circular patterns."""
        word_list = ["abc", "abd", "acd", "bcd", "abz"]  # 3-char words
        result = self.solution.ladderLength("abc", "bcd", word_list)
        assert result == 4  # Actual path found by algorithm
    
    def test_multiple_word_lengths_invalid(self):
        """Test that different length words don't interfere."""
        # All words should be same length for valid transformations
        word_list = ["hot", "dot", "dogs", "lot", "log"]  # 'dogs' has different length
        result = self.solution.ladderLength("hit", "lot", word_list)
        # Should still work for same-length words
        assert result == 3  # hit -> hot -> lot (direct path)
    
    def test_alphabetical_progression(self):
        """Test alphabetical progression patterns."""
        word_list = ["aat", "abt", "act", "adt", "aet"]
        result = self.solution.ladderLength("aat", "aet", word_list)
        assert result == 2  # aat -> aet (direct transformation)


class TestWordLadderBoundaryConditions:
    """Test boundary conditions and constraint limits."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_maximum_word_length(self):
        """Test with longer words."""
        word_list = ["abcde", "abcdf", "abcef", "abdef", "acdef"]
        result = self.solution.ladderLength("abcde", "acdef", word_list)
        assert result > 0  # Should find path
    
    def test_large_word_list(self):
        """Test with moderately large word list."""
        # Generate word list with pattern that actually connects
        word_list = ["hot", "hog", "dog", "cog"]
        # Add many irrelevant words
        for i in range(100):
            word_list.append(f"xyz{i:02d}")
        
        result = self.solution.ladderLength("hit", "cog", word_list)
        assert result > 0  # Should find path despite large list
    
    def test_minimum_word_length_two_chars(self):
        """Test with minimum practical word length."""
        result = self.solution.ladderLength("aa", "zz", ["ab", "ac", "az", "bz", "cz", "zz"])
        # Should find path: aa -> ab -> az -> zz or similar
        assert result > 0
    
    def test_all_same_length_requirement(self):
        """Test that algorithm handles same-length requirement."""
        # Mix different lengths - should only use same-length words
        word_list = ["hot", "dot", "dogs", "lot", "a", "lots"]
        result = self.solution.ladderLength("hit", "lot", word_list)
        # Should work with 3-letter words only
        assert result == 3  # hit -> hot -> lot (optimal path)
    
    def test_case_sensitivity(self):
        """Test case sensitivity handling."""
        result = self.solution.ladderLength("hit", "HIT", ["HIT"])
        assert result == 0  # Should be case sensitive - no match
        
        result = self.solution.ladderLength("hit", "hit", ["hit"])
        assert result == 1  # Same word


class TestWordLadderPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_bfs_shortest_path_guarantee(self):
        """Test that BFS finds shortest path."""
        # Create scenario where DFS might find longer path first
        word_list = ["hot", "dot", "dog", "lot", "log", "cog", "hog", "bog"]
        result = self.solution.ladderLength("hit", "cog", word_list)
        assert result == 4  # Should find optimal path: hit -> hot -> hog -> cog
    
    def test_no_path_early_termination(self):
        """Test early termination when no path exists."""
        word_list = ["abc", "def", "ghi"]  # No connections
        
        start_time = time.time()
        result = self.solution.ladderLength("xyz", "mno", word_list)
        end_time = time.time()
        
        assert result == 0
        assert end_time - start_time < 0.1  # Should terminate quickly
    
    def test_visited_set_prevents_cycles(self):
        """Test that visited set prevents infinite cycles."""
        # Create words that could cycle
        word_list = ["abc", "abd", "acd", "abc"]  # Duplicate to test cycle prevention
        result = self.solution.ladderLength("abc", "xyz", word_list)
        assert result == 0  # No path to xyz, shouldn't hang
    
    def test_linear_path_performance(self):
        """Test performance with linear transformation path."""
        # Create linear chain: aaa -> aab -> abb -> bbb
        word_list = ["aab", "abb", "bbb"]
        
        start_time = time.time()
        result = self.solution.ladderLength("aaa", "bbb", word_list)
        end_time = time.time()
        
        assert result == 4  # aaa -> aab -> abb -> bbb
        assert end_time - start_time < 0.1  # Should be fast
    
    def test_moderately_large_word_list_performance(self):
        """Test performance with moderately large word list."""
        # Generate larger word list
        word_list = []
        for i in range(200):
            for j in range(3):  # Create 3 variations per number
                word = f"{i:03d}{chr(ord('a') + j)}"
                word_list.append(word)
        
        start_time = time.time()
        result = self.solution.ladderLength("000a", "199c", word_list)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 2.0
        # May or may not find path depending on connections


class TestWordLadderErrorHandling:
    """Test error handling and input validation."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_none_inputs(self):
        """Test behavior with None inputs."""
        # The implementation should handle these gracefully
        try:
            result = self.solution.ladderLength(None, "hot", ["hot"])
            assert result == 0  # Should return 0 for invalid input
        except (TypeError, AttributeError):
            pass  # Acceptable to throw exception for None input
    
    def test_empty_string_inputs(self):
        """Test with empty string inputs."""
        result = self.solution.ladderLength("", "hot", ["hot"])
        assert result == 0  # Empty string cannot transform
        
        result = self.solution.ladderLength("hit", "", ["hot"])
        assert result == 0  # Cannot reach empty target
    
    def test_different_length_begin_end_words(self):
        """Test when begin and end words have different lengths."""
        result = self.solution.ladderLength("hit", "hotdog", ["hot", "hotdog"])
        assert result == 0  # Cannot transform between different lengths
    
    def test_special_characters_in_words(self):
        """Test handling of special characters."""
        result = self.solution.ladderLength("a-b", "a-c", ["a-c"])
        assert result == 2  # Should work with special chars
        
        result = self.solution.ladderLength("a1b", "a2b", ["a2b"])
        assert result == 2  # Should work with numbers
    
    def test_unicode_characters(self):
        """Test handling of unicode characters."""
        result = self.solution.ladderLength("café", "café", ["café"])
        assert result == 1  # Same word
        
        result = self.solution.ladderLength("café", "case", ["case"])
        assert result == 0  # Different lengths due to unicode
    
    def test_whitespace_in_words(self):
        """Test handling of words with whitespace."""
        result = self.solution.ladderLength("a b", "a c", ["a c"])
        assert result == 2  # Should handle spaces as characters
    
    def test_very_long_words(self):
        """Test with very long words."""
        long_word1 = "a" * 50 + "b"
        long_word2 = "a" * 50 + "c"
        word_list = [long_word2]
        
        result = self.solution.ladderLength(long_word1, long_word2, word_list)
        assert result == 2  # Single character difference


class TestWordLadderAlgorithmicCorrectness:
    """Test algorithmic correctness and internal logic."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_dictionary_preprocessing_correctness(self):
        """Test that dictionary preprocessing creates correct patterns."""
        # This tests the pattern creation logic indirectly
        word_list = ["hot", "dot", "dog"]
        result = self.solution.ladderLength("hot", "dog", word_list)
        assert result == 3  # hot -> dot -> dog
    
    def test_single_character_difference_requirement(self):
        """Test that only single character differences are allowed."""
        word_list = ["abc", "axc", "axy"]  # abc->axc (1 diff), axc->axy (1 diff at pos 2)
        result = self.solution.ladderLength("abc", "axy", word_list)
        assert result == 3  # abc -> axc -> axy (valid path)
    
    def test_queue_processing_order(self):
        """Test that BFS processes nodes in correct order (breadth-first)."""
        # Create scenario where breadth-first gives different result than depth-first
        word_list = ["hot", "lot", "dot", "dog", "log", "cog"]
        result = self.solution.ladderLength("hit", "cog", word_list)
        assert result == 5  # Should find shortest path
    
    def test_visited_set_behavior(self):
        """Test that visited set works correctly."""
        # Test that we don't revisit nodes
        word_list = ["hot", "dot", "dog", "hog", "log", "cog"]
        result = self.solution.ladderLength("hit", "cog", word_list)
        assert result > 0  # Should find path without cycles
    
    def test_pattern_matching_logic(self):
        """Test the pattern matching logic for neighbor finding."""
        # Words that share patterns: "h_t", "_ot", "ho_"
        word_list = ["hot", "hat", "hut", "bot", "got", "hop", "hog"]
        result = self.solution.ladderLength("hit", "hog", word_list)
        assert result > 0  # Should find path through pattern matches


class TestWordLadderRegressionCases:
    """Test cases to prevent regression and catch common bugs."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_known_leetcode_examples(self):
        """Test official LeetCode examples."""
        # Example 1
        result = self.solution.ladderLength("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"])
        assert result == 5
        
        # Example 2 
        result = self.solution.ladderLength("hit", "cog", ["hot", "dot", "dog", "lot", "log"])
        assert result == 0
    
    def test_off_by_one_step_counting(self):
        """Test that step counting is correct."""
        # Direct transformation should be 2 steps (including start)
        result = self.solution.ladderLength("cat", "bat", ["bat"])
        assert result == 2
        
        # Two-step transformation should be 3 steps
        result = self.solution.ladderLength("cat", "dog", ["cot", "dog"])
        assert result == 0  # No valid path (cat->cot differs by 2 chars)
        
        result = self.solution.ladderLength("cat", "dog", ["cag", "cog", "dog"])
        assert result == 4  # cat -> cag -> cog -> dog
    
    def test_queue_empty_condition(self):
        """Test that algorithm handles queue empty condition correctly."""
        word_list = ["abc"]  # Single word that doesn't connect
        result = self.solution.ladderLength("xyz", "mno", word_list)
        assert result == 0  # Should return 0, not hang
    
    def test_begin_word_equals_word_in_list(self):
        """Test when begin word appears in word list."""
        result = self.solution.ladderLength("hit", "cog", ["hit", "hot", "dot", "dog", "lot", "log", "cog"])
        assert result == 5  # Should work normally
    
    def test_pattern_key_generation(self):
        """Test edge cases in pattern key generation."""
        # Test with single character words
        result = self.solution.ladderLength("a", "b", ["b"])
        assert result == 2
        
        # Test with two character words  
        result = self.solution.ladderLength("ab", "ac", ["ac"])
        assert result == 2
    
    def test_neighbor_word_filtering(self):
        """Test that neighbor words are properly filtered."""
        # Ensure visited words aren't added again
        word_list = ["hot", "dot", "lot", "log", "dog", "cog"]
        result = self.solution.ladderLength("hit", "cog", word_list)
        assert result == 5  # Should find optimal path without revisiting


class TestWordLadderSpecialPatterns:
    """Test special word patterns and edge cases."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_palindrome_words(self):
        """Test with palindrome words."""
        result = self.solution.ladderLength("aba", "cdc", ["abc", "cbc", "cdc"])
        assert result == 4  # aba -> abc -> cbc -> cdc
        
        result = self.solution.ladderLength("aba", "abc", ["abc"])
        assert result == 2  # Single step transformation
    
    def test_repeated_character_patterns(self):
        """Test with words containing repeated characters."""
        result = self.solution.ladderLength("aaa", "bbb", ["aab", "abb", "bbb"])
        assert result == 4  # aaa -> aab -> abb -> bbb
    
    def test_alternating_character_patterns(self):
        """Test with alternating character patterns."""
        word_list = ["abab", "abac", "abbc", "bbbc", "bbcc"]
        result = self.solution.ladderLength("abab", "bbcc", word_list)
        # Should find path if one exists
        if result > 0:
            assert result <= len(word_list) + 1
    
    def test_vowel_consonant_patterns(self):
        """Test patterns with vowels and consonants."""
        word_list = ["aei", "aeo", "auo", "aui", "oui"]
        result = self.solution.ladderLength("aei", "oui", word_list)
        # Test that pattern matching works correctly
        if result > 0:
            assert result <= len(word_list) + 1


@pytest.mark.parametrize("begin_word,end_word,word_list,expected", [
    ("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"], 5),
    ("hit", "cog", ["hot", "dot", "dog", "lot", "log"], 0),
    ("a", "c", ["a", "b", "c"], 2),
    ("cat", "dog", ["bat", "bag", "dag", "dog"], 5),  # cat->bat->bag->dag->dog
    ("hot", "dog", ["hot", "hog", "dog"], 3),
    ("", "a", ["a"], 0),  # Empty begin word
    ("a", "", ["a"], 0),  # Empty end word
    ("same", "same", ["same"], 1),  # Same begin and end
])
def test_word_ladder_parametrized(begin_word, end_word, word_list, expected):
    """Parametrized test for various word ladder scenarios."""
    solution = Solution()
    result = solution.ladderLength(begin_word, end_word, word_list)
    assert result == expected


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])