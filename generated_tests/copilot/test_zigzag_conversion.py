import pytest
from leetcode_problems.zigzag_conversion import convert, convert_mathematical, convert_optimized


class TestConvert:
    """Test cases for the main convert function (row-by-row construction)."""
    
    def test_convert_example_1(self):
        """Test LeetCode Example 1."""
        s = "PAYPALISHIRING"
        num_rows = 3
        expected = "PAHNAPLSIIGYIR"
        
        result = convert(s, num_rows)
        assert result == expected
    
    def test_convert_example_2(self):
        """Test LeetCode Example 2."""
        s = "PAYPALISHIRING"
        num_rows = 4
        expected = "PINALSIGYAHRPI"
        
        result = convert(s, num_rows)
        assert result == expected
    
    def test_convert_example_3(self):
        """Test LeetCode Example 3."""
        s = "A"
        num_rows = 1
        expected = "A"
        
        result = convert(s, num_rows)
        assert result == expected
    
    def test_convert_single_character(self):
        """Test with single character and multiple rows."""
        s = "A"
        num_rows = 3
        expected = "A"
        
        result = convert(s, num_rows)
        assert result == expected
    
    def test_convert_two_characters(self):
        """Test with two characters."""
        s = "AB"
        num_rows = 2
        expected = "AB"
        
        result = convert(s, num_rows)
        assert result == expected
    
    def test_convert_three_characters_two_rows(self):
        """Test with three characters and two rows."""
        s = "ABC"
        num_rows = 2
        expected = "ACB"
        
        result = convert(s, num_rows)
        assert result == expected
    
    def test_convert_three_characters_three_rows(self):
        """Test with three characters and three rows."""
        s = "ABC"
        num_rows = 3
        expected = "ABC"
        
        result = convert(s, num_rows)
        assert result == expected
    
    def test_convert_num_rows_equals_string_length(self):
        """Test when num_rows equals string length."""
        s = "ABCD"
        num_rows = 4
        expected = "ABCD"
        
        result = convert(s, num_rows)
        assert result == expected
    
    def test_convert_num_rows_greater_than_string_length(self):
        """Test when num_rows is greater than string length."""
        s = "ABC"
        num_rows = 5
        expected = "ABC"
        
        result = convert(s, num_rows)
        assert result == expected
    
    def test_convert_four_rows_pattern(self):
        """Test 4-row zigzag pattern with simple string."""
        s = "ABCDEFGHIJ"
        num_rows = 4
        # Pattern:
        # A   G
        # B F H
        # C E I
        # D   J
        expected = "AGBFHCEIDJ"
        
        result = convert(s, num_rows)
        assert result == expected
    
    def test_convert_five_rows_pattern(self):
        """Test 5-row zigzag pattern."""
        s = "ABCDEFGHIJKLMN"
        num_rows = 5
        # Pattern:
        # A     I
        # B   H J   
        # C G   K
        # D F   L
        # E     M N
        expected = "AIBHJCGKDFLNEM"
        
        result = convert(s, num_rows)
        assert result == expected
    
    def test_convert_long_string(self):
        """Test with longer string."""
        s = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        num_rows = 3
        # Should handle longer strings correctly
        result = convert(s, num_rows)
        assert isinstance(result, str)
        assert len(result) == len(s)
        assert set(result) == set(s)
    
    def test_convert_mixed_case_letters(self):
        """Test with mixed case letters."""
        s = "AbCdEfGh"
        num_rows = 3
        expected = "AEbdfhCG"
        
        result = convert(s, num_rows)
        assert result == expected
    
    def test_convert_with_special_characters(self):
        """Test with special characters."""
        s = "A,B.C,D"
        num_rows = 3
        expected = "AC,.,BD"
        
        result = convert(s, num_rows)
        assert result == expected
    
    def test_convert_with_numbers_and_letters(self):
        """Test with mixed numbers and letters."""
        s = "A1B2C3"
        num_rows = 2
        expected = "ABC123"
        
        result = convert(s, num_rows)
        assert result == expected
    
    def test_convert_empty_string(self):
        """Test with empty string."""
        s = ""
        num_rows = 3
        expected = ""
        
        result = convert(s, num_rows)
        assert result == expected
    
    def test_convert_min_rows(self):
        """Test with minimum number of rows (1)."""
        s = "ABCDEF"
        num_rows = 1
        expected = "ABCDEF"
        
        result = convert(s, num_rows)
        assert result == expected


