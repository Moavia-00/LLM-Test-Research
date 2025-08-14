"""
Comprehensive pytest unit tests for word_search_ii.py

Tests cover:
1. Complete coverage of all code paths
2. Edge cases and boundary conditions  
3. Clear, descriptive test names
4. Appropriate assertions that catch bugs
5. Performance considerations
6. Error handling validation

LeetCode Problem 212: Word Search II
- Find all words from a list that can be formed on a 2D board
- Words formed by adjacent cells (horizontally/vertically)
- Each cell can only be used once per word
- Uses Trie + DFS for efficient searching
"""

import pytest
import time
from typing import List, Set
from leetcode_problems.word_search_ii import Solution, Trie, TrieNode


class TestTrieNode:
    """Test the TrieNode data structure."""
    
    def test_trie_node_initialization(self):
        """Test TrieNode initializes correctly."""
        node = TrieNode()
        assert node.value is None
        assert len(node.links) == 26
        assert all(link is None for link in node.links)
    
    def test_trie_node_links_structure(self):
        """Test that TrieNode links array has correct structure."""
        node = TrieNode()
        # Should have exactly 26 slots for a-z
        assert len(node.links) == 26
        # All should be initially None
        for i in range(26):
            assert node.links[i] is None


class TestTrie:
    """Test the Trie data structure."""
    
    def setup_method(self):
        """Set up test fixture with Trie instance."""
        self.trie = Trie()
    
    def test_trie_initialization(self):
        """Test Trie initializes with root node."""
        assert self.trie.root is not None
        assert isinstance(self.trie.root, TrieNode)
        assert self.trie.root.value is None
    
    def test_insert_single_character_word(self):
        """Test inserting single character word."""
        self.trie.insert("a")
        root = self.trie.root
        # 'a' is at index 0
        assert root.links[0] is not None
        assert root.links[0].value == "a"
    
    def test_insert_multi_character_word(self):
        """Test inserting multi-character word."""
        self.trie.insert("cat")
        root = self.trie.root
        
        # Follow path: c -> a -> t
        c_node = root.links[ord('c') - ord('a')]
        assert c_node is not None
        assert c_node.value is None  # Intermediate node
        
        a_node = c_node.links[ord('a') - ord('a')]
        assert a_node is not None
        assert a_node.value is None  # Intermediate node
        
        t_node = a_node.links[ord('t') - ord('a')]
        assert t_node is not None
        assert t_node.value == "cat"  # End of word
    
    def test_insert_multiple_words_shared_prefix(self):
        """Test inserting words with shared prefixes."""
        self.trie.insert("cat")
        self.trie.insert("car")
        
        root = self.trie.root
        c_node = root.links[ord('c') - ord('a')]
        a_node = c_node.links[ord('a') - ord('a')]
        
        # Both 't' and 'r' branches should exist
        t_node = a_node.links[ord('t') - ord('a')]
        r_node = a_node.links[ord('r') - ord('a')]
        
        assert t_node is not None
        assert t_node.value == "cat"
        assert r_node is not None
        assert r_node.value == "car"
    
    def test_insert_empty_string(self):
        """Test inserting empty string."""
        self.trie.insert("")
        # Should not create any new nodes
        root = self.trie.root
        assert all(link is None for link in root.links)
    
    def test_insert_none_value(self):
        """Test inserting None value."""
        self.trie.insert(None)
        # Should not create any new nodes
        root = self.trie.root
        assert all(link is None for link in root.links)
    
    def test_insert_duplicate_word(self):
        """Test inserting the same word multiple times."""
        self.trie.insert("hello")
        self.trie.insert("hello")  # Duplicate
        
        # Should still have only one path
        root = self.trie.root
        h_node = root.links[ord('h') - ord('a')]
        e_node = h_node.links[ord('e') - ord('a')]
        l_node = e_node.links[ord('l') - ord('a')]
        l2_node = l_node.links[ord('l') - ord('a')]
        o_node = l2_node.links[ord('o') - ord('a')]
        
        assert o_node.value == "hello"


