"""
Comprehensive pytest unit tests for count_and_say.py

Tests cover:
- All code paths and branches
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Cross-validation between different implementations
"""

import pytest
import time
from leetcode_problems.count_and_say import (
    count_and_say,
    count_and_say_cleaner
)


class TestCountAndSay:
    """Test cases for the main count_and_say function."""
    
    def test_base_case_n_equals_1(self):
        """Test base case where n = 1."""
        assert count_and_say(1) == "1"
    
    def test_n_equals_2(self):
        """Test n = 2 case."""
        assert count_and_say(2) == "11"  # "one 1"
    
    def test_n_equals_3(self):
        """Test n = 3 case."""
        assert count_and_say(3) == "21"  # "two 1s"
    
    def test_n_equals_4(self):
        """Test n = 4 case (LeetCode example)."""
        assert count_and_say(4) == "1211"  # "one 2, one 1"
    
    def test_n_equals_5(self):
        """Test n = 5 case."""
        assert count_and_say(5) == "111221"  # "one 1, one 2, two 1s"
    
    def test_n_equals_6(self):
        """Test n = 6 case."""
        assert count_and_say(6) == "312211"  # "three 1s, two 2s, one 1"
    
    def test_sequence_progression(self):
        """Test the first several terms of the sequence."""
        expected_sequence = [
            "1",        # n=1
            "11",       # n=2
            "21",       # n=3
            "1211",     # n=4
            "111221",   # n=5
            "312211",   # n=6
            "13112221", # n=7
            "1113213211" # n=8
        ]
        
        for i, expected in enumerate(expected_sequence, 1):
            assert count_and_say(i) == expected
    
    def test_medium_values(self):
        """Test medium values within constraints."""
        # Test n=10
        result_10 = count_and_say(10)
        assert isinstance(result_10, str)
        assert len(result_10) > 0
        assert all(c.isdigit() for c in result_10)
        
        # Test n=15
        result_15 = count_and_say(15)
        assert isinstance(result_15, str)
        assert len(result_15) > 0
        assert all(c.isdigit() for c in result_15)


class TestCountAndSayCleaner:
    """Test cases for the cleaner implementation."""
    
    def test_cleaner_base_case(self):
        """Test cleaner implementation base case."""
        assert count_and_say_cleaner(1) == "1"
    
    def test_cleaner_small_values(self):
        """Test cleaner implementation with small values."""
        assert count_and_say_cleaner(2) == "11"
        assert count_and_say_cleaner(3) == "21"
        assert count_and_say_cleaner(4) == "1211"
    
    def test_cleaner_medium_values(self):
        """Test cleaner implementation with medium values."""
        result = count_and_say_cleaner(10)
        assert isinstance(result, str)
        assert len(result) > 0
        assert all(c.isdigit() for c in result)


class TestCrossValidation:
    """Cross-validate both implementations produce same results."""
    
    @pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 20])
    def test_both_implementations_agree(self, n):
        """Verify both implementations return same result."""
        result1 = count_and_say(n)
        result2 = count_and_say_cleaner(n)
        
        assert result1 == result2
        assert isinstance(result1, str)
        assert isinstance(result2, str)
        assert len(result1) > 0
        assert len(result2) > 0


class TestBoundaryConditions:
    """Test boundary conditions and constraints."""
    
    def test_minimum_constraint_value(self):
        """Test minimum value per constraints (n=1)."""
        assert count_and_say(1) == "1"
        assert count_and_say_cleaner(1) == "1"
    
    def test_maximum_constraint_value(self):
        """Test maximum value per constraints (n=30)."""
        result1 = count_and_say(30)
        result2 = count_and_say_cleaner(30)
        
        assert isinstance(result1, str)
        assert isinstance(result2, str)
        assert result1 == result2
        assert len(result1) > 0
        assert all(c.isdigit() for c in result1)
    
    def test_near_maximum_values(self):
        """Test values near the maximum constraint."""
        for n in [25, 28, 29]:
            result = count_and_say(n)
            assert isinstance(result, str)
            assert len(result) > 0
            assert all(c.isdigit() for c in result)


