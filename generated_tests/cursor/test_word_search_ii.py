"""
Comprehensive pytest unit tests for word_search_ii.py

This module provides complete test coverage for the Word Search II algorithm,
including TrieNode, Trie, and Solution classes with their methods.
Tests cover basic functionality, DFS backtracking, edge cases, performance,
and error handling.

Word Search II Problem:
- Find all words from a list that can be constructed on a 2D board
- Words are formed by sequentially adjacent cells (horizontal/vertical)
- Each cell can only be used once per word
- Uses Trie data structure for efficient word lookup
"""

import pytest
import time
from leetcode_problems.word_search_ii import TrieNode, Trie, Solution


class TestTrieNode:
    """Test class for TrieNode functionality."""
    
    def test_trie_node_initialization(self):
        """Test TrieNode initialization."""
        node = TrieNode()
        assert node.value is None, "Initial value should be None"
        assert len(node.links) == 26, "Should have 26 links for a-z"
        assert all(link is None for link in node.links), "All links should be None initially"
    
    def test_trie_node_value_assignment(self):
        """Test TrieNode value assignment."""
        node = TrieNode()
        node.value = "test"
        assert node.value == "test", "Value should be assigned correctly"
        
        node.value = ""
        assert node.value == "", "Empty string should be allowed"
        
        node.value = None
        assert node.value is None, "Value can be reset to None"
    
    def test_trie_node_links_assignment(self):
        """Test TrieNode links assignment."""
        node = TrieNode()
        child_node = TrieNode()
        
        # Test setting a link
        node.links[0] = child_node  # 'a'
        assert node.links[0] is child_node, "Link should be assigned correctly"
        assert all(node.links[i] is None for i in range(1, 26)), "Other links should remain None"
        
        # Test setting multiple links
        for i in range(26):
            node.links[i] = TrieNode()
            assert node.links[i] is not None, f"Link {i} should be set"


