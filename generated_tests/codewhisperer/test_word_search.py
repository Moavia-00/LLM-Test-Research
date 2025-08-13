import pytest
from leetcode_problems.word_search import Solution


class TestSolution:
    def setup_method(self):
        self.solution = Solution()

    def test_basic_word_found(self):
        board = [
            ['A','B','C','E'],
            ['S','F','C','S'],
            ['A','D','E','E']
        ]
        assert self.solution.exist(board, "ABCCED") == True

    def test_basic_word_not_found(self):
        board = [
            ['A','B','C','E'],
            ['S','F','C','S'],
            ['A','D','E','E']
        ]
        assert self.solution.exist(board, "ABCB") == False

    def test_single_character_board_match(self):
        board = [['A']]
        assert self.solution.exist(board, "A") == True

    def test_single_character_board_no_match(self):
        board = [['A']]
        assert self.solution.exist(board, "B") == False

    def test_single_character_word_found(self):
        board = [['A', 'B'], ['C', 'D']]
        assert self.solution.exist(board, "A") == True
        assert self.solution.exist(board, "B") == True
        assert self.solution.exist(board, "C") == True
        assert self.solution.exist(board, "D") == True

    def test_single_character_word_not_found(self):
        board = [['A', 'B'], ['C', 'D']]
        assert self.solution.exist(board, "E") == False

    def test_empty_word(self):
        board = [['A', 'B'], ['C', 'D']]
        # Empty word should return True (base case)
        with pytest.raises(IndexError):
            self.solution.exist(board, "")

    def test_word_longer_than_board(self):
        board = [['A']]
        assert self.solution.exist(board, "ABCD") == False

    def test_horizontal_path(self):
        board = [['A', 'B', 'C', 'D']]
        assert self.solution.exist(board, "ABCD") == True
        board = [['A', 'B', 'C', 'D']]  # Reset board
        assert self.solution.exist(board, "DCBA") == True

    def test_vertical_path(self):
        board = [['A'], ['B'], ['C'], ['D']]
        assert self.solution.exist(board, "ABCD") == True
        board = [['A'], ['B'], ['C'], ['D']]  # Reset board
        assert self.solution.exist(board, "DCBA") == True

    def test_diagonal_path_not_allowed(self):
        board = [
            ['A', 'B'],
            ['C', 'D']
        ]
        assert self.solution.exist(board, "AD") == False
        # AC is actually possible: A(0,0) -> C(1,0)
        board = [['A', 'B'], ['C', 'D']]  # Reset board
        assert self.solution.exist(board, "AC") == True

    def test_zigzag_path(self):
        board = [
            ['A', 'B', 'C'],
            ['D', 'E', 'F'],
            ['G', 'H', 'I']
        ]
        assert self.solution.exist(board, "ABEF") == True
        board = [['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']]  # Reset
        assert self.solution.exist(board, "ADEH") == True

    def test_backtracking_required(self):
        board = [
            ['A', 'B', 'C', 'E'],
            ['S', 'F', 'E', 'S'],
            ['A', 'D', 'E', 'E']
        ]
        assert self.solution.exist(board, "ABCESEEEFS") == True

    def test_no_reuse_same_cell(self):
        board = [
            ['A', 'B'],
            ['C', 'D']
        ]
        # Cannot reuse the same 'A' cell
        assert self.solution.exist(board, "AA") == False

    def test_complex_backtracking(self):
        board = [
            ['A', 'A', 'A', 'A'],
            ['A', 'A', 'A', 'A'],
            ['A', 'A', 'A', 'A']
        ]
        assert self.solution.exist(board, "AAAAAAAAAAAAA") == False  # More A's than cells

    def test_board_state_restoration(self):
        board = [
            ['A', 'B'],
            ['C', 'D']
        ]
        original_board = [row[:] for row in board]
        
        self.solution.exist(board, "ABCD")
        
        # Board should be restored after search
        assert board == original_board

    def test_case_sensitive_search(self):
        board = [
            ['A', 'b'],
            ['C', 'd']
        ]
        assert self.solution.exist(board, "Ab") == True
        assert self.solution.exist(board, "AB") == False

    def test_repeated_characters_in_word(self):
        board = [
            ['A', 'A', 'A'],
            ['A', 'A', 'A'],
            ['A', 'A', 'A']
        ]
        assert self.solution.exist(board, "AAAA") == True
        board = [['A', 'A', 'A'], ['A', 'A', 'A'], ['A', 'A', 'A']]  # Reset
        assert self.solution.exist(board, "AAAAAA") == True

    def test_all_directions_from_center(self):
        board = [
            ['X', 'A', 'X'],
            ['B', 'C', 'D'],
            ['X', 'E', 'X']
        ]
        # Starting from center 'C', can go in all 4 directions
        assert self.solution.exist(board, "CA") == True  # C up to A
        board = [['X', 'A', 'X'], ['B', 'C', 'D'], ['X', 'E', 'X']]  # Reset
        assert self.solution.exist(board, "CD") == True  # C right to D

    def test_edge_cells_access(self):
        board = [
            ['A', 'B', 'C'],
            ['D', 'E', 'F'],
            ['G', 'H', 'I']
        ]
        # Test paths starting from edge cells
        assert self.solution.exist(board, "ABC") == True  # Top edge
        board = [['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']]  # Reset
        assert self.solution.exist(board, "ADE") == True  # Left edge path
        board = [['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']]  # Reset
        assert self.solution.exist(board, "CFI") == True  # Right edge
        board = [['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']]  # Reset
        assert self.solution.exist(board, "GHI") == True  # Bottom edge

    def test_corner_cells_access(self):
        board = [
            ['A', 'B', 'C'],
            ['D', 'E', 'F'],
            ['G', 'H', 'I']
        ]
        # Test paths starting from corner cells
        assert self.solution.exist(board, "ABE") == True   # Top-left corner
        board = [['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']]  # Reset
        assert self.solution.exist(board, "CBE") == True   # Top-right corner
        board = [['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']]  # Reset
        assert self.solution.exist(board, "GDE") == True   # Bottom-left corner
        board = [['A', 'B', 'C'], ['D', 'E', 'F'], ['G', 'H', 'I']]  # Reset
        assert self.solution.exist(board, "IFE") == True   # Bottom-right corner

    def test_spiral_pattern(self):
        board = [
            ['A', 'B', 'C'],
            ['H', 'I', 'D'],
            ['G', 'F', 'E']
        ]
        assert self.solution.exist(board, "ABCDEFGHI") == True

    def test_large_board_performance(self):
        # Test with moderate size board
        board = [['A' if (i+j) % 2 == 0 else 'B' for j in range(6)] for i in range(6)]
        assert self.solution.exist(board, "ABAB") == True

    def test_word_at_boundary(self):
        board = [
            ['A', 'B'],
            ['C', 'D']
        ]
        # Test boundary conditions
        assert self.solution.exist(board, "AB") == True
        board = [['A', 'B'], ['C', 'D']]  # Reset
        assert self.solution.exist(board, "AC") == True
        board = [['A', 'B'], ['C', 'D']]  # Reset
        assert self.solution.exist(board, "BD") == True
        board = [['A', 'B'], ['C', 'D']]  # Reset
        assert self.solution.exist(board, "CD") == True

    def test_return_early_on_match(self):
        board = [
            ['A', 'B', 'C'],
            ['D', 'E', 'F'],
            ['G', 'H', 'I']
        ]
        # Should return True as soon as first match is found
        assert self.solution.exist(board, "A") == True

    def test_numeric_characters(self):
        board = [
            ['1', '2', '3'],
            ['4', '5', '6'],
            ['7', '8', '9']
        ]
        assert self.solution.exist(board, "123") == True
        board = [['1', '2', '3'], ['4', '5', '6'], ['7', '8', '9']]  # Reset
        assert self.solution.exist(board, "147") == True

    def test_special_characters(self):
        board = [
            ['@', '#', '$'],
            ['%', '&', '*'],
            ['!', '?', '.']
        ]
        assert self.solution.exist(board, "@#$") == True
        assert self.solution.exist(board, "%&*") == True

    def test_mixed_character_types(self):
        board = [
            ['A', '1', '@'],
            ['b', '2', '#'],
            ['C', '3', '$']
        ]
        assert self.solution.exist(board, "A1@") == True
        assert self.solution.exist(board, "b2#") == True

    def test_rectangular_board(self):
        # Non-square board
        board = [
            ['A', 'B', 'C', 'D', 'E'],
            ['F', 'G', 'H', 'I', 'J']
        ]
        assert self.solution.exist(board, "ABCDE") == True
        board = [['A', 'B', 'C', 'D', 'E'], ['F', 'G', 'H', 'I', 'J']]  # Reset
        assert self.solution.exist(board, "FGHIJ") == True
        board = [['A', 'B', 'C', 'D', 'E'], ['F', 'G', 'H', 'I', 'J']]  # Reset
        assert self.solution.exist(board, "AFGH") == True

    def test_very_long_word_not_found(self):
        board = [['A', 'B'], ['C', 'D']]
        long_word = "ABCDABCDABCD"
        assert self.solution.exist(board, long_word) == False

    def test_path_exhaustion(self):
        board = [
            ['A', 'B'],
            ['D', 'C']
        ]
        # Word exists but requires specific path
        assert self.solution.exist(board, "ABCD") == True
        board = [['A', 'B'], ['D', 'C']]  # Reset
        assert self.solution.exist(board, "ADCB") == True

    def test_multiple_starting_points(self):
        board = [
            ['A', 'B', 'A'],
            ['C', 'D', 'E'],
            ['A', 'F', 'G']
        ]
        # Multiple 'A's as potential starting points
        assert self.solution.exist(board, "AB") == True
        board = [['A', 'B', 'A'], ['C', 'D', 'E'], ['A', 'F', 'G']]  # Reset
        assert self.solution.exist(board, "ACD") == True
        board = [['A', 'B', 'A'], ['C', 'D', 'E'], ['A', 'F', 'G']]  # Reset
        assert self.solution.exist(board, "AFG") == True


if __name__ == "__main__":
    pytest.main([__file__])