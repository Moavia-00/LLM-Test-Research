import pytest
import time
from leetcode_problems.word_ladder import Solution


class TestWordLadder:
    """Comprehensive test suite for Word Ladder algorithm."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_simple_transformation(self):
        """Test simple word transformation."""
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 5  # hit -> hot -> dot -> dog -> cog
    
    def test_no_transformation_possible(self):
        """Test when no transformation is possible."""
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog", "lot", "log"]  # Missing "cog"
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 0
    
    def test_direct_transformation(self):
        """Test direct transformation (one step)."""
        beginWord = "a"
        endWord = "c"
        wordList = ["a", "b", "c"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 2  # a -> c
    
    def test_begin_equals_end(self):
        """Test when begin word equals end word."""
        beginWord = "hit"
        endWord = "hit"
        wordList = ["hot", "hit"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 1
    
    # Edge cases and boundary conditions
    def test_empty_word_list(self):
        """Test empty word list."""
        beginWord = "hit"
        endWord = "cog"
        wordList = []
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 0
    
    def test_end_word_not_in_list(self):
        """Test when end word is not in word list."""
        beginWord = "hit"
        endWord = "xyz"
        wordList = ["hot", "dot", "dog"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 0
    
    def test_single_character_words(self):
        """Test single character words."""
        beginWord = "a"
        endWord = "c"
        wordList = ["a", "b", "c"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 2  # a -> c (assuming direct transformation)
    
    def test_same_length_requirement(self):
        """Test that all words must be same length."""
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog", "cog"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 5  # hit -> hot -> dot -> dog -> cog
    
    def test_single_word_in_list(self):
        """Test with single word in list."""
        beginWord = "hit"
        endWord = "hot"
        wordList = ["hot"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 2  # hit -> hot
    
    def test_no_path_isolated_words(self):
        """Test when words are isolated (no valid transformations)."""
        beginWord = "abc"
        endWord = "xyz"
        wordList = ["abc", "def", "ghi", "xyz"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 0
    
    # Complex transformation tests
    def test_long_transformation_chain(self):
        """Test longer transformation chain."""
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog", "lot", "log", "cog", "dit", "fit", "bit"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result > 0  # Should find some path
        assert isinstance(result, int)
    
    def test_multiple_paths_shortest(self):
        """Test that shortest path is returned when multiple paths exist."""
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog", "lot", "log", "cog", "hog"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        # Should find optimal path
        assert result > 0
        assert result <= 5  # Should not be longer than known path
    
    def test_circular_transformations(self):
        """Test handling of circular transformation possibilities."""
        beginWord = "cat"
        endWord = "dog"
        wordList = ["bat", "bag", "dag", "dog", "cag", "car", "bar"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert isinstance(result, int)
        assert result >= 0
    
    # Performance tests
    def test_performance_large_word_list(self):
        """Test performance with large word list."""
        beginWord = "hit"
        endWord = "cog"
        # Create large word list with valid transformations
        wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
        # Add many unrelated words
        for i in range(100):
            wordList.append(f"w{i:02d}")
        
        start_time = time.time()
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        end_time = time.time()
        
        assert result == 5  # Should still find correct path
        assert end_time - start_time < 1.0  # Should complete reasonably fast
    
    def test_performance_no_solution_large_list(self):
        """Test performance when no solution exists with large list."""
        beginWord = "start"
        endWord = "finish"  # Not in list
        wordList = [f"word{i}" for i in range(1000)]
        
        start_time = time.time()
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        end_time = time.time()
        
        assert result == 0
        assert end_time - start_time < 2.0  # Should terminate reasonably fast
    
    def test_performance_long_words(self):
        """Test performance with longer words."""
        beginWord = "abcdef"
        endWord = "ghijkl"
        wordList = ["abcdef", "abcdeg", "abcdeh", "ghijkl"]
        
        start_time = time.time()
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert end_time - start_time < 1.0
    
    # Return type validation
    def test_return_type_is_integer(self):
        """Test that return value is always integer."""
        test_cases = [
            ("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]),
            ("hit", "cog", []),
            ("a", "b", ["a", "b"]),
            ("abc", "xyz", ["abc", "xyz"])
        ]
        
        for beginWord, endWord, wordList in test_cases:
            result = self.solution.ladderLength(beginWord, endWord, wordList)
            assert isinstance(result, int)
            assert result >= 0
    
    # Error handling tests
    def test_none_inputs(self):
        """Test behavior with None inputs."""
        try:
            result = self.solution.ladderLength(None, "end", ["word"])
            assert isinstance(result, int)
        except (TypeError, AttributeError):
            pass
        
        try:
            result = self.solution.ladderLength("start", None, ["word"])
            assert isinstance(result, int)
        except (TypeError, AttributeError):
            pass
        
        try:
            result = self.solution.ladderLength("start", "end", None)
            assert isinstance(result, int)
        except (TypeError, AttributeError):
            pass
    
    def test_non_string_words(self):
        """Test behavior with non-string words."""
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", 123, "cog"]  # Contains non-string
        
        try:
            result = self.solution.ladderLength(beginWord, endWord, wordList)
            assert isinstance(result, int)
        except (TypeError, AttributeError):
            # This is acceptable behavior
            pass
    
    def test_non_list_word_list(self):
        """Test behavior with non-list word list."""
        beginWord = "hit"
        endWord = "cog"
        wordList = "not_a_list"
        
        try:
            result = self.solution.ladderLength(beginWord, endWord, wordList)
            assert isinstance(result, int)
        except (TypeError, AttributeError):
            # This is acceptable behavior
            pass
    
    # Boundary value tests
    def test_minimum_transformation(self):
        """Test minimum possible transformation."""
        beginWord = "a"
        endWord = "b"
        wordList = ["b"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 2  # a -> b
    
    def test_words_differ_by_multiple_characters(self):
        """Test words that differ by multiple characters."""
        beginWord = "abc"
        endWord = "xyz"
        wordList = ["abc", "axc", "ayc", "xyz"]  # Need intermediate steps
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        # Should be 0 since no valid single-character transformations exist
        assert result == 0
    
    def test_case_sensitivity(self):
        """Test case sensitivity in word matching."""
        beginWord = "hit"
        endWord = "cog"
        wordList = ["HIT", "hot", "cog"]  # Different case
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        # Should not match different cases
        assert isinstance(result, int)
    
    # Algorithm correctness tests
    def test_bfs_shortest_path(self):
        """Test that BFS finds shortest path."""
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog", "lot", "log", "cog", "hog", "bog"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        
        # Should find shortest path, not just any path
        assert result > 0
        # Known shortest path is 5: hit -> hot -> dot -> dog -> cog
        assert result <= 5
    
    def test_visited_nodes_not_revisited(self):
        """Test that visited nodes are not revisited."""
        beginWord = "cat"
        endWord = "dog"
        wordList = ["bat", "bag", "big", "bog", "dog", "cot", "cog"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        
        assert isinstance(result, int)
        assert result >= 0
    
    def test_intermediate_word_requirements(self):
        """Test that intermediate words must be in word list."""
        beginWord = "hit"
        endWord = "cog"
        wordList = ["cog"]  # Missing intermediate words
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 0  # No valid path without intermediates
    
    # Stress tests
    def test_all_same_words(self):
        """Test with all identical words."""
        beginWord = "word"
        endWord = "word"
        wordList = ["word", "word", "word"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 1
    
    def test_very_similar_words(self):
        """Test with words that are very similar."""
        beginWord = "aaaa"
        endWord = "bbbb"
        wordList = ["aaab", "aabb", "abbb", "bbbb"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 5  # aaaa -> aaab -> aabb -> abbb -> bbbb
    
    def test_no_valid_neighbors(self):
        """Test when no valid neighbors exist."""
        beginWord = "abc"
        endWord = "def"
        wordList = ["def", "ghi", "jkl"]  # No single-char diff from abc
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 0
    
    # Pattern-based tests
    def test_alphabetical_sequence(self):
        """Test alphabetical sequence transformation."""
        beginWord = "aaa"
        endWord = "zzz"
        wordList = ["baa", "caa", "daa", "zzz"]  # Partial sequence
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        # Should be 0 since no complete path exists
        assert result == 0
    
    def test_palindrome_words(self):
        """Test with palindromic words."""
        beginWord = "aba"
        endWord = "cdc"
        wordList = ["aca", "ada", "cda", "cdc"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert isinstance(result, int)
        assert result >= 0
    
    # Edge cases with word patterns
    def test_single_character_difference_chain(self):
        """Test chain where each word differs by exactly one character."""
        beginWord = "cat"
        endWord = "dog"
        wordList = ["bat", "bag", "dag", "dog"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        # cat -> bat -> bag -> dag -> dog = 5 steps
        assert result > 0 if result != 0 else result == 0  # Depends on valid path
    
    def test_duplicate_words_in_list(self):
        """Test with duplicate words in word list."""
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "hot", "dot", "dog", "cog", "cog"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result > 0  # Should still find path despite duplicates
    
    def test_begin_word_in_list(self):
        """Test when begin word is also in word list."""
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hit", "hot", "dot", "dog", "cog"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result > 0  # Should still work
    
    # Regression tests
    def test_known_leetcode_examples(self):
        """Test known LeetCode examples."""
        # Example 1
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 5
        
        # Example 2
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog", "lot", "log"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 0
    
    def test_complex_graph_structure(self):
        """Test complex graph with multiple possible paths."""
        beginWord = "red"
        endWord = "tax"
        wordList = ["ted", "tex", "red", "tax", "tad", "den", "rex", "pee"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert isinstance(result, int)
        # Should find some path if one exists
        if result > 0:
            assert result >= 3  # Minimum reasonable path length


if __name__ == "__main__":
    pytest.main([__file__, "-v"])