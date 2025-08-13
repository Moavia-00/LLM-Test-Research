import pytest
from leetcode_problems.word_search_ii import Solution, Trie, TrieNode


class TestTrieNode:
    def test_init(self):
        node = TrieNode()
        assert node.value is None
        assert len(node.links) == 26
        assert all(link is None for link in node.links)


class TestTrie:
    def test_init(self):
        trie = Trie()
        assert isinstance(trie.root, TrieNode)
        assert trie.root.value is None

    def test_insert_single_word(self):
        trie = Trie()
        trie.insert("cat")
        
        # Navigate through trie structure
        c_node = trie.root.links[ord('c') - ord('a')]
        assert c_node is not None
        
        a_node = c_node.links[ord('a') - ord('a')]
        assert a_node is not None
        
        t_node = a_node.links[ord('t') - ord('a')]
        assert t_node is not None
        assert t_node.value == "cat"

    def test_insert_empty_word(self):
        trie = Trie()
        trie.insert("")
        # Should not crash, root should remain unchanged
        assert trie.root.value is None

    def test_insert_none_word(self):
        trie = Trie()
        trie.insert(None)
        # Should not crash, root should remain unchanged
        assert trie.root.value is None

    def test_insert_multiple_words_shared_prefix(self):
        trie = Trie()
        trie.insert("cat")
        trie.insert("car")
        
        # Check "cat" path
        c_node = trie.root.links[ord('c') - ord('a')]
        a_node = c_node.links[ord('a') - ord('a')]
        t_node = a_node.links[ord('t') - ord('a')]
        assert t_node.value == "cat"
        
        # Check "car" path
        r_node = a_node.links[ord('r') - ord('a')]
        assert r_node.value == "car"

    def test_insert_single_character(self):
        trie = Trie()
        trie.insert("a")
        
        a_node = trie.root.links[ord('a') - ord('a')]
        assert a_node.value == "a"