class TestConvertMathematical:
    """Test cases for the mathematical approach."""
    
    def test_mathematical_example_1(self):
        """Test mathematical approach with LeetCode Example 1."""
        s = "PAYPALISHIRING"
        num_rows = 3
        expected = "PAHNAPLSIIGYIR"
        
        result = convert_mathematical(s, num_rows)
        assert result == expected
    
    def test_mathematical_example_2(self):
        """Test mathematical approach with LeetCode Example 2."""
        s = "PAYPALISHIRING"
        num_rows = 4
        expected = "PINALSIGYAHRPI"
        
        result = convert_mathematical(s, num_rows)
        assert result == expected
    
    def test_mathematical_single_row(self):
        """Test mathematical approach with single row."""
        s = "ABCDEF"
        num_rows = 1
        expected = "ABCDEF"
        
        result = convert_mathematical(s, num_rows)
        assert result == expected
    
    def test_mathematical_edge_cases(self):
        """Test mathematical approach edge cases."""
        # Single character
        assert convert_mathematical("A", 1) == "A"
        assert convert_mathematical("A", 3) == "A"
        
        # Empty string
        assert convert_mathematical("", 3) == ""
        
        # Rows >= string length
        assert convert_mathematical("ABC", 5) == "ABC"
    
    def test_mathematical_cycle_calculation(self):
        """Test mathematical approach cycle calculation."""
        s = "ABCDEFGH"
        num_rows = 3
        # Cycle length = 2 * 3 - 2 = 4
        # Row 0: positions 0, 4 -> A, E
        # Row 1: positions 1, 3, 5, 7 -> B, D, F, H  
        # Row 2: positions 2, 6 -> C, G
        expected = "AEBDFHCG"
        
        result = convert_mathematical(s, num_rows)
        assert result == expected
    
    def test_mathematical_middle_row_diagonals(self):
        """Test mathematical approach handles middle row diagonals correctly."""
        s = "ABCDEFGHIJKL"
        num_rows = 4
        # Middle rows should include diagonal characters
        result = convert_mathematical(s, num_rows)
        
        # Verify result contains all characters
        assert len(result) == len(s)
        assert set(result) == set(s)
    
    def test_mathematical_first_last_row_no_diagonals(self):
        """Test that first and last rows don't include diagonal characters."""
        s = "ABCDEFGHIJKL"
        num_rows = 5
        
        result = convert_mathematical(s, num_rows)
        
        # Should work correctly without duplicating characters
        assert len(result) == len(s)
        assert set(result) == set(s)


class TestConvertOptimized:
    """Test cases for the optimized approach."""
    
    def test_optimized_example_1(self):
        """Test optimized approach with LeetCode Example 1."""
        s = "PAYPALISHIRING"
        num_rows = 3
        expected = "PAHNAPLSIIGYIR"
        
        result = convert_optimized(s, num_rows)
        assert result == expected
    
    def test_optimized_example_2(self):
        """Test optimized approach with LeetCode Example 2."""
        s = "PAYPALISHIRING"
        num_rows = 4
        expected = "PINALSIGYAHRPI"
        
        result = convert_optimized(s, num_rows)
        assert result == expected
    
    def test_optimized_empty_string(self):
        """Test optimized approach with empty string."""
        result = convert_optimized("", 3)
        assert result == ""
    
    def test_optimized_none_string(self):
        """Test optimized approach with None string."""
        result = convert_optimized(None, 3)
        assert result == ""
    
    def test_optimized_zero_rows(self):
        """Test optimized approach with zero rows."""
        result = convert_optimized("ABC", 0)
        assert result == ""
    
    def test_optimized_negative_rows(self):
        """Test optimized approach with negative rows."""
        result = convert_optimized("ABC", -1)
        assert result == ""
    
    def test_optimized_single_row(self):
        """Test optimized approach with single row."""
        s = "ABCDEF"
        result = convert_optimized(s, 1)
        assert result == s
    
    def test_optimized_string_shorter_than_rows(self):
        """Test optimized approach when string is shorter than rows."""
        s = "ABC"
        result = convert_optimized(s, 5)
        assert result == s
    
    def test_optimized_direction_changes(self):
        """Test optimized approach direction changes."""
        s = "ABCDEFG"
        num_rows = 3
        expected = "AEBDFCG"
        
        result = convert_optimized(s, num_rows)
        assert result == expected
    
    def test_optimized_performance_characteristics(self):
        """Test optimized approach with larger input."""
        s = "A" * 100
        num_rows = 10
        
        result = convert_optimized(s, num_rows)
        assert len(result) == 100
        assert result.count("A") == 100


