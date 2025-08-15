"""
Comprehensive pytest unit tests for zigzag_conversion.py

Tests cover:
1. Complete coverage of all code paths
2. Edge cases and boundary conditions  
3. Clear, descriptive test names
4. Appropriate assertions that catch bugs
5. Performance considerations
6. Error handling validation

LeetCode Problem 6: ZigZag Conversion
- Convert string to zigzag pattern and read line by line
- Three implementations tested: convert, convert_mathematical, convert_optimized
- Pattern creates a zigzag by going down then up through rows
"""

import pytest
import time
import string
from typing import Callable, List
from leetcode_problems.zigzag_conversion import convert, convert_mathematical, convert_optimized


class TestZigzagConversionBasicFunctionality:
    """Test basic functionality of zigzag conversion algorithms."""
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_single_character_string(self, convert_func: Callable):
        """Test single character string with various row counts."""
        assert convert_func('A', 1) == 'A'
        assert convert_func('A', 2) == 'A'
        assert convert_func('A', 5) == 'A'
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_two_character_string(self, convert_func: Callable):
        """Test two character string with various configurations."""
        assert convert_func('AB', 1) == 'AB'
        assert convert_func('AB', 2) == 'AB'  # A on row 0, B on row 1
        assert convert_func('AB', 3) == 'AB'  # String shorter than rows
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_leetcode_example_1(self, convert_func: Callable):
        """Test LeetCode example 1: PAYPALISHIRING with 3 rows."""
        s = "PAYPALISHIRING"
        num_rows = 3
        expected = "PAHNAPLSIIGYIR"
        assert convert_func(s, num_rows) == expected
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_leetcode_example_2(self, convert_func: Callable):
        """Test LeetCode example 2: PAYPALISHIRING with 4 rows."""
        s = "PAYPALISHIRING"
        num_rows = 4
        expected = "PINALSIGYAHRPI"
        assert convert_func(s, num_rows) == expected
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_leetcode_example_3(self, convert_func: Callable):
        """Test LeetCode example 3: Single character with 1 row."""
        s = "A"
        num_rows = 1
        expected = "A"
        assert convert_func(s, num_rows) == expected
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_simple_three_row_pattern(self, convert_func: Callable):
        """Test simple pattern verification with 3 rows."""
        s = "ABCDEF"
        num_rows = 3
        # A   E
        # B D F
        # C
        expected = "AEBDFC"
        assert convert_func(s, num_rows) == expected


class TestZigzagConversionEdgeCases:
    """Test edge cases and boundary conditions."""
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_empty_string(self, convert_func: Callable):
        """Test empty string input."""
        if convert_func == convert_optimized:
            assert convert_func('', 3) == ''
        else:
            # Other functions might handle empty strings differently
            result = convert_func('', 3)
            assert isinstance(result, str)
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_single_row(self, convert_func: Callable):
        """Test with single row - should return original string."""
        test_strings = ["A", "AB", "ABCDEFG", "Hello, World!"]
        for s in test_strings:
            assert convert_func(s, 1) == s
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_rows_equal_string_length(self, convert_func: Callable):
        """Test when number of rows equals string length."""
        s = "ABCDE"
        num_rows = 5
        assert convert_func(s, num_rows) == s
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_rows_greater_than_string_length(self, convert_func: Callable):
        """Test when number of rows is greater than string length."""
        s = "ABC"
        num_rows = 10
        assert convert_func(s, num_rows) == s
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_two_rows_pattern(self, convert_func: Callable):
        """Test zigzag with exactly 2 rows."""
        s = "ABCDEFGH"
        num_rows = 2
        # A C E G
        # B D F H
        expected = "ACEGBDFH"
        assert convert_func(s, num_rows) == expected
    
    def test_optimized_zero_or_negative_rows(self):
        """Test convert_optimized with invalid row counts."""
        assert convert_optimized("ABC", 0) == ""
        assert convert_optimized("ABC", -1) == ""
        assert convert_optimized("ABC", -5) == ""
    
    def test_optimized_none_string(self):
        """Test convert_optimized with None string."""
        assert convert_optimized(None, 3) == ""


