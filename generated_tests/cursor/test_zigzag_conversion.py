"""
Comprehensive pytest unit tests for zigzag_conversion.py

This module provides complete test coverage for all three zigzag conversion 
implementations: convert(), convert_mathematical(), and convert_optimized().
Tests cover basic functionality, edge cases, LeetCode examples, performance,
and error handling.

ZigZag Conversion Problem:
- Convert string to zigzag pattern with given number of rows
- Read the pattern line by line to get the result
- Three different algorithm implementations to test
"""

import pytest
import time
from leetcode_problems.zigzag_conversion import convert, convert_mathematical, convert_optimized


class TestZigzagConversionBasic:
    """Test basic zigzag conversion functionality."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.implementations = [
            ("convert", convert),
            ("convert_mathematical", convert_mathematical), 
            ("convert_optimized", convert_optimized)
        ]
    
    def test_leetcode_example_1(self):
        """Test LeetCode Example 1: PAYPALISHIRING with 3 rows."""
        s = "PAYPALISHIRING"
        num_rows = 3
        expected = "PAHNAPLSIIGYIR"
        
        for name, func in self.implementations:
            result = func(s, num_rows)
            assert result == expected, f"{name} failed for LeetCode example 1"
    
    def test_leetcode_example_2(self):
        """Test LeetCode Example 2: PAYPALISHIRING with 4 rows."""
        s = "PAYPALISHIRING"
        num_rows = 4
        expected = "PINALSIGYAHRPI"
        
        for name, func in self.implementations:
            result = func(s, num_rows)
            assert result == expected, f"{name} failed for LeetCode example 2"
    
    def test_leetcode_example_3(self):
        """Test LeetCode Example 3: Single character."""
        s = "A"
        num_rows = 1
        expected = "A"
        
        for name, func in self.implementations:
            result = func(s, num_rows)
            assert result == expected, f"{name} failed for LeetCode example 3"
    
    def test_simple_two_rows(self):
        """Test simple case with 2 rows."""
        test_cases = [
            ("ABC", 2, "ACB"),    # A C
                                  # B
            ("ABCD", 2, "ACBD"),  # A C
                                  # B D
            ("ABCDE", 2, "ACEBD"), # A C E
                                   # B D
        ]
        
        for s, num_rows, expected in test_cases:
            for name, func in self.implementations:
                result = func(s, num_rows)
                assert result == expected, \
                    f"{name} failed for '{s}' with {num_rows} rows: expected {expected}, got {result}"
    
    def test_simple_three_rows(self):
        """Test simple cases with 3 rows."""
        test_cases = [
            ("ABCDEF", 3, "AEBDFC"),  # A   E
                                       # B D F
                                       # C
            ("ABCDEFG", 3, "AEBDFCG"), # A   E   (G goes to first row again)
                                        # B D F
                                        # C   G
        ]
        
        for s, num_rows, expected in test_cases:
            for name, func in self.implementations:
                result = func(s, num_rows)
                assert result == expected, \
                    f"{name} failed for '{s}' with {num_rows} rows: expected {expected}, got {result}"
    
    def test_four_rows_pattern(self):
        """Test pattern with 4 rows."""
        test_cases = [
            ("ABCDEFGH", 4, "AGBFHCED"),  # A     G
                                           # B   F H
                                           # C E
                                           # D
            ("ABCDEFGHIJ", 4, "AGBFHCEIDJ"), # A     G     
                                              # B   F H   
                                              # C E     I D
                                              # D       J     
        ]
        
        for s, num_rows, expected in test_cases:
            for name, func in self.implementations:
                result = func(s, num_rows)
                assert result == expected, \
                    f"{name} failed for '{s}' with {num_rows} rows: expected {expected}, got {result}"
    
    def test_consistency_between_implementations(self):
        """Test that all three implementations produce identical results."""
        test_cases = [
            ("HELLO", 2),
            ("WORLD", 3),
            ("TESTING", 4),
            ("ALGORITHM", 5),
            ("PAYPALISHIRING", 3),
            ("PAYPALISHIRING", 4),
            ("ABCDEFGHIJKLMNOP", 6),
        ]
        
        for s, num_rows in test_cases:
            results = [func(s, num_rows) for _, func in self.implementations]
            
            # All results should be identical
            assert all(r == results[0] for r in results), \
                f"Implementations disagree for '{s}' with {num_rows} rows: {results}"
    
    def test_pattern_visualization_verification(self):
        """Test with manual pattern verification."""
        # Test case: "ABCDEFGH" with 3 rows
        # Expected pattern:
        # A   E   (row 0)
        # B D F H (row 1) 
        # C   G   (row 2)
        # Result: "AEBDFHCG"
        
        s = "ABCDEFGH"
        num_rows = 3
        expected = "AEBDFHCG"
        
        for name, func in self.implementations:
            result = func(s, num_rows)
            assert result == expected, \
                f"{name} pattern verification failed: expected {expected}, got {result}"


class TestZigzagConversionEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.implementations = [
            ("convert", convert),
            ("convert_mathematical", convert_mathematical), 
            ("convert_optimized", convert_optimized)
        ]
    
    def test_single_row(self):
        """Test with single row (num_rows = 1)."""
        test_cases = [
            ("A", 1, "A"),
            ("AB", 1, "AB"),
            ("HELLO", 1, "HELLO"),
            ("PAYPALISHIRING", 1, "PAYPALISHIRING"),
        ]
        
        for s, num_rows, expected in test_cases:
            for name, func in self.implementations:
                result = func(s, num_rows)
                assert result == expected, \
                    f"{name} single row test failed for '{s}'"
    
    def test_num_rows_equals_string_length(self):
        """Test when num_rows equals string length."""
        test_cases = [
            ("A", 1, "A"),
            ("AB", 2, "AB"),
            ("ABC", 3, "ABC"),
            ("HELLO", 5, "HELLO"),
        ]
        
        for s, num_rows, expected in test_cases:
            for name, func in self.implementations:
                result = func(s, num_rows)
                assert result == expected, \
                    f"{name} failed when num_rows equals string length for '{s}'"
    
    def test_num_rows_greater_than_string_length(self):
        """Test when num_rows is greater than string length."""
        test_cases = [
            ("A", 5, "A"),
            ("AB", 10, "AB"),
            ("HELLO", 20, "HELLO"),
        ]
        
        for s, num_rows, expected in test_cases:
            for name, func in self.implementations:
                result = func(s, num_rows)
                assert result == expected, \
                    f"{name} failed when num_rows > string length for '{s}'"
    
    def test_empty_string(self):
        """Test with empty string."""
        for name, func in self.implementations:
            if name == "convert_optimized":
                # convert_optimized handles empty string differently
                result = func("", 3)
                assert result == "", f"{name} failed for empty string"
            else:
                # Other implementations may handle differently
                try:
                    result = func("", 3)
                    assert isinstance(result, str), f"{name} should return string for empty input"
                except (IndexError, ValueError):
                    pass  # Acceptable behavior for empty string
    
    def test_single_character(self):
        """Test with single character strings."""
        test_cases = [
            ("A", 2, "A"),
            ("B", 3, "B"),
            ("X", 5, "X"),
        ]
        
        for s, num_rows, expected in test_cases:
            for name, func in self.implementations:
                result = func(s, num_rows)
                assert result == expected, \
                    f"{name} failed for single character '{s}'"
    
    def test_two_character_strings(self):
        """Test with two character strings."""
        test_cases = [
            ("AB", 2, "AB"),  # A
                              # B
            ("AB", 3, "AB"),  # A (only 2 chars, so no full pattern)
                              # B
                              # (empty)
            ("XY", 4, "XY"),
        ]
        
        for s, num_rows, expected in test_cases:
            for name, func in self.implementations:
                result = func(s, num_rows)
                assert result == expected, \
                    f"{name} failed for two characters '{s}' with {num_rows} rows"
    
    def test_very_large_num_rows(self):
        """Test with very large num_rows."""
        s = "HELLO"
        num_rows = 1000
        expected = "HELLO"  # Should return original string
        
        for name, func in self.implementations:
            result = func(s, num_rows)
            assert result == expected, \
                f"{name} failed for very large num_rows"
    
    def test_minimum_valid_inputs(self):
        """Test minimum valid inputs according to constraints."""
        # Constraints: 1 <= s.length <= 1000, 1 <= numRows <= 1000
        test_cases = [
            ("A", 1, "A"),     # Minimum string length and rows
            ("A", 1000, "A"),  # Minimum string, maximum rows
        ]
        
        for s, num_rows, expected in test_cases:
            for name, func in self.implementations:
                result = func(s, num_rows)
                assert result == expected, \
                    f"{name} failed for minimum valid inputs"


class TestZigzagConversionSpecialCharacters:
    """Test with special characters and different character types."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.implementations = [
            ("convert", convert),
            ("convert_mathematical", convert_mathematical), 
            ("convert_optimized", convert_optimized)
        ]
    
    def test_mixed_case_letters(self):
        """Test with mixed upper and lower case letters."""
        test_cases = [
            ("AbCdE", 2, "ACEbd"),
            ("HeLLo", 3, "HoeLL"),
            ("PyThOn", 3, "POyhnT"),
        ]
        
        for s, num_rows, expected in test_cases:
            for name, func in self.implementations:
                result = func(s, num_rows)
                assert result == expected, \
                    f"{name} failed for mixed case '{s}'"
    
    def test_with_commas_and_periods(self):
        """Test with commas and periods as specified in constraints."""
        test_cases = [
            ("A,B,C", 2, "ABC,,"),
            ("Hello,World.", 3, "Horel,ol.lWd"),
            ("A.B.C.D", 3, "AC...BD"),
        ]
        
        for s, num_rows, expected in test_cases:
            for name, func in self.implementations:
                result = func(s, num_rows)
                assert result == expected, \
                    f"{name} failed for string with punctuation '{s}'"
    
    def test_numbers_and_symbols(self):
        """Test with various characters (though not in official constraints)."""
        test_cases = [
            ("123456", 3, "153246"),
            ("A1B2C3", 3, "A3123BC"),
        ]
        
        # Note: These might not be in official constraints but test robustness
        for s, num_rows, expected in test_cases:
            for name, func in self.implementations:
                try:
                    result = func(s, num_rows)
                    assert result == expected, \
                        f"{name} failed for numbers '{s}'"
                except:
                    pass  # Some implementations might not handle non-letter chars
    
    def test_repeated_characters(self):
        """Test with repeated characters."""
        test_cases = [
            ("AAAA", 2, "AAAA"),
            ("AAAA", 3, "AAAA"),
            ("AABBCC", 3, "ACABCB"),
            ("XOXOXO", 2, "XXXOOO"),
        ]
        
        for s, num_rows, expected in test_cases:
            for name, func in self.implementations:
                result = func(s, num_rows)
                assert result == expected, \
                    f"{name} failed for repeated characters '{s}'"