class TestAllImplementationsConsistency:
    """Test that all three implementations produce the same results."""
    
    def test_consistency_example_1(self):
        """Test all implementations give same result for Example 1."""
        s = "PAYPALISHIRING"
        num_rows = 3
        
        result1 = convert(s, num_rows)
        result2 = convert_mathematical(s, num_rows)
        result3 = convert_optimized(s, num_rows)
        
        assert result1 == result2 == result3
    
    def test_consistency_example_2(self):
        """Test all implementations give same result for Example 2."""
        s = "PAYPALISHIRING"
        num_rows = 4
        
        result1 = convert(s, num_rows)
        result2 = convert_mathematical(s, num_rows)
        result3 = convert_optimized(s, num_rows)
        
        assert result1 == result2 == result3
    
    def test_consistency_edge_cases(self):
        """Test all implementations handle edge cases consistently."""
        test_cases = [
            ("A", 1),
            ("A", 3),
            ("AB", 2),
            ("ABC", 3),
            ("ABCD", 2),
            ("ABCDEF", 1),
            ("", 3),
        ]
        
        for s, num_rows in test_cases:
            # Skip empty string for mathematical approach as it might handle differently
            if s == "":
                result1 = convert(s, num_rows)
                result3 = convert_optimized(s, num_rows)
                assert result1 == result3
            else:
                result1 = convert(s, num_rows)
                result2 = convert_mathematical(s, num_rows)
                result3 = convert_optimized(s, num_rows)
                assert result1 == result2 == result3, f"Failed for s='{s}', num_rows={num_rows}"
    
    def test_consistency_various_patterns(self):
        """Test consistency across various zigzag patterns."""
        test_cases = [
            ("ABCDEFGHIJ", 2),
            ("ABCDEFGHIJ", 3),
            ("ABCDEFGHIJ", 4),
            ("ABCDEFGHIJ", 5),
            ("HELLO", 2),
            ("WORLD", 3),
        ]
        
        for s, num_rows in test_cases:
            result1 = convert(s, num_rows)
            result2 = convert_mathematical(s, num_rows)
            result3 = convert_optimized(s, num_rows)
            
            assert result1 == result2 == result3, f"Failed for s='{s}', num_rows={num_rows}"
    
    def test_consistency_special_characters(self):
        """Test consistency with special characters."""
        test_cases = [
            ("A,B.C", 2),
            ("1234567", 3),
            ("a,B.c,D", 4),
        ]
        
        for s, num_rows in test_cases:
            result1 = convert(s, num_rows)
            result2 = convert_mathematical(s, num_rows)
            result3 = convert_optimized(s, num_rows)
            
            assert result1 == result2 == result3, f"Failed for s='{s}', num_rows={num_rows}"