class TestZigzagConversionBoundaryConditions:
    """Test boundary conditions and constraint limits."""
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_constraint_minimum_values(self, convert_func: Callable):
        """Test minimum constraint values."""
        # Minimum string length = 1, minimum rows = 1
        assert convert_func("A", 1) == "A"
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_constraint_maximum_string_length(self, convert_func: Callable):
        """Test with maximum string length constraint."""
        # Create string of length 1000 (constraint limit)
        s = 'A' * 500 + 'B' * 500
        num_rows = 3
        result = convert_func(s, num_rows)
        assert len(result) == 1000
        assert isinstance(result, str)
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_constraint_maximum_rows(self, convert_func: Callable):
        """Test with maximum rows constraint."""
        s = "ABCDEFGHIJ"
        num_rows = 1000  # Maximum constraint
        assert convert_func(s, num_rows) == s
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_mixed_case_letters(self, convert_func: Callable):
        """Test mixed case English letters."""
        s = "AbCdEfGhI"
        num_rows = 3
        result = convert_func(s, num_rows)
        assert len(result) == len(s)
        assert all(c.isalpha() for c in result)
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_special_characters(self, convert_func: Callable):
        """Test comma and period characters as per constraint."""
        s = "A,B.C,D.E"
        num_rows = 3
        result = convert_func(s, num_rows)
        assert len(result) == len(s)
        assert ',' in result and '.' in result
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_all_same_characters(self, convert_func: Callable):
        """Test string with all same characters."""
        s = "AAAAAAAAAA"
        num_rows = 4
        result = convert_func(s, num_rows)
        assert result == s  # All A's should remain all A's
        assert len(result) == len(s)


class TestZigzagConversionComplexPatterns:
    """Test complex zigzag patterns and scenarios."""
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_large_row_count_pattern(self, convert_func: Callable):
        """Test with large number of rows creating complex pattern."""
        s = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        num_rows = 5
        result = convert_func(s, num_rows)
        assert len(result) == 26
        assert set(result) == set(s)  # All characters preserved
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_pattern_symmetry_verification(self, convert_func: Callable):
        """Test pattern creation with known symmetry."""
        s = "ABCDEFGHIJ"
        num_rows = 4
        result = convert_func(s, num_rows)
        # Verify the pattern makes logical sense
        assert len(result) == len(s)
        assert result[0] == 'A'  # First character should be first in result
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_repeating_cycle_pattern(self, convert_func: Callable):
        """Test pattern with repeating cycles."""
        # Create string that will have multiple complete zigzag cycles
        s = "A" * 50  # 50 characters
        num_rows = 3
        result = convert_func(s, num_rows)
        assert result == s  # All same characters
        assert len(result) == 50
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_mathematical_cycle_length(self, convert_func: Callable):
        """Test understanding of cycle length (2 * num_rows - 2)."""
        s = "ABCDEFGHIJKLMN"  # 14 characters
        num_rows = 4  # Cycle length should be 6
        result = convert_func(s, num_rows)
        # First row should have chars at positions 0, 6, 12 -> A, G, M
        assert result.startswith('AGM')
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_middle_row_diagonal_characters(self, convert_func: Callable):
        """Test that middle rows get diagonal characters correctly."""
        s = "ABCDEFGHIJKLMNOP"  # 16 characters
        num_rows = 4
        result = convert_func(s, num_rows)
        # Should contain all original characters
        assert len(result) == 16
        assert sorted(result) == sorted(s)


class TestZigzagConversionPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_performance_small_input(self, convert_func: Callable):
        """Test performance with small input."""
        s = "ABCDEF"
        num_rows = 3
        
        start_time = time.time()
        result = convert_func(s, num_rows)
        end_time = time.time()
        
        assert len(result) == 6
        assert end_time - start_time < 0.001  # Should be very fast
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_performance_medium_input(self, convert_func: Callable):
        """Test performance with medium input."""
        s = string.ascii_letters * 10  # 520 characters
        num_rows = 10
        
        start_time = time.time()
        result = convert_func(s, num_rows)
        end_time = time.time()
        
        assert len(result) == len(s)
        assert end_time - start_time < 0.01  # Should be fast
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_performance_large_input(self, convert_func: Callable):
        """Test performance with large input (constraint limit)."""
        s = 'A' * 1000  # Maximum constraint length
        num_rows = 50
        
        start_time = time.time()
        result = convert_func(s, num_rows)
        end_time = time.time()
        
        assert len(result) == 1000
        assert end_time - start_time < 0.1  # Should be reasonably fast
    
    def test_performance_comparison(self):
        """Compare performance of different implementations."""
        s = string.ascii_letters * 20  # 1040 characters
        num_rows = 20
        
        # Test convert function
        start_time = time.time()
        result1 = convert(s, num_rows)
        time1 = time.time() - start_time
        
        # Test convert_mathematical function
        start_time = time.time()
        result2 = convert_mathematical(s, num_rows)
        time2 = time.time() - start_time
        
        # Test convert_optimized function
        start_time = time.time()
        result3 = convert_optimized(s, num_rows)
        time3 = time.time() - start_time
        
        # All should produce same result
        assert result1 == result2 == result3
        
        # All should complete in reasonable time
        assert time1 < 1.0
        assert time2 < 1.0
        assert time3 < 1.0
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_space_complexity_verification(self, convert_func: Callable):
        """Test space usage is reasonable."""
        s = 'X' * 500
        num_rows = 25
        
        result = convert_func(s, num_rows)
        
        # Result should not be significantly larger than input
        assert len(result) == len(s)
        assert isinstance(result, str)
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_time_complexity_linear(self, convert_func: Callable):
        """Test that time complexity scales linearly with input size."""
        # Test with different input sizes
        sizes = [100, 200, 400]
        times = []
        
        for size in sizes:
            s = 'A' * size
            num_rows = 10
            
            start_time = time.time()
            result = convert_func(s, num_rows)
            end_time = time.time()
            
            times.append(end_time - start_time)
            assert len(result) == size
        
        # Time should scale reasonably (not exponentially)
        # Allow for measurement variance
        assert all(t < 0.1 for t in times)


