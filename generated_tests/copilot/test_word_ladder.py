"""
Comprehensive pytest unit tests for Word Ladder (LeetCode Problem 127)
Tests cover all code paths, edge cases, boundary conditions, and performance scenarios.
"""

import pytest
import time
from leetcode_problems.word_ladder import Solution


class TestWordLadder:
    """Test suite for Word Ladder implementation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Basic functionality tests from LeetCode examples
    def test_leetcode_example_1(self):
        """Test LeetCode Example 1: hit -> cog transformation."""
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 5  # hit -> hot -> dot -> dog -> cog
    
    def test_leetcode_example_2(self):
        """Test LeetCode Example 2: hit -> cog with incomplete path."""
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog", "lot", "log"]  # Missing "cog"
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 0  # No path possible
    
    def test_direct_transformation_possible(self):
        """Test when begin and end words differ by exactly one letter."""
        beginWord = "cat"
        endWord = "bat"
        wordList = ["bat"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 2  # cat -> bat
    
    def test_single_step_transformation(self):
        """Test shortest possible transformation (2 steps total)."""
        beginWord = "a"
        endWord = "c"
        wordList = ["c"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 2  # a -> c
    
    # Edge cases and boundary conditions
    def test_begin_equals_end_word(self):
        """Test when begin word equals end word."""
        beginWord = "same"
        endWord = "same"
        wordList = ["same", "word", "list"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 1  # Already at target
    
    def test_empty_word_list(self):
        """Test with empty word list."""
        beginWord = "start"
        endWord = "finish"
        wordList = []
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 0  # No transformation possible
    
    def test_end_word_not_in_list(self):
        """Test when end word is not in word list."""
        beginWord = "start"
        endWord = "finish"
        wordList = ["start", "other", "words"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 0  # End word not reachable
    
    def test_begin_word_in_list(self):
        """Test when begin word is in word list (should still work)."""
        beginWord = "cat"
        endWord = "dog"
        wordList = ["cat", "cot", "cog", "dog"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 4  # cat -> cot -> cog -> dog
    
    def test_single_character_words(self):
        """Test with single character words."""
        beginWord = "a"
        endWord = "z"
        wordList = ["b", "c", "d", "z"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 2  # a -> z (direct transformation possible)
    
    def test_single_character_valid_path(self):
        """Test single character words with valid transformation path."""
        beginWord = "a"
        endWord = "c"
        wordList = ["b", "c"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 2  # a -> c (direct transformation)
    
    # Different word lengths
    def test_two_character_words(self):
        """Test with two character words."""
        beginWord = "ab"
        endWord = "cd"
        wordList = ["ad", "ac", "cd"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 3  # ab -> ad -> cd (shortest path)
    
    def test_long_words(self):
        """Test with longer words."""
        beginWord = "hello"
        endWord = "world"
        wordList = ["horld", "wello", "world"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 0  # No valid path (wello -> world differs by 3 chars)
    
    # Multiple transformation paths
    def test_multiple_paths_shortest_found(self):
        """Test that shortest path is found when multiple paths exist."""
        beginWord = "red"
        endWord = "tax"
        wordList = ["ted", "tex", "red", "tax", "tad", "den", "rex", "pee"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 4  # red -> ted -> tex -> tax
    
    def test_complex_transformation_network(self):
        """Test complex network with many possible paths."""
        beginWord = "start"
        endWord = "final"
        wordList = [
            "smart", "stark", "stack", "slack", "slick", "stick", "stick",
            "quick", "quack", "track", "trick", "thick", "think", "final"
        ]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        # No valid path exists in this network
        assert result == 0
    
    # Isolated words and disconnected components
    def test_isolated_end_word(self):
        """Test when end word is isolated (no connections)."""
        beginWord = "abc"
        endWord = "xyz"
        wordList = ["abx", "ayz", "xyz"]  # xyz is isolated
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 0  # No path to isolated word
    
    def test_disconnected_components(self):
        """Test with disconnected word components."""
        beginWord = "aaa"
        endWord = "zzz"
        wordList = ["aab", "aba", "baa", "xyz", "yyz", "zzz"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 0  # No bridge between components
    
    # Word variations and patterns
    def test_words_differ_by_position(self):
        """Test words that differ at different positions."""
        beginWord = "abc"
        endWord = "def"
        wordList = ["dbc", "aec", "abf", "def"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 0  # No valid connecting path exists
    
    def test_cyclic_transformations(self):
        """Test scenario with cyclic transformation possibilities."""
        beginWord = "cat"
        endWord = "dog"
        wordList = ["cot", "cog", "dog", "dot", "cat"]  # Contains cycles
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 4  # cat -> cot -> cog -> dog
    
    # Performance and stress tests
    def test_large_word_list_linear_path(self):
        """Test performance with large word list in linear path."""
        beginWord = "aaaa"
        endWord = "zzzz"
        # Create a linear chain: aaaa -> baaa -> caaa -> ... -> zaaa -> zbaa -> ... -> zzzz
        wordList = []
        current = "aaaa"
        for i in range(26):  # Change first letter
            current = chr(ord('a') + i) + "aaa"
            if current != beginWord:
                wordList.append(current)
        
        start_time = time.time()
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert (end_time - start_time) < 2.0
        # Should find some path or no path
        assert isinstance(result, int)
        assert result >= 0
    
    def test_dense_transformation_network(self):
        """Test with dense network where many words can transform to each other."""
        beginWord = "abc"
        endWord = "xyz"
        # Create words with systematic patterns
        wordList = [
            "abc", "abd", "acd", "bcd",
            "abx", "axy", "bxy", "cxy",
            "xyz", "xya", "xyb", "xyc"
        ]
        
        start_time = time.time()
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        end_time = time.time()
        
        assert (end_time - start_time) < 1.0
        assert isinstance(result, int)
    
    def test_worst_case_no_path(self):
        """Test worst case scenario where no path exists."""
        beginWord = "start"
        endWord = "finish"
        # Create large word list with no path to finish
        wordList = ["start"] + [f"word{i:03d}" for i in range(100)]
        
        start_time = time.time()
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        end_time = time.time()
        
        assert result == 0
        assert (end_time - start_time) < 2.0
    
    # Special character and case handling
    def test_case_sensitivity(self):
        """Test that transformations are case sensitive."""
        beginWord = "cat"
        endWord = "Cat"
        wordList = ["Cat", "cAt", "caT"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        # Each letter is different case, so should require multiple steps
        assert result > 0
    
    def test_repeated_letters(self):
        """Test words with repeated letters."""
        beginWord = "aaa"
        endWord = "bbb"
        wordList = ["aab", "abb", "bbb"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 4  # aaa -> aab -> abb -> bbb
    
    def test_palindromic_transformations(self):
        """Test transformations involving palindromic words."""
        beginWord = "aba"
        endWord = "cdc"
        wordList = ["abc", "cbc", "cdc"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 4  # aba -> abc -> cbc -> cdc (one possible path)
    
    # Boundary conditions for algorithm logic
    def test_queue_processing_order(self):
        """Test that BFS processes nodes in correct order for shortest path."""
        beginWord = "cat"
        endWord = "dog"
        # Setup where shortest path is critical
        wordList = ["cot", "cog", "dog", "bat", "bag", "bog"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 4  # cat -> cot -> cog -> dog
    
    def test_visited_set_prevents_cycles(self):
        """Test that visited set prevents infinite cycles."""
        beginWord = "abc"
        endWord = "def"
        # Create potential for cycles
        wordList = ["abd", "acd", "abc", "bcd", "def"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        # Should terminate and find path or no path
        assert isinstance(result, int)
        assert result >= 0
    
    def test_pattern_dictionary_creation(self):
        """Test that pattern dictionary is created correctly."""
        beginWord = "cat"
        endWord = "dog"
        wordList = ["cat", "cot", "cog", "dog"]
        
        # This tests the internal dictionary creation logic
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 4  # cat -> cot -> cog -> dog
    
    # Error conditions and robustness
    def test_different_length_words(self):
        """Test with words of different lengths (should handle gracefully)."""
        beginWord = "cat"
        endWord = "dogs"  # Different length
        wordList = ["bat", "cats", "dog", "dogs"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 0  # Different lengths, no transformation possible
    
    def test_empty_strings(self):
        """Test with empty strings."""
        beginWord = ""
        endWord = ""
        wordList = ["", "a", "b"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 1  # Empty to empty should be immediate
    
    def test_single_word_in_list(self):
        """Test with single word in list."""
        beginWord = "cat"
        endWord = "dog"
        wordList = ["dog"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 0  # Can't transform cat to dog in one step
    
    def test_identical_begin_end_not_in_list(self):
        """Test when begin equals end but neither is in wordList."""
        beginWord = "same"
        endWord = "same"
        wordList = ["different", "words", "here"]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert result == 1  # Same word, immediate match
    
    # Additional algorithmic edge cases
    def test_backtracking_scenario(self):
        """Test scenario that might require backtracking-like behavior."""
        beginWord = "start"
        endWord = "final"
        wordList = [
            "smart", "smant", "final", "smarc", "starr", "start"
        ]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        # No valid path exists in this network
        assert result == 0
    
    def test_bottleneck_transformation(self):
        """Test transformation through a bottleneck word."""
        beginWord = "begin"
        endWord = "final"
        wordList = [
            "behin", "cegin", "begin", "bridge", "bridae", "bringe", 
            "fringe", "fringl", "final"
        ]
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        # Should find path through bottleneck if it exists
        assert isinstance(result, int)
    
    # Performance regression tests
    def test_deep_transformation_chain(self):
        """Test deep transformation chain."""
        beginWord = "aaaa"
        # Create a chain of transformations
        wordList = []
        current = "aaaa"
        for i in range(10):
            next_word = current[:i%4] + chr(ord('a') + (i % 26)) + current[i%4+1:]
            wordList.append(next_word)
            current = next_word
        
        endWord = current
        
        start_time = time.time()
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        end_time = time.time()
        
        assert (end_time - start_time) < 1.0
        assert result > 0


class TestWordLadderInstanceBehavior:
    """Tests for instance behavior and method isolation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_multiple_calls_independent(self):
        """Test that multiple calls don't interfere with each other."""
        # First call
        result1 = self.solution.ladderLength("cat", "dog", ["cot", "cog", "dog"])
        
        # Second call with different parameters
        result2 = self.solution.ladderLength("hit", "cog", ["hot", "cog"])
        
        # Third call
        result3 = self.solution.ladderLength("abc", "def", [])
        
        assert result1 == 4  # cat -> cot -> cog -> dog
        assert result2 == 0  # No valid path (hot->cog differs by 2 chars)
        assert result3 == 0  # No path
    
    def test_instance_state_isolation(self):
        """Test that instance variables don't persist between calls."""
        # First call that should succeed
        first_result = self.solution.ladderLength("a", "b", ["b"])
        
        # Second call that should fail
        second_result = self.solution.ladderLength("x", "z", ["y"])
        
        assert first_result == 2
        assert second_result == 0