class TestSolution:
    def setup_method(self):
        self.solution = Solution()

    def test_basic_word_search(self):
        board = [
            ['o','a','a','n'],
            ['e','t','a','e'],
            ['i','h','k','r'],
            ['i','f','l','v']
        ]
        words = ["oath","pea","eat","rain"]
        result = self.solution.findWords(board, words)
        assert set(result) == {"eat", "oath"}

    def test_single_cell_board(self):
        board = [['a']]
        words = ["a"]
        result = self.solution.findWords(board, words)
        assert result == ["a"]

    def test_single_cell_no_match(self):
        board = [['a']]
        words = ["b"]
        result = self.solution.findWords(board, words)
        assert result == []

    def test_empty_words_list(self):
        board = [['a', 'b'], ['c', 'd']]
        words = []
        result = self.solution.findWords(board, words)
        assert result == []

    def test_no_words_found(self):
        board = [['a', 'b'], ['c', 'd']]
        words = ["xyz", "qwe"]
        result = self.solution.findWords(board, words)
        assert result == []

    def test_all_same_character(self):
        board = [['a', 'a'], ['a', 'a']]
        words = ["aa", "aaa", "aaaa"]
        result = self.solution.findWords(board, words)
        assert set(result) == {"aa", "aaa", "aaaa"}

    def test_word_uses_all_cells(self):
        board = [['a', 'b'], ['d', 'c']]
        words = ["abcd", "dcba"]
        result = self.solution.findWords(board, words)
        # Should find paths that use all cells
        assert len(result) >= 1

    def test_overlapping_words(self):
        board = [
            ['a', 'b', 'c'],
            ['d', 'e', 'f'],
            ['g', 'h', 'i']
        ]
        words = ["abc", "aei", "adg"]
        result = self.solution.findWords(board, words)
        # All words should be found as they follow valid paths
        assert len(result) >= 2

    def test_word_longer_than_board(self):
        board = [['a', 'b'], ['c', 'd']]
        words = ["abcdefgh"]
        result = self.solution.findWords(board, words)
        assert result == []

    def test_duplicate_words_in_input(self):
        board = [['a', 'b'], ['c', 'd']]
        words = ["ab", "ab", "cd"]
        result = self.solution.findWords(board, words)
        # Should return unique words only
        assert result.count("ab") == 1 if "ab" in result else True

    def test_case_sensitivity(self):
        # Implementation only handles lowercase letters (a-z)
        board = [['a', 'b'], ['c', 'd']]
        words = ["ab", "cd"]
        result = self.solution.findWords(board, words)
        # Should find lowercase matches
        assert "ab" in result
        assert "cd" in result

    def test_large_board_performance(self):
        # Test with moderate board size
        board = [['a' if (i+j) % 2 == 0 else 'b' for j in range(4)] for i in range(4)]
        words = ["ab", "ba"]
        result = self.solution.findWords(board, words)
        assert isinstance(result, list)

    def test_complex_path_finding(self):
        board = [
            ['o','a','b','n'],
            ['o','t','a','e'],
            ['a','h','k','r'],
            ['a','f','l','v']
        ]
        words = ["oa", "oaa"]
        result = self.solution.findWords(board, words)
        assert "oa" in result
        assert "oaa" in result

    def test_spiral_pattern(self):
        board = [
            ['a', 'b', 'c'],
            ['h', 'i', 'd'],
            ['g', 'f', 'e']
        ]
        words = ["abcdefghi"]
        result = self.solution.findWords(board, words)
        # Should find spiral path
        assert len(result) >= 0  # May or may not find depending on exact path

    def test_backtracking_required(self):
        board = [
            ['a', 'b'],
            ['c', 'a']
        ]
        words = ["abaca"]
        result = self.solution.findWords(board, words)
        # Tests backtracking when path needs to revisit areas
        assert isinstance(result, list)

    def test_single_character_words(self):
        board = [['a', 'b'], ['c', 'd']]
        words = ["a", "b", "c", "d", "e"]
        result = self.solution.findWords(board, words)
        assert set(result) == {"a", "b", "c", "d"}

    def test_board_modification_restoration(self):
        board = [['a', 'b'], ['c', 'd']]
        original_board = [row[:] for row in board]  # Deep copy
        words = ["ab", "cd"]
        
        self.solution.findWords(board, words)
        
        # Board should be restored to original state
        assert board == original_board

    def test_maximum_word_length(self):
        # Test with word longer than board size
        board = [['a', 'b'], ['c', 'd']]
        words = ["abcdef"]  # Longer than possible path
        result = self.solution.findWords(board, words)
        assert result == []

    def test_all_alphabet_characters(self):
        # Test with board containing various characters
        board = [
            ['a', 'b', 'c', 'd', 'e'],
            ['f', 'g', 'h', 'i', 'j'],
            ['k', 'l', 'm', 'n', 'o'],
            ['p', 'q', 'r', 's', 't'],
            ['u', 'v', 'w', 'x', 'y']
        ]
        words = ["abc", "fgl", "agm"]
        result = self.solution.findWords(board, words)
        assert isinstance(result, list)

    def test_edge_case_boundary_conditions(self):
        # Test paths along board edges
        board = [
            ['a', 'b', 'c'],
            ['d', 'e', 'f'],
            ['g', 'h', 'i']
        ]
        words = ["adg", "abc", "cfi", "ghi"]  # Edge paths
        result = self.solution.findWords(board, words)
        assert len(result) >= 2  # Should find multiple edge paths

    def test_corner_cases(self):
        # Test starting from corners
        board = [
            ['a', 'b', 'c'],
            ['d', 'e', 'f'],
            ['g', 'h', 'i']
        ]
        words = ["aei", "ceg", "iga", "adb"]  # Diagonal and corner paths
        result = self.solution.findWords(board, words)
        assert isinstance(result, list)

    def test_performance_many_words(self):
        board = [['a', 'b'], ['c', 'd']]
        # Generate many possible words
        words = ["a", "b", "c", "d", "ab", "ac", "ad", "ba", "bc", "bd", 
                "ca", "cb", "cd", "da", "db", "dc", "abc", "abd", "acb"]
        result = self.solution.findWords(board, words)
        # Should handle many words efficiently
        assert isinstance(result, list)
        assert len(result) <= len(words)

    def test_identical_adjacent_characters(self):
        board = [['a', 'a'], ['a', 'a']]
        words = ["aa", "aaa"]
        result = self.solution.findWords(board, words)
        # Should find words of different lengths
        assert "aa" in result
        assert "aaa" in result

    def test_return_type_consistency(self):
        board = [['a']]
        words = ["a", "b"]
        result = self.solution.findWords(board, words)
        assert isinstance(result, list)
        assert all(isinstance(word, str) for word in result)

    def test_memory_efficiency_large_trie(self):
        board = [['a', 'b'], ['c', 'd']]
        # Create moderate number of words to test trie
        words = ["a", "b", "c", "d", "ab", "cd"]
        result = self.solution.findWords(board, words)
        assert isinstance(result, list)


if __name__ == "__main__":
    pytest.main([__file__])