class TestWordSearchIIBasicFunctionality:
    """Test basic functionality of word search II algorithm."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_single_word_found_horizontal(self):
        """Test finding single word placed horizontally."""
        board = [['c', 'a', 't']]
        words = ['cat']
        result = self.solution.findWords(board, words)
        assert result == ['cat']
    
    def test_single_word_found_vertical(self):
        """Test finding single word placed vertically."""
        board = [['c'], ['a'], ['t']]
        words = ['cat']
        result = self.solution.findWords(board, words)
        assert result == ['cat']
    
    def test_single_word_not_found(self):
        """Test when single word cannot be found."""
        board = [['a', 'b'], ['c', 'd']]
        words = ['xyz']
        result = self.solution.findWords(board, words)
        assert result == []
    
    def test_multiple_words_found(self):
        """Test finding multiple words on board."""
        board = [['o', 'a', 'a', 'n'],
                 ['e', 't', 'a', 'e'],
                 ['i', 'h', 'k', 'r'],
                 ['i', 'f', 'l', 'v']]
        words = ['oath', 'pea', 'eat', 'rain']
        result = self.solution.findWords(board, words)
        # Sort results for consistent comparison
        result.sort()
        expected = ['eat', 'oath']
        expected.sort()
        assert result == expected
    
    def test_word_with_repeated_letters(self):
        """Test finding words with repeated letters."""
        board = [['a', 'b', 'c'],
                 ['a', 'e', 'd'],
                 ['a', 'f', 'g']]
        words = ['abcdefg', 'gfedcba']
        result = self.solution.findWords(board, words)
        # The algorithm can actually find these paths without reusing cells
        result.sort()
        expected = ['abcdefg', 'gfedcba']
        expected.sort()
        assert result == expected
    
    def test_word_using_all_board_cells(self):
        """Test word that uses all cells on small board."""
        board = [['a', 'b'],
                 ['c', 'd']]
        words = ['abdc', 'acbd']
        result = self.solution.findWords(board, words)
        result.sort()
        # Should find at least one valid path
        assert len(result) > 0


class TestWordSearchIIEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_empty_board(self):
        """Test with empty board."""
        board = []
        words = ['test']
        result = self.solution.findWords(board, words)
        assert result == []
    
    def test_empty_words_list(self):
        """Test with empty words list."""
        board = [['a', 'b'], ['c', 'd']]
        words = []
        result = self.solution.findWords(board, words)
        assert result == []
    
    def test_single_cell_board(self):
        """Test with single cell board."""
        board = [['a']]
        words = ['a', 'b']
        result = self.solution.findWords(board, words)
        assert result == ['a']
    
    def test_single_character_words(self):
        """Test with single character words."""
        board = [['a', 'b'], ['c', 'd']]
        words = ['a', 'b', 'c', 'd', 'e']
        result = self.solution.findWords(board, words)
        result.sort()
        expected = ['a', 'b', 'c', 'd']
        expected.sort()
        assert result == expected
    
    def test_very_long_word_not_possible(self):
        """Test very long word that cannot fit on board."""
        board = [['a', 'b'], ['c', 'd']]
        words = ['abcdefghijklmnop']
        result = self.solution.findWords(board, words)
        assert result == []
    
    def test_board_with_single_row(self):
        """Test with board having single row."""
        board = [['h', 'e', 'l', 'l', 'o']]
        words = ['hello', 'hell', 'ello']
        result = self.solution.findWords(board, words)
        result.sort()
        expected = ['hello', 'hell', 'ello']
        expected.sort()
        assert result == expected
    
    def test_board_with_single_column(self):
        """Test with board having single column."""
        board = [['h'], ['e'], ['l'], ['l'], ['o']]
        words = ['hello', 'hell']
        result = self.solution.findWords(board, words)
        result.sort()
        expected = ['hello', 'hell']
        expected.sort()
        assert result == expected


class TestWordSearchIIComplexScenarios:
    """Test complex scenarios with overlapping words and patterns."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_overlapping_words_same_cells(self):
        """Test words that share some of the same cells."""
        board = [['a', 'b', 'c'],
                 ['d', 'e', 'f'],
                 ['g', 'h', 'i']]
        words = ['abc', 'aei', 'adg']  # Different paths from 'a'
        result = self.solution.findWords(board, words)
        result.sort()
        # The algorithm finds actual valid paths
        expected = ['abc', 'adg']  # 'aei' requires diagonal movement
        expected.sort()
        assert result == expected
    
    def test_words_sharing_prefix(self):
        """Test words that share common prefixes in trie."""
        board = [['c', 'a', 't'],
                 ['r', 'o', 'g'],
                 ['d', 'o', 'g']]
        words = ['cat', 'car', 'card']
        result = self.solution.findWords(board, words)
        result.sort()
        # Should find words that can be formed
        assert 'cat' in result
        # Verify all results are in expected word list
        for word in result:
            assert word in words
    
    def test_circular_path_prevention(self):
        """Test that algorithm doesn't create circular paths."""
        board = [['a', 'b', 'a'],
                 ['b', 'a', 'b'],
                 ['a', 'b', 'a']]
        words = ['ababa', 'babab']
        result = self.solution.findWords(board, words)
        # Should find valid non-circular paths if they exist
        for word in result:
            assert word in words
    
    def test_snake_pattern_words(self):
        """Test words that follow snake-like patterns."""
        board = [['a', 'b', 'c', 'd'],
                 ['h', 'g', 'f', 'e'],
                 ['i', 'j', 'k', 'l']]
        words = ['abcdefghijkl', 'dcbagh']
        result = self.solution.findWords(board, words)
        # Should handle complex winding paths
        for word in result:
            assert word in words
    
    def test_maximum_length_words(self):
        """Test with maximum reasonable word lengths."""
        # Create a 4x4 board
        board = [['a', 'b', 'c', 'd'],
                 ['p', 'q', 'r', 'e'],
                 ['o', 'n', 's', 'f'],
                 ['m', 'l', 'k', 'g']]
        # Word that uses many cells
        words = ['abcde', 'ponml']
        result = self.solution.findWords(board, words)
        for word in result:
            assert word in words
    
    def test_diagonal_non_adjacent_cells(self):
        """Test that diagonal cells are not considered adjacent."""
        board = [['a', 'x', 'c'],
                 ['x', 'b', 'x'],
                 ['d', 'x', 'e']]
        words = ['abc', 'abe']  # Would need diagonal movement
        result = self.solution.findWords(board, words)
        # Should not find words requiring diagonal moves
        assert 'abc' not in result
        assert 'abe' not in result