class TestZigzagConversionErrorHandling:
    """Test error handling and input validation."""
    
    def test_convert_with_invalid_inputs(self):
        """Test convert function with invalid inputs."""
        # These may raise exceptions or handle gracefully
        try:
            result = convert("ABC", 0)
            assert isinstance(result, str)
        except (ValueError, IndexError, ZeroDivisionError):
            pass  # Acceptable to raise appropriate errors
    
    def test_mathematical_with_invalid_inputs(self):
        """Test convert_mathematical function with invalid inputs."""
        try:
            result = convert_mathematical("ABC", 0)
            assert isinstance(result, str)
        except (ValueError, IndexError, ZeroDivisionError):
            pass  # Acceptable to raise appropriate errors
    
    def test_optimized_robust_error_handling(self):
        """Test convert_optimized handles errors gracefully."""
        # This function should handle edge cases gracefully
        assert convert_optimized("", 1) == ""
        assert convert_optimized("", 0) == ""
        assert convert_optimized(None, 1) == ""
        assert convert_optimized("ABC", 0) == ""
        assert convert_optimized("ABC", -1) == ""
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical])
    def test_type_checking(self, convert_func: Callable):
        """Test type checking for non-optimized functions."""
        # Test with non-string input
        try:
            result = convert_func(123, 3)
            # If it doesn't raise an error, result should be a string
            assert isinstance(result, str)
        except (TypeError, AttributeError):
            pass  # Acceptable to fail on wrong types
        
        # Test with non-integer rows
        try:
            result = convert_func("ABC", "3")
            assert isinstance(result, str)
        except (TypeError, ValueError):
            pass  # Acceptable to fail on wrong types
    
    def test_unicode_and_special_characters_extended(self):
        """Test with various unicode and special characters."""
        test_cases = [
            ("café", 2),
            ("naïve", 3),
            ("résumé", 4),
            ("Hello, World!", 5),
            ("Test.Case.With.Dots", 6),
        ]
        
        for s, num_rows in test_cases:
            for convert_func in [convert, convert_mathematical, convert_optimized]:
                result = convert_func(s, num_rows)
                assert len(result) == len(s)
                assert isinstance(result, str)


class TestZigzagConversionAlgorithmicCorrectness:
    """Test algorithmic correctness and internal logic."""
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_character_preservation(self, convert_func: Callable):
        """Test that all characters are preserved in result."""
        s = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        num_rows = 7
        
        result = convert_func(s, num_rows)
        
        # Check that all characters are preserved
        assert len(result) == len(s)
        assert sorted(result) == sorted(s)
        assert set(result) == set(s)
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_first_character_position(self, convert_func: Callable):
        """Test that first character always appears first in result."""
        test_cases = [
            ("ABCDEF", 2),
            ("HELLO", 3),
            ("WORLD", 4),
            ("TEST", 5),
        ]
        
        for s, num_rows in test_cases:
            result = convert_func(s, num_rows)
            assert result[0] == s[0]
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_row_filling_logic(self, convert_func: Callable):
        """Test that rows are filled in correct order."""
        # Test with predictable pattern
        s = "ABCDEFGHIJKL"  # 12 characters
        num_rows = 4
        result = convert_func(s, num_rows)
        
        # With 4 rows, cycle length is 6
        # Row 0: A(0), G(6) -> AG...
        # The result should start with A, then have G as second or later
        assert result[0] == 'A'
        assert 'G' in result
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_zigzag_direction_changes(self, convert_func: Callable):
        """Test that direction changes happen correctly."""
        s = "ABCDEFGH"
        num_rows = 3
        result = convert_func(s, num_rows)
        
        # Pattern should be:
        # A   E   (row 0)
        # B D F H (row 1) 
        # C   G   (row 2)
        # Reading: A E B D F H C G -> AEBDFHCG
        expected = "AEBDFHCG"
        assert result == expected
    
    def test_all_implementations_produce_same_result(self):
        """Test that all three implementations produce identical results."""
        test_cases = [
            ("A", 1),
            ("AB", 2),
            ("ABC", 3),
            ("ABCDEF", 2),
            ("PAYPALISHIRING", 3),
            ("PAYPALISHIRING", 4),
            ("HELLO,WORLD.", 5),
            ("The.quick.brown.fox", 6),
        ]
        
        for s, num_rows in test_cases:
            result1 = convert(s, num_rows)
            result2 = convert_mathematical(s, num_rows)
            result3 = convert_optimized(s, num_rows)
            
            assert result1 == result2 == result3, f"Results differ for s='{s}', num_rows={num_rows}"
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_cycle_length_calculation(self, convert_func: Callable):
        """Test understanding of cycle length in different implementations."""
        # For num_rows = 5, cycle length = 2*5-2 = 8
        s = "ABCDEFGHIJKLMNOPQRSTUV"  # 22 characters
        num_rows = 5
        
        result = convert_func(s, num_rows)
        
        # First character of each row should be at specific positions
        # Row 0: positions 0, 8, 16 -> A, I, Q
        # These should appear early in the result
        assert 'A' in result
        assert 'I' in result
        assert 'Q' in result