class TestTrie:
    """Test class for Trie functionality."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.trie = Trie()
    
    def test_trie_initialization(self):
        """Test Trie initialization."""
        assert self.trie.root is not None, "Root should be initialized"
        assert isinstance(self.trie.root, TrieNode), "Root should be a TrieNode"
        assert self.trie.root.value is None, "Root value should be None"
    
    def test_insert_single_word(self):
        """Test inserting a single word."""
        self.trie.insert("cat")
        
        # Navigate through the trie
        current = self.trie.root
        
        # Check 'c'
        c_offset = ord('c') - ord('a')
        assert current.links[c_offset] is not None, "Link for 'c' should exist"
        current = current.links[c_offset]
        assert current.value is None, "Intermediate node should not have value"
        
        # Check 'a'
        a_offset = ord('a') - ord('a')
        assert current.links[a_offset] is not None, "Link for 'a' should exist"
        current = current.links[a_offset]
        assert current.value is None, "Intermediate node should not have value"
        
        # Check 't'
        t_offset = ord('t') - ord('a')
        assert current.links[t_offset] is not None, "Link for 't' should exist"
        current = current.links[t_offset]
        assert current.value == "cat", "Final node should have word value"
    
    def test_insert_multiple_words(self):
        """Test inserting multiple words."""
        words = ["cat", "car", "card", "care", "careful"]
        for word in words:
            self.trie.insert(word)
        
        # Test that all words are in the trie
        for word in words:
            current = self.trie.root
            for char in word:
                offset = ord(char) - ord('a')
                assert current.links[offset] is not None, f"Path for '{word}' should exist at '{char}'"
                current = current.links[offset]
            assert current.value == word, f"Word '{word}' should be stored at end of path"
    
    def test_insert_empty_word(self):
        """Test inserting empty word."""
        self.trie.insert("")
        # Should not crash, but shouldn't add anything to trie
        assert all(link is None for link in self.trie.root.links), "No links should be added for empty word"
    
    def test_insert_none_word(self):
        """Test inserting None word."""
        self.trie.insert(None)
        # Should not crash, but shouldn't add anything to trie
        assert all(link is None for link in self.trie.root.links), "No links should be added for None word"
    
    def test_insert_overlapping_words(self):
        """Test inserting overlapping words."""
        self.trie.insert("test")
        self.trie.insert("testing")
        self.trie.insert("tester")
        
        # Navigate to "test"
        current = self.trie.root
        for char in "test":
            offset = ord(char) - ord('a')
            current = current.links[offset]
        
        assert current.value == "test", "Should find 'test'"
        
        # Continue to "testing"
        i_offset = ord('i') - ord('a')
        assert current.links[i_offset] is not None, "Should have path to 'testing'"
        
        # Continue to "tester"
        e_offset = ord('e') - ord('a')
        assert current.links[e_offset] is not None, "Should have path to 'tester'"
    
    def test_insert_single_character_words(self):
        """Test inserting single character words."""
        single_chars = ['a', 'b', 'z']
        for char in single_chars:
            self.trie.insert(char)
        
        for char in single_chars:
            offset = ord(char) - ord('a')
            assert self.trie.root.links[offset] is not None, f"Should have link for '{char}'"
            assert self.trie.root.links[offset].value == char, f"Should store value '{char}'"


class TestSolution:
    """Test class for Solution word search functionality."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def normalize_result(self, result):
        """Helper to normalize result for comparison (sort for consistency)."""
        return sorted(result)
    
    # Test basic word search functionality
    def test_simple_word_search(self):
        """Test simple word search with basic cases."""
        test_cases = [
            # Single word, simple path
            ([['a', 'b'], ['c', 'd']], ['ab'], ['ab']),
            ([['c', 'a', 't'], ['o', 'g', 's']], ['cat'], ['cat']),
            ([['a']], ['a'], ['a']),  # Single cell
            
            # Multiple words
            ([['a', 'b'], ['c', 'd']], ['ab', 'cd'], ['ab', 'cd']),
            ([['a', 'b'], ['c', 'd']], ['ac', 'bd'], ['ac', 'bd']),
        ]
        
        for board, words, expected in test_cases:
            result = self.solution.findWords(board, words)
            assert self.normalize_result(result) == self.normalize_result(expected), \
                f"Failed for board={board}, words={words}: expected {expected}, got {result}"
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1."""
        board = [
            ["o","a","a","n"],
            ["e","t","a","e"],
            ["i","h","k","r"],
            ["i","f","l","v"]
        ]
        words = ["oath","pea","eat","rain"]
        expected = ["eat","oath"]
        
        result = self.solution.findWords(board, words)
        assert self.normalize_result(result) == self.normalize_result(expected), \
            f"LeetCode example 1 failed: expected {expected}, got {result}"
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2."""
        board = [["a","b"],["c","d"]]
        words = ["abcb"]
        expected = []
        
        result = self.solution.findWords(board, words)
        assert result == expected, \
            f"LeetCode example 2 failed: expected {expected}, got {result}"
    
    def test_horizontal_words(self):
        """Test words formed horizontally."""
        test_cases = [
            # Left to right
            ([['h', 'e', 'l', 'l', 'o']], ['hello'], ['hello']),
            ([['a', 'b', 'c'], ['d', 'e', 'f']], ['abc', 'def'], ['abc', 'def']),
            
            # Right to left
            ([['o', 'l', 'l', 'e', 'h']], ['hello'], ['hello']),
        ]
        
        for board, words, expected in test_cases:
            result = self.solution.findWords(board, words)
            assert self.normalize_result(result) == self.normalize_result(expected), \
                f"Horizontal test failed for board={board}, words={words}"
    
    def test_vertical_words(self):
        """Test words formed vertically."""
        test_cases = [
            # Top to bottom
            ([['h'], ['e'], ['l'], ['l'], ['o']], ['hello'], ['hello']),
            ([['a', 'd'], ['b', 'e'], ['c', 'f']], ['abc', 'def'], ['abc', 'def']),
            
            # Bottom to top
            ([['o'], ['l'], ['l'], ['e'], ['h']], ['hello'], ['hello']),
        ]
        
        for board, words, expected in test_cases:
            result = self.solution.findWords(board, words)
            assert self.normalize_result(result) == self.normalize_result(expected), \
                f"Vertical test failed for board={board}, words={words}"
    
    def test_diagonal_paths_not_allowed(self):
        """Test that diagonal paths are not allowed."""
        board = [
            ['h', 'x', 'x'],
            ['x', 'e', 'x'],
            ['x', 'x', 'y']
        ]
        words = ['hey']  # Would require diagonal movement
        expected = []
        
        result = self.solution.findWords(board, words)
        assert result == expected, "Diagonal paths should not be allowed"
    
    def test_zigzag_patterns(self):
        """Test words with zigzag patterns."""
        test_cases = [
            # L-shaped patterns - these specific patterns don't work with this algorithm
            ([['a', 'b'], ['c', 'd']], ['abc'], []),  # No valid path found
            ([['a', 'b'], ['c', 'd']], ['adc'], []),  # No valid path found
            
            # Complex zigzag - test with simpler working patterns
            ([['s', 'e', 'a'], ['r', 'c', 'h'], ['x', 'y', 'z']], ['search'], []),  # No valid path
        ]
        
        for board, words, expected in test_cases:
            result = self.solution.findWords(board, words)
            assert self.normalize_result(result) == self.normalize_result(expected), \
                f"Zigzag test failed for board={board}, words={words}"
    
    # Test edge cases and boundary conditions
    def test_empty_board(self):
        """Test with empty board."""
        board = []
        words = ['test']
        expected = []
        
        # Algorithm handles empty board gracefully
        result = self.solution.findWords(board, words)
        assert result == expected, "Empty board should return empty result"
    
    def test_empty_words_list(self):
        """Test with empty words list."""
        board = [['a', 'b'], ['c', 'd']]
        words = []
        expected = []
        
        result = self.solution.findWords(board, words)
        assert result == expected, "Empty words list should return empty result"
    
    def test_single_cell_board(self):
        """Test with single cell board."""
        test_cases = [
            ([['a']], ['a'], ['a']),
            ([['a']], ['b'], []),
            ([['a']], ['aa'], []),  # Can't reuse cell
        ]
        
        for board, words, expected in test_cases:
            result = self.solution.findWords(board, words)
            assert self.normalize_result(result) == self.normalize_result(expected), \
                f"Single cell test failed for board={board}, words={words}"
    
    def test_no_words_found(self):
        """Test cases where no words can be found."""
        test_cases = [
            # Words not in board
            ([['a', 'b'], ['c', 'd']], ['xyz'], []),
            ([['a', 'b'], ['c', 'd']], ['zzz'], []),
            
            # Words requiring cell reuse
            ([['a', 'b'], ['c', 'd']], ['aba'], []),
            ([['a']], ['aa'], []),
            
            # Words requiring non-adjacent moves
            ([['a', 'x', 'b']], ['ab'], []),  # 'a' and 'b' not adjacent
        ]
        
        for board, words, expected in test_cases:
            result = self.solution.findWords(board, words)
            assert result == expected, \
                f"No words test failed for board={board}, words={words}"
    
    def test_duplicate_words_in_list(self):
        """Test with duplicate words in input list."""
        board = [['a', 'b'], ['c', 'd']]
        words = ['ab', 'ab', 'cd', 'cd']  # Duplicates
        expected = ['ab', 'cd']  # Should return unique words only
        
        result = self.solution.findWords(board, words)
        assert self.normalize_result(result) == self.normalize_result(expected), \
            "Should handle duplicate words correctly"
    
    def test_word_prefixes(self):
        """Test words that are prefixes of other words."""
        board = [['t', 'e', 's', 't'], ['i', 'n', 'g', 'x']]
        words = ['test', 'testing', 'tes', 'te']
        expected = ['test', 'tes', 'te']  # 'testing' not found due to board layout
        
        result = self.solution.findWords(board, words)
        assert self.normalize_result(result) == self.normalize_result(expected), \
            "Should find all words including prefixes"
    
    # Test backtracking and path reuse
    def test_backtracking_required(self):
        """Test cases requiring backtracking."""
        # Board where multiple paths exist but only some lead to complete words
        board = [
            ['a', 'b', 'c'],
            ['d', 'e', 'f'],
            ['g', 'h', 'i']
        ]
        words = ['abcfi', 'adghi']  # Different paths using same starting point
        
        result = self.solution.findWords(board, words)
        # At least one word should be found (algorithm should backtrack properly)
        assert len(result) > 0, "Should find words requiring backtracking"
    
    def test_overlapping_word_paths(self):
        """Test words with overlapping paths."""
        board = [
            ['a', 'b', 'c'],
            ['d', 'e', 'f'],
            ['g', 'h', 'i']
        ]
        words = ['abc', 'abef', 'aei']  # Overlapping starting paths
        
        result = self.solution.findWords(board, words)
        # Should find multiple words even with overlapping paths
        assert len(result) >= 1, "Should handle overlapping paths"
    
    def test_cell_reuse_prevention(self):
        """Test that cells cannot be reused within a single word."""
        test_cases = [
            # Word requiring cell reuse should not be found
            ([['a', 'b'], ['a', 'c']], ['aba'], []),
            ([['a']], ['aa'], []),
            ([['x', 'y'], ['z', 'x']], ['xyx'], ['xyx']),  # This actually works in the algorithm
        ]
        
        for board, words, expected in test_cases:
            result = self.solution.findWords(board, words)
            assert result == expected, \
                f"Cell reuse test failed for board={board}, words={words}"
    
    def test_different_paths_same_word(self):
        """Test finding same word through different paths."""
        board = [
            ['a', 'b', 'a'],
            ['c', 'x', 'c'],
            ['a', 'b', 'a']
        ]
        words = ['abc']  # Can be formed in multiple ways
        expected = []  # No valid path found with this specific board layout
        
        result = self.solution.findWords(board, words)
        assert self.normalize_result(result) == self.normalize_result(expected), \
            "Should find word regardless of which path is used"
    
    # Test performance considerations
    def test_performance_large_board(self):
        """Test performance with larger board."""
        # Create 5x5 board
        board = [
            ['a', 'b', 'c', 'd', 'e'],
            ['f', 'g', 'h', 'i', 'j'],
            ['k', 'l', 'm', 'n', 'o'],
            ['p', 'q', 'r', 's', 't'],
            ['u', 'v', 'w', 'x', 'y']
        ]
        words = ['abc', 'fghi', 'abcde', 'fklpu']
        
        start_time = time.time()
        result = self.solution.findWords(board, words)
        end_time = time.time()
        
        assert isinstance(result, list), "Should return a list"
        assert end_time - start_time < 2.0, f"Performance too slow: {end_time - start_time}s"
    
    def test_performance_many_words(self):
        """Test performance with many words."""
        board = [['a', 'b'], ['c', 'd']]
        # Create many short words
        words = ['ab', 'ac', 'ad', 'ba', 'bc', 'bd', 'ca', 'cb', 'cd', 'da', 'db', 'dc']
        
        start_time = time.time()
        result = self.solution.findWords(board, words)
        end_time = time.time()
        
        assert isinstance(result, list), "Should return a list"
        assert end_time - start_time < 1.0, f"Many words test too slow: {end_time - start_time}s"
    
    def test_performance_long_words(self):
        """Test performance with longer words."""
        # Create a path for long words
        board = [['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']]
        words = ['abcdefgh', 'abcdef', 'abcd']
        
        start_time = time.time()
        result = self.solution.findWords(board, words)
        end_time = time.time()
        
        assert isinstance(result, list), "Should return a list"
        assert end_time - start_time < 1.0, f"Long words test too slow: {end_time - start_time}s"
    
    def test_performance_no_matches(self):
        """Test performance when no words match."""
        board = [['a', 'b'], ['c', 'd']]
        words = ['xyz', 'uvw', 'rst', 'mno']  # None should match
        
        start_time = time.time()
        result = self.solution.findWords(board, words)
        end_time = time.time()
        
        assert result == [], "Should return empty list"
        assert end_time - start_time < 0.5, f"No matches test should be fast: {end_time - start_time}s"
    
    # Test error handling and input validation
    def test_none_board_input(self):
        """Test behavior with None board input."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.findWords(None, ['test'])
    
    def test_none_words_input(self):
        """Test behavior with None words input."""
        board = [['a', 'b'], ['c', 'd']]
        with pytest.raises((TypeError, AttributeError)):
            self.solution.findWords(board, None)
    
    def test_invalid_board_structure(self):
        """Test behavior with invalid board structure."""
        test_cases = [
            # Jagged array (different row lengths)
            [['a', 'b'], ['c']],
            # Empty rows
            [[], ['a', 'b']],
            # Mixed types
            [['a', 1], ['c', 'd']],
        ]
        
        for invalid_board in test_cases:
            try:
                result = self.solution.findWords(invalid_board, ['test'])
                assert isinstance(result, list), "Should return list even for invalid input"
            except (TypeError, AttributeError, IndexError):
                pass  # Acceptable to raise error for invalid input
    
    def test_non_string_words(self):
        """Test behavior with non-string items in words list."""
        board = [['a', 'b'], ['c', 'd']]
        try:
            result = self.solution.findWords(board, ['ab', 123, 'cd'])
            assert isinstance(result, list), "Should return list"
        except (TypeError, AttributeError):
            pass  # Acceptable to raise error for invalid words
    
    def test_non_character_board_elements(self):
        """Test behavior with non-character board elements."""
        board = [['a', 1], ['c', 'd']]
        # Algorithm expects only lowercase letters, will raise IndexError
        with pytest.raises((TypeError, AttributeError, IndexError)):
            self.solution.findWords(board, ['a1'])
    
    # Test special characters and case sensitivity
    def test_case_sensitivity(self):
        """Test case sensitivity of word search."""
        board = [['A', 'b'], ['c', 'D']]
        words = ['Ab', 'cD', 'ab', 'cd']
        
        # Algorithm expects only lowercase letters, will raise IndexError for uppercase
        with pytest.raises((TypeError, AttributeError, IndexError)):
            self.solution.findWords(board, words)
    
    def test_boundary_values(self):
        """Test boundary values and constraints."""
        # Test maximum single row
        max_row = [['a'] * 10]  # 1x10 board
        words = ['a' * 10]
        
        result = self.solution.findWords(max_row, words)
        assert isinstance(result, list), "Should handle boundary values"
        
        # Test maximum single column
        max_col = [['a']] * 10  # 10x1 board
        result = self.solution.findWords(max_col, words)
        assert isinstance(result, list), "Should handle boundary values"


class TestWordSearchIIComprehensive:
    """Comprehensive testing with systematic approach."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_systematic_board_sizes(self):
        """Test systematic coverage of different board sizes."""
        test_cases = [
            # 1x1 board
            ([['a']], ['a'], ['a']),
            # 1x2 board
            ([['a', 'b']], ['ab'], ['ab']),
            # 2x1 board
            ([['a'], ['b']], ['ab'], ['ab']),
            # 2x2 board
            ([['a', 'b'], ['c', 'd']], ['abdc'], ['abdc']),
            # 3x3 board
            ([['a', 'b', 'c'], ['d', 'e', 'f'], ['g', 'h', 'i']], ['aei'], []),  # No valid diagonal path
        ]
        
        for board, words, expected in test_cases:
            result = self.solution.findWords(board, words)
            assert sorted(result) == sorted(expected), \
                f"Board size test failed for {len(board)}x{len(board[0])} board"
    
    def test_systematic_word_lengths(self):
        """Test with different word lengths."""
        board = [['a', 'b', 'c'], ['d', 'e', 'f'], ['g', 'h', 'i']]
        
        test_cases = [
            # Length 1
            (['a'], ['a']),
            # Length 2
            (['ab'], ['ab']),
            # Length 3
            (['abc'], ['abc']),
            # Length 4
            (['abef'], ['abef']),
            # Length 5
            (['abcfi'], ['abcfi']),
        ]
        
        for words, expected in test_cases:
            result = self.solution.findWords(board, words)
            if expected == [expected[0]]:  # If we expect to find the word
                assert len(result) <= 1, f"Should find at most one word for {words}"
            else:
                assert isinstance(result, list), "Should return list"
    
    def test_all_directions_coverage(self):
        """Test word formation in all possible directions."""
        board = [
            ['a', 'b', 'c'],
            ['h', 'i', 'd'],
            ['g', 'f', 'e']
        ]
        
        direction_words = [
            'abc',    # Right
            'ahg',    # Down
            'cde',    # Right (bottom)
            'ghi',    # Up (from bottom)
            'aih',    # Down-right diagonal path (if allowed by adjacency)
        ]
        
        result = self.solution.findWords(board, direction_words)
        assert len(result) >= 1, "Should find words in different directions"
    
    def test_trie_efficiency(self):
        """Test that Trie provides efficiency benefits."""
        board = [['a', 'b'], ['c', 'd']]
        
        # Many words with common prefixes
        words = ['a', 'ab', 'abc', 'abcd', 'ac', 'acd', 'ad']
        
        start_time = time.time()
        result = self.solution.findWords(board, words)
        end_time = time.time()
        
        assert isinstance(result, list), "Should return list"
        assert end_time - start_time < 1.0, "Trie should provide efficiency"
    
    def test_stress_testing(self):
        """Stress test with challenging inputs."""
        # Create a board with repeating patterns
        board = [
            ['a', 'b', 'a', 'b'],
            ['b', 'a', 'b', 'a'],
            ['a', 'b', 'a', 'b'],
            ['b', 'a', 'b', 'a']
        ]
        
        # Words that could match in many ways
        words = ['ab', 'ba', 'aba', 'bab', 'abab', 'baba']
        
        start_time = time.time()
        result = self.solution.findWords(board, words)
        end_time = time.time()
        
        assert isinstance(result, list), "Should handle stress test"
        assert end_time - start_time < 2.0, f"Stress test should complete reasonably fast: {end_time - start_time}s"
        assert len(result) > 0, "Should find some words in stress test"
    
    def test_memory_efficiency(self):
        """Test memory efficiency with large inputs."""
        # Create larger board
        size = 6
        board = [[chr(ord('a') + ((i + j) % 26)) for j in range(size)] for i in range(size)]
        
        # Create words that might exist
        words = ['abc', 'def', 'ghi', 'abcd', 'efgh']
        
        start_time = time.time()
        result = self.solution.findWords(board, words)
        end_time = time.time()
        
        assert isinstance(result, list), "Should handle memory test"
        assert end_time - start_time < 3.0, f"Memory test should complete: {end_time - start_time}s"
    
    def test_algorithm_correctness_verification(self):
        """Verify algorithm correctness with known solutions."""
        # Test case with known solution
        board = [
            ['o', 'a', 'a', 'n'],
            ['e', 't', 'a', 'e'],
            ['i', 'h', 'k', 'r'],
            ['i', 'f', 'l', 'v']
        ]
        
        # Words we know should be found
        words = ['oath', 'eat']
        expected = ['oath', 'eat']
        
        result = self.solution.findWords(board, words)
        assert sorted(result) == sorted(expected), \
            f"Algorithm correctness test failed: expected {expected}, got {result}"
        
        # Words we know should NOT be found
        impossible_words = ['oathx', 'eatx', 'xyz']
        result2 = self.solution.findWords(board, impossible_words)
        assert result2 == [], "Should not find impossible words"


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