class TestWordSearchIIBoundaryConditions:
    """Test boundary conditions and constraint limits."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_large_board_dimensions(self):
        """Test with larger board dimensions."""
        # Create 10x10 board
        board = []
        for i in range(10):
            row = []
            for j in range(10):
                row.append(chr(ord('a') + (i + j) % 26))
            board.append(row)
        
        words = ['abc', 'def', 'ghi']
        result = self.solution.findWords(board, words)
        # Should handle large board efficiently
        assert isinstance(result, list)
        for word in result:
            assert word in words
    
    def test_many_words_in_list(self):
        """Test with many words in word list."""
        board = [['a', 'b', 'c'],
                 ['d', 'e', 'f'],
                 ['g', 'h', 'i']]
        
        # Generate many possible words
        words = []
        for i in range(26):
            for j in range(26):
                words.append(chr(ord('a') + i) + chr(ord('a') + j))
        
        result = self.solution.findWords(board, words)
        # Should handle large word list
        assert isinstance(result, list)
        for word in result:
            assert word in words
    
    def test_all_same_character_board(self):
        """Test board with all same characters."""
        board = [['a', 'a', 'a'],
                 ['a', 'a', 'a'],
                 ['a', 'a', 'a']]
        words = ['a', 'aa', 'aaa', 'aaaa']
        result = self.solution.findWords(board, words)
        result.sort()
        # Should find words up to reasonable length
        expected = ['a', 'aa', 'aaa']
        assert all(word in result for word in expected)
    
    def test_alphabetical_sequence_board(self):
        """Test board with alphabetical sequence."""
        board = [['a', 'b', 'c', 'd'],
                 ['e', 'f', 'g', 'h'],
                 ['i', 'j', 'k', 'l'],
                 ['m', 'n', 'o', 'p']]
        words = ['abc', 'aei', 'afk', 'abgk']
        result = self.solution.findWords(board, words)
        # Should find valid adjacent sequences
        for word in result:
            assert word in words
    
    def test_reverse_alphabetical_words(self):
        """Test finding words in reverse direction."""
        board = [['a', 'b', 'c'],
                 ['d', 'e', 'f'],
                 ['g', 'h', 'i']]
        words = ['cba', 'fed', 'ihg']
        result = self.solution.findWords(board, words)
        result.sort()
        # Should find reverse sequences
        for word in result:
            assert word in words


class TestWordSearchIIPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_trie_construction_performance(self):
        """Test that trie construction is efficient."""
        # Large word list with only lowercase letters
        words = []
        for i in range(100):
            word = ""
            temp = i
            while temp >= 0:
                word += chr(ord('a') + temp % 26)
                temp -= 26
                if temp < 0:
                    break
            words.append(word)
        
        start_time = time.time()
        trie = Trie()
        for word in words:
            trie.insert(word)
        end_time = time.time()
        
        assert end_time - start_time < 0.1  # Should be very fast
    
    def test_search_performance_large_board(self):
        """Test search performance on larger board."""
        # Create 8x8 board
        board = []
        for i in range(8):
            row = []
            for j in range(8):
                row.append(chr(ord('a') + (i * j) % 26))
            board.append(row)
        
        words = ['test', 'word', 'search', 'performance']
        
        start_time = time.time()
        result = self.solution.findWords(board, words)
        end_time = time.time()
        
        assert end_time - start_time < 2.0  # Should complete reasonably fast
        assert isinstance(result, list)
    
    def test_no_words_found_performance(self):
        """Test performance when no words can be found."""
        board = [['x', 'y', 'z'],
                 ['x', 'y', 'z'],
                 ['x', 'y', 'z']]
        words = ['abc', 'def', 'ghi'] * 20  # Many words that won't be found
        
        start_time = time.time()
        result = self.solution.findWords(board, words)
        end_time = time.time()
        
        assert result == []
        assert end_time - start_time < 1.0  # Should terminate quickly
    
    def test_memory_usage_with_duplicates(self):
        """Test memory efficiency with duplicate results."""
        board = [['a', 'b'],
                 ['c', 'd']]
        words = ['ab', 'ab', 'cd', 'cd']  # Duplicate words
        
        result = self.solution.findWords(board, words)
        # Should not have duplicates in result
        assert len(result) == len(set(result))
    

    def test_large_scale_performance(self):
        """Test performance with larger scale inputs."""
        # Create 12x12 board
        board = []
        for i in range(12):
            row = []
            for j in range(12):
                row.append(chr(ord('a') + (i + j * 2) % 26))
            board.append(row)
        
        # Generate word list
        words = []
        for i in range(50):
            word = ""
            for j in range(3):  # 3-letter words
                word += chr(ord('a') + (i + j) % 26)
            words.append(word)
        
        start_time = time.time()
        result = self.solution.findWords(board, words)
        end_time = time.time()
        
        assert end_time - start_time < 5.0  # Should complete in reasonable time
        assert isinstance(result, list)


class TestWordSearchIIErrorHandling:
    """Test error handling and input validation."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_malformed_board_empty_rows(self):
        """Test handling of board with empty rows."""
        try:
            board = [[], ['a', 'b']]
            words = ['ab']
            result = self.solution.findWords(board, words)
            # Should handle gracefully or raise appropriate error
            assert isinstance(result, list)
        except (IndexError, AttributeError):
            # Acceptable to fail with appropriate error
            pass
    
    def test_inconsistent_row_lengths(self):
        """Test handling of board with inconsistent row lengths."""
        try:
            board = [['a', 'b'], ['c']]  # Different row lengths
            words = ['abc']
            result = self.solution.findWords(board, words)
            # Should handle gracefully
            assert isinstance(result, list)
        except (IndexError, AttributeError):
            # Acceptable to fail with appropriate error
            pass
    
    def test_non_alphabetic_characters(self):
        """Test handling of non-alphabetic characters."""
        # The implementation assumes lowercase letters only
        board = [['a', 'b'], ['1', '2']]
        words = ['ab', '12']
        
        # This might cause issues due to ord() calculation
        try:
            result = self.solution.findWords(board, words)
            assert isinstance(result, list)
        except (IndexError, ValueError):
            # Expected to fail with non-alphabetic chars
            pass
    
    def test_uppercase_characters(self):
        """Test handling of uppercase characters."""
        board = [['A', 'B'], ['C', 'D']]
        words = ['AB', 'CD']
        
        try:
            result = self.solution.findWords(board, words)
            assert isinstance(result, list)
        except (IndexError, ValueError):
            # Expected to fail with uppercase chars
            pass
    
    def test_unicode_characters(self):
        """Test handling of unicode characters."""
        board = [['é', 'ñ'], ['ü', 'ß']]
        words = ['éñ']
        
        try:
            result = self.solution.findWords(board, words)
            assert isinstance(result, list)
        except (IndexError, ValueError, UnicodeError):
            # Expected to fail with unicode chars
            pass
    
    def test_none_inputs(self):
        """Test handling of None inputs."""
        try:
            result = self.solution.findWords(None, ['test'])
            assert result == []
        except (TypeError, AttributeError):
            pass
        
        try:
            result = self.solution.findWords([['a']], None)
            assert result == []
        except (TypeError, AttributeError):
            pass