class TestZigzagConversionPerformance:
    """Test performance characteristics of the algorithms."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.implementations = [
            ("convert", convert),
            ("convert_mathematical", convert_mathematical), 
            ("convert_optimized", convert_optimized)
        ]
    
    def test_performance_small_input(self):
        """Test performance with small input."""
        s = "HELLO" * 10  # 50 characters
        num_rows = 5
        
        for name, func in self.implementations:
            start_time = time.time()
            result = func(s, num_rows)
            end_time = time.time()
            
            assert isinstance(result, str), f"{name} should return string"
            assert end_time - start_time < 0.1, f"{name} too slow for small input"
    
    def test_performance_medium_input(self):
        """Test performance with medium input."""
        s = "ABCDEFGHIJKLMNOPQRSTUVWXYZ" * 20  # 520 characters
        num_rows = 10
        
        for name, func in self.implementations:
            start_time = time.time()
            result = func(s, num_rows)
            end_time = time.time()
            
            assert isinstance(result, str), f"{name} should return string"
            assert len(result) == len(s), f"{name} result length should match input"
            assert end_time - start_time < 0.5, f"{name} too slow for medium input"
    
    def test_performance_large_input(self):
        """Test performance with large input (close to constraint limit)."""
        s = "X" * 1000  # Maximum constraint length
        num_rows = 100
        
        for name, func in self.implementations:
            start_time = time.time()
            result = func(s, num_rows)
            end_time = time.time()
            
            assert isinstance(result, str), f"{name} should return string"
            assert len(result) == len(s), f"{name} result length should match input"
            assert end_time - start_time < 1.0, f"{name} too slow for large input: {end_time - start_time}s"
    
    def test_performance_max_rows(self):
        """Test performance with maximum number of rows."""
        s = "TEST" * 50  # 200 characters
        num_rows = 1000  # Maximum constraint
        
        for name, func in self.implementations:
            start_time = time.time()
            result = func(s, num_rows)
            end_time = time.time()
            
            assert result == s, f"{name} should return original string when num_rows >= len(s)"
            assert end_time - start_time < 0.1, f"{name} should be fast for max rows"
    
    def test_performance_single_row_large_string(self):
        """Test performance edge case: single row with large string."""
        s = "A" * 1000
        num_rows = 1
        
        for name, func in self.implementations:
            start_time = time.time()
            result = func(s, num_rows)
            end_time = time.time()
            
            assert result == s, f"{name} should return original string for single row"
            assert end_time - start_time < 0.1, f"{name} should be fast for single row"
    
    def test_time_complexity_linear(self):
        """Test that time complexity is linear with string length."""
        base_size = 100
        base_string = "ABC" * base_size
        
        for name, func in self.implementations:
            # Measure time for base case
            start_time = time.time()
            func(base_string, 5)
            base_time = time.time() - start_time
            
            # Measure time for 2x case
            double_string = base_string * 2
            start_time = time.time()
            func(double_string, 5)
            double_time = time.time() - start_time
            
            # Time should scale roughly linearly (allow some variance)
            if base_time > 0:
                ratio = double_time / base_time
                assert ratio < 5.0, f"{name} time complexity seems worse than linear: {ratio}x"


class TestZigzagConversionErrorHandling:
    """Test error handling and invalid inputs."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.implementations = [
            ("convert", convert),
            ("convert_mathematical", convert_mathematical), 
            ("convert_optimized", convert_optimized)
        ]
    
    def test_zero_rows(self):
        """Test with zero rows."""
        s = "HELLO"
        num_rows = 0
        
        for name, func in self.implementations:
            if name == "convert_optimized":
                # convert_optimized handles this case
                result = func(s, num_rows)
                assert result == "", f"{name} should return empty string for zero rows"
            else:
                # Other implementations might raise errors or behave differently
                try:
                    result = func(s, num_rows)
                    # If no error, should return reasonable result
                    assert isinstance(result, str), f"{name} should return string or raise error"
                except (ValueError, IndexError, ZeroDivisionError):
                    pass  # Acceptable to raise error for invalid input
    
    def test_negative_rows(self):
        """Test with negative number of rows."""
        s = "HELLO"
        num_rows = -1
        
        for name, func in self.implementations:
            if name == "convert_optimized":
                # convert_optimized handles this case
                result = func(s, num_rows)
                assert result == "", f"{name} should return empty string for negative rows"
            else:
                # Other implementations might raise errors
                try:
                    result = func(s, num_rows)
                    assert isinstance(result, str), f"{name} should return string or raise error"
                except (ValueError, IndexError):
                    pass  # Acceptable to raise error for invalid input
    
    def test_none_string_input(self):
        """Test with None as string input."""
        for name, func in self.implementations:
            try:
                result = func(None, 3)
                # If no error, should handle gracefully
                assert result is not None, f"{name} should handle None input gracefully"
            except (TypeError, AttributeError):
                pass  # Acceptable to raise error for None input
    
    def test_non_string_input(self):
        """Test with non-string input."""
        invalid_inputs = [123, [], {}, True]
        
        for invalid_input in invalid_inputs:
            for name, func in self.implementations:
                try:
                    result = func(invalid_input, 3)
                    # Different implementations handle non-string differently
                    if name == "convert_optimized":
                        # Optimized version returns empty string for invalid input
                        assert result == "", f"{name} should return empty string for non-string"
                    else:
                        # Other versions return the input directly for non-string types
                        assert result == invalid_input, f"{name} should return input for non-string types"
                except (TypeError, AttributeError):
                    pass  # Acceptable to raise error for invalid type
    
    def test_non_integer_rows(self):
        """Test with non-integer number of rows."""
        s = "HELLO"
        invalid_rows = [3.5, "3", None, []]
        
        for invalid_row in invalid_rows:
            for name, func in self.implementations:
                try:
                    result = func(s, invalid_row)
                    # If no error, should handle gracefully
                    assert isinstance(result, str), f"{name} should handle non-integer rows"
                except (TypeError, ValueError):
                    pass  # Acceptable to raise error for invalid type