class TestStringProperties:
    """Test properties of the generated strings."""
    
    def test_result_contains_only_digits(self):
        """Test that results contain only digits."""
        for n in range(1, 11):
            result = count_and_say(n)
            assert all(c.isdigit() for c in result)
    
    def test_result_non_empty(self):
        """Test that results are never empty."""
        for n in range(1, 11):
            result = count_and_say(n)
            assert len(result) > 0
    
    def test_result_starts_with_digit(self):
        """Test that results start with a digit."""
        for n in range(1, 11):
            result = count_and_say(n)
            assert result[0].isdigit()
    
    def test_result_even_length_pattern(self):
        """Test that results follow count-digit pattern (even length for n>1)."""
        for n in range(2, 11):
            result = count_and_say(n)
            # Should have even length (count, digit pairs)
            assert len(result) % 2 == 0
    
    def test_valid_count_digit_pairs(self):
        """Test that results have valid count-digit pairs."""
        for n in range(2, 8):  # Test smaller values for efficiency
            result = count_and_say(n)
            
            # Check pairs
            for i in range(0, len(result), 2):
                count_char = result[i]
                digit_char = result[i + 1]
                
                # Count should be a positive digit
                assert count_char.isdigit()
                assert int(count_char) > 0
                
                # Digit should be a digit
                assert digit_char.isdigit()


class TestSequenceGrowth:
    """Test growth properties of the sequence."""
    
    def test_sequence_length_growth(self):
        """Test that sequence length generally increases."""
        lengths = []
        for n in range(1, 11):
            result = count_and_say(n)
            lengths.append(len(result))
        
        # Generally increasing (with possible exceptions)
        assert lengths[0] == 1  # n=1 should be "1"
        assert lengths[1] == 2  # n=2 should be "11"
        assert lengths[-1] > lengths[0]  # Should grow overall
    
    def test_no_leading_zeros(self):
        """Test that results don't have leading zeros."""
        for n in range(1, 11):
            result = count_and_say(n)
            assert not result.startswith('0')
    
    def test_exponential_growth_bound(self):
        """Test that sequence doesn't grow too quickly."""
        for n in range(1, 21):
            result = count_and_say(n)
            # Should not grow exponentially fast
            assert len(result) < 10 ** n  # Very loose upper bound


class TestPerformance:
    """Performance tests for the algorithms."""
    
    def test_performance_small_values(self):
        """Test performance with small values."""
        start_time = time.time()
        for n in range(1, 11):
            count_and_say(n)
        end_time = time.time()
        
        assert end_time - start_time < 1.0  # Should be very fast
    
    def test_performance_medium_values(self):
        """Test performance with medium values."""
        start_time = time.time()
        result = count_and_say(20)
        end_time = time.time()
        
        assert isinstance(result, str)
        assert end_time - start_time < 1.0  # Should complete quickly
    
    def test_performance_large_values(self):
        """Test performance with large values."""
        start_time = time.time()
        result = count_and_say(25)
        end_time = time.time()
        
        assert isinstance(result, str)
        assert end_time - start_time < 5.0  # Should complete in reasonable time
    
    def test_performance_comparison(self):
        """Compare performance between implementations."""
        n = 15
        
        # Test original implementation
        start_time = time.time()
        result1 = count_and_say(n)
        time1 = time.time() - start_time
        
        # Test cleaner implementation
        start_time = time.time()
        result2 = count_and_say_cleaner(n)
        time2 = time.time() - start_time
        
        assert result1 == result2
        assert time1 < 1.0
        assert time2 < 1.0


class TestAlgorithmCorrectness:
    """Test algorithm correctness and run-length encoding."""
    
    def test_run_length_encoding_correctness(self):
        """Test that run-length encoding is applied correctly."""
        # Manual verification of small cases
        assert count_and_say(1) == "1"
        
        # "1" -> "one 1" -> "11"
        assert count_and_say(2) == "11"
        
        # "11" -> "two 1s" -> "21"
        assert count_and_say(3) == "21"
        
        # "21" -> "one 2, one 1" -> "1211"
        assert count_and_say(4) == "1211"
    
    def test_consecutive_character_counting(self):
        """Test that consecutive characters are counted correctly."""
        # This tests the internal logic by checking known patterns
        result_5 = count_and_say(5)  # Should be "111221"
        
        # Verify the structure: "111221" means "three 1s, two 2s, one 1"
        assert result_5 == "111221"
        
        # Check that it correctly encodes the pattern
        result_6 = count_and_say(6)  # Should be "312211"
        assert result_6 == "312211"
    
    def test_no_zero_counts(self):
        """Test that counts are never zero."""
        for n in range(1, 11):
            result = count_and_say(n)
            
            # Check all count positions (even indices for n>1)
            if n > 1:
                for i in range(0, len(result), 2):
                    count = int(result[i])
                    assert count > 0
    
    def test_iterative_construction(self):
        """Test that each term is built from the previous term."""
        prev_result = "1"
        
        for n in range(2, 8):
            current_result = count_and_say(n)
            
            # Verify current result is RLE of previous result
            reconstructed = self.apply_rle(prev_result)
            assert current_result == reconstructed
            
            prev_result = current_result
    
    def apply_rle(self, s):
        """Helper to apply run-length encoding to a string."""
        if not s:
            return ""
        
        result = ""
        i = 0
        
        while i < len(s):
            char = s[i]
            count = 1
            
            while i + count < len(s) and s[i + count] == char:
                count += 1
            
            result += str(count) + char
            i += count
        
        return result