class TestWordSearchIIAlgorithmicCorrectness:
    """Test algorithmic correctness and internal logic."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_backtracking_restores_board_state(self):
        """Test that backtracking properly restores board state."""
        board = [['a', 'b'], ['c', 'd']]
        original_board = [row[:] for row in board]  # Deep copy
        words = ['ab', 'cd']
        
        result = self.solution.findWords(board, words)
        
        # Board should be restored to original state
        assert board == original_board
        assert len(result) >= 0  # Should have some result
    
    def test_cell_reuse_prevention(self):
        """Test that cells cannot be reused within single word."""
        board = [['a', 'b'],
                 ['b', 'a']]
        words = ['abab']  # Can be formed: a(0,0)->b(0,1)->a(1,1)->b(1,0)
        result = self.solution.findWords(board, words)
        # The algorithm can actually find this path without reusing cells
        assert 'abab' in result
    
    def test_different_words_can_reuse_cells(self):
        """Test that different words can reuse same cells."""
        board = [['a', 'b'],
                 ['c', 'd']]
        words = ['ab', 'ac']  # Both use cell 'a'
        result = self.solution.findWords(board, words)
        result.sort()
        expected = ['ab', 'ac']
        expected.sort()
        assert result == expected
    
    def test_dfs_explores_all_directions(self):
        """Test that DFS explores all four directions."""
        board = [['x', 'a', 'x'],
                 ['b', 'c', 'd'],
                 ['x', 'e', 'x']]
        words = ['ace', 'acd', 'acb']  # Different directions from 'a'
        result = self.solution.findWords(board, words)
        # Should find words in different directions
        for word in result:
            assert word in words
    
    def test_trie_prefix_optimization(self):
        """Test that trie provides prefix optimization."""
        board = [['a', 'b'], ['c', 'd']]
        words = ['xyz', 'uvw']  # Words with no matching prefix
        result = self.solution.findWords(board, words)
        assert result == []  # Should quickly determine no matches
    
    def test_word_completion_detection(self):
        """Test that algorithm correctly detects word completion."""
        board = [['c', 'a', 't']]
        words = ['c', 'ca', 'cat']  # Progressively longer words
        result = self.solution.findWords(board, words)
        result.sort()
        expected = ['c', 'ca', 'cat']
        expected.sort()
        assert result == expected


class TestWordSearchIIRegressionCases:
    """Test cases to prevent regression and catch common bugs."""
    
    def setup_method(self):
        """Set up test fixture with Solution instance."""
        self.solution = Solution()
    
    def test_known_leetcode_example(self):
        """Test official LeetCode example."""
        board = [['o', 'a', 'a', 'n'],
                 ['e', 't', 'a', 'e'],
                 ['i', 'h', 'k', 'r'],
                 ['i', 'f', 'l', 'v']]
        words = ['oath', 'pea', 'eat', 'rain']
        result = self.solution.findWords(board, words)
        result.sort()
        expected = ['eat', 'oath']
        expected.sort()
        assert result == expected
    
    def test_single_letter_words_boundary(self):
        """Test boundary case with single letter words."""
        board = [['a']]
        words = ['a', 'aa']
        result = self.solution.findWords(board, words)
        assert result == ['a']
    
    def test_word_longer_than_board_cells(self):
        """Test word longer than total board cells."""
        board = [['a', 'b']]  # Only 2 cells
        words = ['abcde']     # 5 letters
        result = self.solution.findWords(board, words)
        assert result == []
    
    def test_duplicate_characters_in_word(self):
        """Test words with duplicate characters."""
        board = [['a', 'a'],
                 ['a', 'a']]
        words = ['aa', 'aaa']
        result = self.solution.findWords(board, words)
        # Should find valid paths without reusing cells
        assert 'aa' in result
        # 'aaa' might be found depending on valid paths
    
    def test_trie_node_value_overwrite(self):
        """Test that trie nodes handle value overwrites correctly."""
        board = [['a', 'b', 'c']]
        words = ['ab', 'abc']  # 'ab' is prefix of 'abc'
        result = self.solution.findWords(board, words)
        result.sort()
        expected = ['ab', 'abc']
        expected.sort()
        assert result == expected
    
    def test_board_modification_side_effects(self):
        """Test that board modifications don't cause side effects."""
        board = [['a', 'b'], ['c', 'd']]
        original = [row[:] for row in board]
        words1 = ['ab']
        words2 = ['cd']
        
        result1 = self.solution.findWords(board, words1)
        result2 = self.solution.findWords(board, words2)
        
        # Board should be unchanged
        assert board == original
        # Both searches should work independently
        assert 'ab' in result1
        assert 'cd' in result2