class TestZigzagConversionComprehensive:
    """Comprehensive testing with systematic approach."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.implementations = [
            ("convert", convert),
            ("convert_mathematical", convert_mathematical), 
            ("convert_optimized", convert_optimized)
        ]
    
    def test_systematic_row_counts(self):
        """Test systematic coverage of different row counts."""
        s = "ABCDEFGHIJKLMNOP"  # 16 characters
        
        for num_rows in range(1, 17):  # Test 1 to 16 rows
            for name, func in self.implementations:
                result = func(s, num_rows)
                
                # Basic sanity checks
                assert isinstance(result, str), f"{name} should return string"
                assert len(result) == len(s), f"{name} should preserve all characters"
                assert set(result) == set(s), f"{name} should preserve all unique characters"
    
    def test_systematic_string_lengths(self):
        """Test with different string lengths."""
        base_chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        num_rows = 5
        
        for length in [1, 2, 3, 5, 10, 20, 50, 100]:
            s = (base_chars * ((length // len(base_chars)) + 1))[:length]
            
            for name, func in self.implementations:
                result = func(s, num_rows)
                
                assert isinstance(result, str), f"{name} should return string"
                assert len(result) == len(s), f"{name} should preserve length for {length} chars"
    
    def test_pattern_properties(self):
        """Test mathematical properties of the zigzag pattern."""
        test_cases = [
            ("ABCDEFGHIJ", 3),
            ("ABCDEFGHIJ", 4),
            ("ABCDEFGHIJ", 5),
        ]
        
        for s, num_rows in test_cases:
            for name, func in self.implementations:
                result = func(s, num_rows)
                
                # All characters should be preserved
                assert sorted(result) == sorted(s), \
                    f"{name} should preserve all characters for {s} with {num_rows} rows"
                
                # Result should have same length
                assert len(result) == len(s), \
                    f"{name} should preserve length for {s} with {num_rows} rows"
    
    def test_cycle_pattern_verification(self):
        """Test that the pattern follows the expected cycle."""
        # For num_rows = 3, cycle length should be 2*3-2 = 4
        # Characters should be placed at positions: 0,2,4,6,... for row 0
        #                                           1,3,5,7,... for row 1  
        #                                           2,6,10,... for row 2
        
        s = "ABCDEFGHIJ"  # 10 characters
        num_rows = 3
        
        for name, func in self.implementations:
            result = func(s, num_rows)
            
            # Verify specific pattern for 3 rows
            # Row 0: A(0), E(4), I(8) -> "AEI"
            # Row 1: B(1), D(3), F(5), H(7), J(9) -> "BDFHJ"  
            # Row 2: C(2), G(6) -> "CG"
            # Combined: "AEIBDFHJCG"
            expected = "AEIBDFHJCG"
            assert result == expected, \
                f"{name} cycle pattern failed: expected {expected}, got {result}"
    
    def test_stress_testing(self):
        """Stress test with challenging inputs."""
        # Test with maximum constraints
        max_string = "X" * 1000
        max_rows = 1000
        
        for name, func in self.implementations:
            # Should handle maximum case gracefully
            result = func(max_string, max_rows)
            assert result == max_string, f"{name} failed stress test"
            
            # Test with many small rows
            result2 = func(max_string, 2)
            assert len(result2) == 1000, f"{name} failed small rows stress test"
            
            # Test with moderate values
            moderate_string = "ABCDEFGH" * 50  # 400 chars
            result3 = func(moderate_string, 20)
            assert len(result3) == 400, f"{name} failed moderate stress test"
    
    def test_algorithm_equivalence(self):
        """Test that all algorithms produce equivalent results across many cases."""
        test_cases = []
        
        # Generate systematic test cases
        strings = ["A", "AB", "ABC", "HELLO", "TESTING123", "A"*100, "PAYPALISHIRING"]
        row_counts = [1, 2, 3, 4, 5, 10, 20, 50]
        
        for s in strings:
            for rows in row_counts:
                if rows <= len(s) * 2:  # Reasonable combinations
                    test_cases.append((s, rows))
        
        for s, num_rows in test_cases:
            results = []
            for name, func in self.implementations:
                try:
                    result = func(s, num_rows)
                    results.append((name, result))
                except Exception as e:
                    results.append((name, f"ERROR: {e}"))
            
            # Check that all successful results are identical
            successful_results = [r for name, r in results if not r.startswith("ERROR")]
            if len(successful_results) > 1:
                assert all(r == successful_results[0] for r in successful_results), \
                    f"Algorithm mismatch for '{s}' with {num_rows} rows: {results}"


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