class TestErrorHandling:
    """Test error handling and edge cases."""
    
    def test_zero_input(self):
        """Test behavior with zero input."""
        try:
            result = count_and_say(0)
            # If no exception, should handle gracefully
            assert isinstance(result, str)
        except (ValueError, IndexError):
            # It's acceptable to raise an error for invalid input
            pass
    
    def test_negative_input(self):
        """Test behavior with negative input."""
        try:
            result = count_and_say(-1)
            # If no exception, should handle gracefully
            assert isinstance(result, str)
        except (ValueError, IndexError):
            # It's acceptable to raise an error for invalid input
            pass
    
    def test_very_large_input(self):
        """Test behavior with input beyond constraints."""
        try:
            result = count_and_say(50)
            # If no exception, should handle gracefully
            assert isinstance(result, str)
        except (ValueError, MemoryError, RecursionError):
            # It's acceptable to raise an error for very large input
            pass
    
    def test_non_integer_input(self):
        """Test behavior with non-integer input."""
        try:
            result = count_and_say("not an int")
            # If no exception, should handle gracefully
            assert isinstance(result, str)
        except (TypeError, ValueError):
            # It's acceptable to raise an error for invalid input
            pass


class TestSpecialCases:
    """Test special cases and patterns."""
    
    def test_single_digit_patterns(self):
        """Test patterns that result in single digit repetitions."""
        # These tests verify specific patterns in the sequence
        result_7 = count_and_say(7)
        assert isinstance(result_7, str)
        assert len(result_7) > 0
        assert all(c.isdigit() for c in result_7)
    
    def test_long_runs_handling(self):
        """Test handling of long runs of identical digits."""
        # The sequence naturally creates various run lengths
        for n in range(1, 11):
            result = count_and_say(n)
            
            # Verify structure is maintained
            if n > 1:
                assert len(result) % 2 == 0
                
                # Check all count-digit pairs
                for i in range(0, len(result), 2):
                    count = int(result[i])
                    digit = result[i + 1]
                    
                    assert 1 <= count <= 9  # Reasonable count range
                    assert digit.isdigit()
    
    def test_pattern_stability(self):
        """Test that patterns don't become unstable."""
        # Verify that the sequence doesn't contain invalid patterns
        for n in range(1, 11):
            result = count_and_say(n)
            
            # Should not contain '0' as a count
            if n > 1:
                for i in range(0, len(result), 2):
                    assert result[i] != '0'
    
    def test_deterministic_behavior(self):
        """Test that function is deterministic."""
        # Multiple calls should return same result
        for n in range(1, 11):
            result1 = count_and_say(n)
            result2 = count_and_say(n)
            assert result1 == result2


class TestMathematicalProperties:
    """Test mathematical properties of the sequence."""
    
    def test_sequence_uniqueness(self):
        """Test that each term in sequence is unique."""
        results = []
        for n in range(1, 11):
            result = count_and_say(n)
            assert result not in results
            results.append(result)
    
    def test_digit_frequency_properties(self):
        """Test properties of digit frequencies."""
        for n in range(1, 8):  # Test smaller range for efficiency
            result = count_and_say(n)
            
            # Count digit frequencies
            digit_counts = {}
            for char in result:
                digit_counts[char] = digit_counts.get(char, 0) + 1
            
            # Should have reasonable distribution
            assert len(digit_counts) > 0
    
    def test_no_infinite_loops(self):
        """Test that algorithm terminates for all valid inputs."""
        # This is implicitly tested by other tests, but explicitly verify
        for n in range(1, 21):
            result = count_and_say(n)
            assert isinstance(result, str)
            assert len(result) < 10000  # Reasonable upper bound


if __name__ == "__main__":
    pytest.main([__file__, "-v"])