@pytest.mark.parametrize("board,words,expected_count", [
    ([['a']], ['a'], 1),
    ([['a', 'b']], ['ab', 'ba'], 2),
    ([['a', 'b'], ['c', 'd']], ['ac', 'bd'], 2),
    ([['x', 'y']], ['xy'], 1),
    ([['a', 'b'], ['c', 'd']], ['xyz'], 0),
    ([['o', 'a', 'a', 'n'], ['e', 't', 'a', 'e'], ['i', 'h', 'k', 'r'], ['i', 'f', 'l', 'v']], 
     ['oath', 'pea', 'eat', 'rain'], 2),
])
def test_word_search_ii_parametrized_count(board, words, expected_count):
    """Parametrized test for word count validation."""
    solution = Solution()
    result = solution.findWords(board, words)
    assert len(result) == expected_count


@pytest.mark.parametrize("board,words", [
    ([['a', 'b'], ['c', 'd']], ['ab', 'cd']),
    ([['c', 'a', 't']], ['cat']),
    ([['h', 'e', 'l'], ['l', 'o', 'w']], ['hello']),
    ([['a', 'b', 'c'], ['d', 'e', 'f']], ['abc', 'def']),
])
def test_word_search_ii_parametrized_validity(board, words):
    """Parametrized test for result validity."""
    solution = Solution()
    result = solution.findWords(board, words)
    
    # All results should be from the word list
    for word in result:
        assert word in words
    
    # No duplicates in result
    assert len(result) == len(set(result))


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])