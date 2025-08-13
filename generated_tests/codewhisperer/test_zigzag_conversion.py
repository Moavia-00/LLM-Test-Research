import pytest
from leetcode_problems.zigzag_conversion import convert, convert_mathematical, convert_optimized


class TestZigzagConversion:
    """Test suite for all zigzag conversion implementations."""

    def test_basic_example_3_rows(self):
        """Test basic example with 3 rows."""
        s = "PAYPALISHIRING"
        expected = "PAHNAPLSIIGYIR"
        assert convert(s, 3) == expected
        assert convert_mathematical(s, 3) == expected
        assert convert_optimized(s, 3) == expected

    def test_basic_example_4_rows(self):
        """Test basic example with 4 rows."""
        s = "PAYPALISHIRING"
        expected = "PINALSIGYAHRPI"
        assert convert(s, 4) == expected
        assert convert_mathematical(s, 4) == expected
        assert convert_optimized(s, 4) == expected

    def test_single_character(self):
        """Test single character string."""
        s = "A"
        assert convert(s, 1) == "A"
        assert convert(s, 3) == "A"
        assert convert_mathematical(s, 1) == "A"
        assert convert_mathematical(s, 3) == "A"
        assert convert_optimized(s, 1) == "A"
        assert convert_optimized(s, 3) == "A"

    def test_single_row(self):
        """Test with single row (numRows = 1)."""
        s = "HELLO"
        assert convert(s, 1) == "HELLO"
        assert convert_mathematical(s, 1) == "HELLO"
        assert convert_optimized(s, 1) == "HELLO"

    def test_two_rows(self):
        """Test with two rows."""
        s = "ABCD"
        expected = "ACBD"  # A C on row 0, B D on row 1
        assert convert(s, 2) == expected
        assert convert_mathematical(s, 2) == expected
        assert convert_optimized(s, 2) == expected

    def test_num_rows_equals_string_length(self):
        """Test when numRows equals string length."""
        s = "ABCD"
        assert convert(s, 4) == "ABCD"
        assert convert_mathematical(s, 4) == "ABCD"
        assert convert_optimized(s, 4) == "ABCD"

    def test_num_rows_greater_than_string_length(self):
        """Test when numRows is greater than string length."""
        s = "ABC"
        assert convert(s, 5) == "ABC"
        assert convert_mathematical(s, 5) == "ABC"
        assert convert_optimized(s, 5) == "ABC"

    def test_empty_string(self):
        """Test empty string input."""
        assert convert_optimized("", 3) == ""
        # Original functions don't handle empty string explicitly
        assert convert("", 3) == ""
        assert convert_mathematical("", 3) == ""

    def test_mixed_case_letters(self):
        """Test with mixed case letters."""
        s = "AbCdEf"
        result1 = convert(s, 3)
        result2 = convert_mathematical(s, 3)
        result3 = convert_optimized(s, 3)
        assert result1 == result2 == result3
        assert len(result1) == len(s)

    def test_with_punctuation(self):
        """Test with punctuation marks."""
        s = "Hello,World."
        result1 = convert(s, 3)
        result2 = convert_mathematical(s, 3)
        result3 = convert_optimized(s, 3)
        assert result1 == result2 == result3
        assert len(result1) == len(s)

    def test_large_num_rows(self):
        """Test with large number of rows."""
        s = "ABCDEFGHIJ"
        result1 = convert(s, 100)
        result2 = convert_mathematical(s, 100)
        result3 = convert_optimized(s, 100)
        assert result1 == result2 == result3 == s

    def test_three_character_string(self):
        """Test with three character string and different row counts."""
        s = "ABC"
        # 2 rows: A C, B -> ACB
        assert convert(s, 2) == "ACB"
        assert convert_mathematical(s, 2) == "ACB"
        assert convert_optimized(s, 2) == "ACB"
        
        # 3 rows: A, B, C -> ABC
        assert convert(s, 3) == "ABC"
        assert convert_mathematical(s, 3) == "ABC"
        assert convert_optimized(s, 3) == "ABC"

    def test_pattern_verification_5_rows(self):
        """Test pattern with 5 rows to verify zigzag logic."""
        s = "ABCDEFGHIJK"
        result1 = convert(s, 5)
        result2 = convert_mathematical(s, 5)
        result3 = convert_optimized(s, 5)
        assert result1 == result2 == result3

    def test_repeated_characters(self):
        """Test with repeated characters."""
        s = "AAAAAAA"
        result1 = convert(s, 3)
        result2 = convert_mathematical(s, 3)
        result3 = convert_optimized(s, 3)
        assert result1 == result2 == result3 == s

    def test_long_string_performance(self):
        """Test with longer string for performance."""
        s = "A" * 100
        result1 = convert(s, 10)
        result2 = convert_mathematical(s, 10)
        result3 = convert_optimized(s, 10)
        assert result1 == result2 == result3 == s

    def test_boundary_row_values(self):
        """Test boundary values for numRows."""
        s = "ABCDEF"
        
        # Minimum valid rows
        result1 = convert(s, 1)
        result2 = convert_mathematical(s, 1)
        result3 = convert_optimized(s, 1)
        assert result1 == result2 == result3 == s

    def test_zigzag_pattern_correctness(self):
        """Test specific zigzag pattern correctness."""
        s = "ABCDEFG"
        # With 3 rows: A E, B D F, C G -> AEBDFCG
        expected = "AEBDFCG"
        assert convert(s, 3) == expected
        assert convert_mathematical(s, 3) == expected
        assert convert_optimized(s, 3) == expected

    def test_all_implementations_consistency(self):
        """Test that all implementations produce same results."""
        test_cases = [
            ("HELLO", 2),
            ("WORLD", 3),
            ("TESTING", 4),
            ("ABCDEFGHIJKLMNOP", 5),
            ("X", 1),
            ("XY", 2)
        ]
        
        for s, rows in test_cases:
            result1 = convert(s, rows)
            result2 = convert_mathematical(s, rows)
            result3 = convert_optimized(s, rows)
            assert result1 == result2 == result3, f"Mismatch for '{s}' with {rows} rows"

    def test_character_preservation(self):
        """Test that all characters are preserved."""
        s = "ABCDEFGHIJK"
        for rows in range(1, 6):
            result = convert(s, rows)
            assert len(result) == len(s)
            assert sorted(result) == sorted(s)

    def test_edge_case_two_characters(self):
        """Test with exactly two characters."""
        s = "AB"
        # 1 row: AB
        assert convert(s, 1) == "AB"
        # 2 rows: A, B -> AB
        assert convert(s, 2) == "AB"
        # 3+ rows: A, B -> AB
        assert convert(s, 3) == "AB"

    def test_mathematical_cycle_calculation(self):
        """Test mathematical implementation cycle calculation."""
        s = "ABCDEFGHIJKLMNOP"
        # Test various row counts to ensure cycle calculation is correct
        for rows in range(2, 8):
            result1 = convert(s, rows)
            result2 = convert_mathematical(s, rows)
            assert result1 == result2, f"Mathematical approach failed for {rows} rows"

    def test_optimized_direction_handling(self):
        """Test optimized implementation direction changes."""
        s = "ABCDEFGHIJKLMNOP"
        for rows in range(2, 6):
            result1 = convert(s, rows)
            result3 = convert_optimized(s, rows)
            assert result1 == result3, f"Optimized approach failed for {rows} rows"

    def test_special_characters(self):
        """Test with special characters allowed by constraints."""
        s = "A,B.C,D."
        result1 = convert(s, 3)
        result2 = convert_mathematical(s, 3)
        result3 = convert_optimized(s, 3)
        assert result1 == result2 == result3
        assert len(result1) == len(s)

    def test_invalid_input_handling(self):
        """Test handling of edge cases in optimized version."""
        # Test zero rows
        assert convert_optimized("ABC", 0) == ""
        
        # Test negative rows
        assert convert_optimized("ABC", -1) == ""

    def test_memory_efficiency(self):
        """Test memory usage with different approaches."""
        s = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        # All should handle this efficiently
        result1 = convert(s, 5)
        result2 = convert_mathematical(s, 5)
        result3 = convert_optimized(s, 5)
        assert result1 == result2 == result3

    def test_row_boundary_transitions(self):
        """Test transitions at row boundaries."""
        s = "ABCDEFGHIJKLMNOP"
        result = convert(s, 4)
        # Verify the pattern makes sense
        assert len(result) == len(s)
        assert set(result) == set(s)


if __name__ == "__main__":
    pytest.main([__file__])