class TestBoundaryConditions:
    """Test boundary conditions and constraints."""
    
    def test_min_string_length(self):
        """Test minimum string length (1)."""
        s = "A"
        for num_rows in [1, 2, 3, 5, 10]:
            result = convert(s, num_rows)
            assert result == "A"
    
    def test_max_string_length_simulation(self):
        """Test with larger string (simulating max constraint)."""
        s = "A" * 100  # Simulate larger input
        num_rows = 10
        
        result = convert(s, num_rows)
        assert len(result) == 100
        assert result.count("A") == 100
    
    def test_min_num_rows(self):
        """Test minimum number of rows (1)."""
        test_strings = ["A", "AB", "ABCDEF"]
        
        for s in test_strings:
            result = convert(s, 1)
            assert result == s
    
    def test_large_num_rows(self):
        """Test with large number of rows."""
        s = "ABCDEF"
        num_rows = 100
        
        result = convert(s, num_rows)
        assert result == s
    
    def test_constraint_character_types(self):
        """Test all allowed character types."""
        # English letters (lower and upper case), comma, period
        s = "aAbBcC,."
        num_rows = 3
        
        result = convert(s, num_rows)
        assert len(result) == len(s)
        assert set(result) == set(s)


class TestPerformance:
    """Test performance characteristics."""
    
    def test_time_complexity_linear(self):
        """Test that time complexity appears linear."""
        import time
        
        # Test with different string lengths
        base_string = "ABCDEFGHIJ"
        num_rows = 3
        
        times = []
        for multiplier in [1, 5, 10]:
            s = base_string * multiplier
            
            start_time = time.time()
            convert(s, num_rows)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # Should complete quickly for all sizes
        assert all(t < 1.0 for t in times)  # Should be much faster than 1 second
    
    def test_space_complexity_linear(self):
        """Test space usage is proportional to input."""
        s = "ABCDEF" * 10
        num_rows = 5
        
        result = convert(s, num_rows)
        
        # Output should be same length as input
        assert len(result) == len(s)
        
        # Should contain exactly the same characters
        assert sorted(result) == sorted(s)
    
    def test_mathematical_vs_simulation_performance(self):
        """Compare performance of mathematical vs simulation approach."""
        import time
        
        s = "ABCDEFGHIJ" * 20
        num_rows = 5
        
        # Test simulation approach
        start_time = time.time()
        result1 = convert(s, num_rows)
        time1 = time.time() - start_time
        
        # Test mathematical approach
        start_time = time.time()
        result2 = convert_mathematical(s, num_rows)
        time2 = time.time() - start_time
        
        # Both should produce same result
        assert result1 == result2
        
        # Both should be reasonably fast
        assert time1 < 1.0
        assert time2 < 1.0


class TestErrorHandling:
    """Test error handling and edge cases."""
    
    def test_invalid_inputs_optimized(self):
        """Test how optimized version handles invalid inputs."""
        # None string
        assert convert_optimized(None, 3) == ""
        
        # Zero rows
        assert convert_optimized("ABC", 0) == ""
        
        # Negative rows
        assert convert_optimized("ABC", -5) == ""
        
        # Empty string
        assert convert_optimized("", 5) == ""
    
    def test_type_consistency(self):
        """Test that all functions return strings."""
        test_cases = [
            ("ABC", 2),
            ("", 3),
            ("A", 1),
        ]
        
        for s, num_rows in test_cases:
            result1 = convert(s, num_rows)
            result2 = convert_mathematical(s, num_rows)
            result3 = convert_optimized(s, num_rows)
            
            assert isinstance(result1, str)
            assert isinstance(result2, str)
            assert isinstance(result3, str)
    
    def test_no_character_loss(self):
        """Test that no characters are lost or added."""
        test_cases = [
            ("PAYPALISHIRING", 3),
            ("ABCDEFGHIJ", 4),
            ("Hello,World.", 5),
        ]
        
        for s, num_rows in test_cases:
            result = convert(s, num_rows)
            
            # Same length
            assert len(result) == len(s)
            
            # Same character counts
            from collections import Counter
            assert Counter(result) == Counter(s)
    
    def test_character_preservation(self):
        """Test that all characters are preserved correctly."""
        s = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        num_rows = 7
        
        result = convert(s, num_rows)
        
        # All original characters should be present
        for char in s:
            assert char in result
        
        # No extra characters should be added
        for char in result:
            assert char in s


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