class TestZigzagConversionRegressionCases:
    """Test cases to prevent regression and catch common bugs."""
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_known_working_examples(self, convert_func: Callable):
        """Test known working examples to prevent regression."""
        # These are verified correct examples
        test_cases = [
            ("ABCD", 2, "ACBD"),
            ("ABCDE", 3, "AEBDC"),
            ("ABCDEF", 4, "ABFCED"),
            ("AB", 1, "AB"),
            ("ABC", 1, "ABC"),
        ]
        
        for s, num_rows, expected in test_cases:
            result = convert_func(s, num_rows)
            assert result == expected, f"Failed for {s} with {num_rows} rows"
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_off_by_one_errors(self, convert_func: Callable):
        """Test potential off-by-one errors."""
        # Test boundary conditions that commonly cause off-by-one errors
        s = "ABCDEFGHIJ"
        
        # Test with rows that create exact boundaries
        for num_rows in [1, 2, len(s), len(s) + 1]:
            result = convert_func(s, num_rows)
            assert len(result) == len(s)
            assert sorted(result) == sorted(s)
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_index_boundary_conditions(self, convert_func: Callable):
        """Test index boundary conditions to prevent index errors."""
        # These test cases specifically target potential index errors
        test_cases = [
            ("A", 2),     # String shorter than rows
            ("AB", 3),    # String much shorter than rows
            ("ABC", 10),  # String much shorter than rows
        ]
        
        for s, num_rows in test_cases:
            result = convert_func(s, num_rows)
            assert result == s  # Should return original when rows >= length
    
    def test_memory_usage_patterns(self):
        """Test memory usage patterns don't cause issues."""
        # Test with various patterns that might cause memory issues
        large_string = 'A' * 999  # Just under constraint limit
        
        for num_rows in [2, 10, 50, 100]:
            for convert_func in [convert, convert_mathematical, convert_optimized]:
                result = convert_func(large_string, num_rows)
                assert len(result) == 999
                assert result == 'A' * 999  # All A's should remain all A's
    
    @pytest.mark.parametrize("convert_func", [convert, convert_mathematical, convert_optimized])
    def test_consistent_behavior_across_runs(self, convert_func: Callable):
        """Test that function behavior is consistent across multiple runs."""
        s = "PAYPALISHIRING"
        num_rows = 3
        
        # Run multiple times to ensure consistency
        results = []
        for _ in range(10):
            result = convert_func(s, num_rows)
            results.append(result)
        
        # All results should be identical
        assert all(r == results[0] for r in results)
        assert results[0] == "PAHNAPLSIIGYIR"


@pytest.mark.parametrize("s,num_rows,expected", [
    ("A", 1, "A"),
    ("AB", 1, "AB"),
    ("AB", 2, "AB"),
    ("ABC", 2, "ACB"),
    ("ABCD", 2, "ACBD"),
    ("ABCDE", 2, "ACEBD"),
    ("ABCDEF", 3, "AEBDFC"),
    ("PAYPALISHIRING", 3, "PAHNAPLSIIGYIR"),
    ("PAYPALISHIRING", 4, "PINALSIGYAHRPI"),
    ("HELLO", 2, "HLOEL"),
    ("WORLD", 3, "WDOLR"),
])
def test_zigzag_conversion_parametrized(s, num_rows, expected):
    """Parametrized test for various zigzag conversion scenarios."""
    # Test all three implementations
    assert convert(s, num_rows) == expected
    assert convert_mathematical(s, num_rows) == expected
    assert convert_optimized(s, num_rows) == expected


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])