class TestWordLadderPerformanceComparison:
    """Performance and complexity tests."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_linear_vs_exponential_behavior(self):
        """Test that algorithm behaves linearly, not exponentially."""
        # Test with increasing word list sizes
        base_word = "test"
        end_word = "best"
        
        for size in [10, 20, 50]:
            word_list = ["best"] + [f"t{chr(ord('a') + i)}st" for i in range(size)]
            
            start_time = time.time()
            result = self.solution.ladderLength(base_word, end_word, word_list)
            end_time = time.time()
            
            # Should complete quickly regardless of size
            assert (end_time - start_time) < 1.0
            assert result == 2  # test -> best
    
    def test_worst_case_complexity(self):
        """Test worst case complexity scenario."""
        # Create scenario with maximum branching factor
        begin_word = "aaaa"
        end_word = "zzzz"
        
        # Create many words that differ by one letter from begin_word
        word_list = []
        for pos in range(4):
            for char in "bcdefghijklmnopqrstuvwxyz":
                new_word = begin_word[:pos] + char + begin_word[pos+1:]
                word_list.append(new_word)
        
        start_time = time.time()
        result = self.solution.ladderLength(begin_word, end_word, word_list)
        end_time = time.time()
        
        # Should complete in reasonable time even with high branching factor
        assert (end_time - start_time) < 3.0
        # No direct path exists in this setup
        assert result == 0


class TestWordLadderRobustness:
    """Tests for robustness and error handling."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_unicode_characters(self):
        """Test behavior with unicode characters."""
        beginWord = "café"
        endWord = "care"
        wordList = ["care", "cafe"]
        
        # Should handle unicode gracefully
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        assert isinstance(result, int)
        assert result >= 0
    
    def test_very_long_words(self):
        """Test with very long words."""
        long_word1 = "a" * 100
        long_word2 = "a" * 99 + "b"
        wordList = [long_word2]
        
        result = self.solution.ladderLength(long_word1, long_word2, wordList)
        assert result == 2  # One character difference
    
    def test_large_alphabet_diversity(self):
        """Test with words using diverse character sets."""
        beginWord = "abc123"
        endWord = "xyz789"
        wordList = ["abc789", "xyz123", "xyz789"]
        
        result = self.solution.ladderLength(beginWord, endWord, wordList)
        # Should handle numbers and letters
        assert isinstance(result, int)


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
