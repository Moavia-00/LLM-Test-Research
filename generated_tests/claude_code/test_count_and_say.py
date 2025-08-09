"""
Comprehensive pytest unit tests for count_and_say.py

Tests both implementations of the count-and-say sequence with complete
coverage of all code paths, edge cases, and boundary conditions.
"""

import pytest
import time
from leetcode_problems.count_and_say import count_and_say, count_and_say_cleaner


class TestCountAndSayBasic:
    """Test basic functionality and known sequence values."""
    
    def test_base_case_n_equals_1(self):
        """Test base case: n=1 should return '1'."""
        assert count_and_say(1) == "1"
    
    def test_n_equals_2(self):
        """Test n=2: should return '11' (one 1)."""
        assert count_and_say(2) == "11"
    
    def test_n_equals_3(self):
        """Test n=3: should return '21' (two 1s)."""
        assert count_and_say(3) == "21"
    
    def test_n_equals_4(self):
        """Test n=4: should return '1211' (one 2, one 1)."""
        assert count_and_say(4) == "1211"
    
    def test_n_equals_5(self):
        """Test n=5: should return '111221' (one 1, one 2, two 1s)."""
        assert count_and_say(5) == "111221"
    
    def test_n_equals_6(self):
        """Test n=6: should return '312211' (three 1s, two 2s, one 1)."""
        assert count_and_say(6) == "312211"
    
    def test_known_sequence_values(self):
        """Test several known values in the sequence."""
        expected = {
            1: "1",
            2: "11", 
            3: "21",
            4: "1211",
            5: "111221",
            6: "312211",
            7: "13112221",
            8: "1113213211",
            9: "31131211131221",
            10: "13211311123113112211"
        }
        
        for n, expected_result in expected.items():
            assert count_and_say(n) == expected_result, f"Failed for n={n}"


class TestCountAndSayCleanerBasic:
    """Test basic functionality of the cleaner implementation."""
    
    def test_base_case_n_equals_1(self):
        """Test base case: n=1 should return '1'."""
        assert count_and_say_cleaner(1) == "1"
    
    def test_n_equals_2(self):
        """Test n=2: should return '11' (one 1)."""
        assert count_and_say_cleaner(2) == "11"
    
    def test_n_equals_3(self):
        """Test n=3: should return '21' (two 1s)."""
        assert count_and_say_cleaner(3) == "21"
    
    def test_n_equals_4(self):
        """Test n=4: should return '1211' (one 2, one 1)."""
        assert count_and_say_cleaner(4) == "1211"
    
    def test_known_sequence_values(self):
        """Test several known values in the sequence."""
        expected = {
            1: "1",
            2: "11", 
            3: "21",
            4: "1211",
            5: "111221",
            6: "312211",
            7: "13112221",
            8: "1113213211",
            9: "31131211131221",
            10: "13211311123113112211"
        }
        
        for n, expected_result in expected.items():
            assert count_and_say_cleaner(n) == expected_result, f"Failed for n={n}"


class TestBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    def test_minimum_input_n_equals_1(self):
        """Test minimum valid input n=1."""
        assert count_and_say(1) == "1"
        assert count_and_say_cleaner(1) == "1"
    
    def test_maximum_constraint_n_equals_30(self):
        """Test maximum constraint n=30."""
        result1 = count_and_say(30)
        result2 = count_and_say_cleaner(30)
        
        # Both should produce the same result
        assert result1 == result2
        
        # Result should be non-empty string
        assert isinstance(result1, str)
        assert len(result1) > 0
        
        # Should only contain digits
        assert result1.isdigit()
    
    def test_large_values_within_constraint(self):
        """Test large values within the constraint (n <= 30)."""
        test_values = [25, 28, 29, 30]
        
        for n in test_values:
            result1 = count_and_say(n)
            result2 = count_and_say_cleaner(n)
            
            assert result1 == result2, f"Implementations differ for n={n}"
            assert isinstance(result1, str)
            assert len(result1) > 0
            assert result1.isdigit()


class TestImplementationConsistency:
    """Test that both implementations produce identical results."""
    
    @pytest.mark.parametrize("n", range(1, 16))
    def test_implementations_match_small_values(self, n):
        """Test that both implementations produce identical results for n=1 to 15."""
        result1 = count_and_say(n)
        result2 = count_and_say_cleaner(n)
        assert result1 == result2, f"Implementations differ for n={n}"
    
    def test_implementations_match_boundary_values(self):
        """Test implementation consistency at boundary values."""
        boundary_values = [1, 2, 29, 30]
        
        for n in boundary_values:
            result1 = count_and_say(n)
            result2 = count_and_say_cleaner(n)
            assert result1 == result2, f"Implementations differ for n={n}"


class TestSequenceProperties:
    """Test mathematical properties of the count-and-say sequence."""
    
    def test_sequence_only_contains_digits(self):
        """Test that all sequence values only contain digits."""
        for n in range(1, 11):
            result = count_and_say(n)
            assert result.isdigit(), f"n={n} produced non-digit result: {result}"
    
    def test_sequence_length_increases(self):
        """Test that sequence length generally increases (with some exceptions)."""
        lengths = []
        for n in range(1, 11):
            result = count_and_say(n)
            lengths.append(len(result))
        
        # Generally increasing trend (though not strictly)
        assert lengths[9] > lengths[0]  # n=10 longer than n=1
        assert lengths[4] > lengths[1]  # n=5 longer than n=2
    
    def test_no_digit_greater_than_three_in_early_sequence(self):
        """Test that early sequence terms don't contain digits > 3."""
        # This is a known property of the count-and-say sequence
        for n in range(1, 8):
            result = count_and_say(n)
            for char in result:
                assert char in '123', f"n={n} contains digit > 3: {result}"
    
    def test_even_length_property(self):
        """Test that all sequence values (except n=1) have even length."""
        for n in range(2, 11):
            result = count_and_say(n)
            assert len(result) % 2 == 0, f"n={n} has odd length: {len(result)}"


class TestEdgeCasesAndPatterns:
    """Test specific patterns and edge cases in the algorithm."""
    
    def test_consecutive_character_counting(self):
        """Test that consecutive identical characters are counted correctly."""
        # Test a scenario where we have multiple consecutive characters
        n = 6  # "312211" - has consecutive 1s and 2s
        result = count_and_say(6)
        assert result == "312211"
        
        # Next iteration should correctly count the consecutive characters
        result_7 = count_and_say(7)
        # "312211" -> "13112221" (one 3, one 1, two 2s, two 1s)
        assert result_7 == "13112221"
    
    def test_single_character_segments(self):
        """Test handling of single character segments."""
        # n=3 gives "21" which has single character segments
        result = count_and_say(3)
        assert result == "21"
        
        # Next should be "1211" (one 2, one 1)
        result_4 = count_and_say(4)
        assert result_4 == "1211"
    
    def test_alternating_pattern(self):
        """Test sequences with alternating patterns."""
        # "1211" (n=4) has alternating pattern: 1,2,1,1
        result = count_and_say(4)
        assert result == "1211"
        
        # Should become "111221" (one 1, one 2, two 1s)
        result_5 = count_and_say(5)
        assert result_5 == "111221"


class TestPerformance:
    """Test performance characteristics and efficiency."""
    
    def test_reasonable_execution_time_for_large_n(self):
        """Test that execution completes in reasonable time for large n."""
        start_time = time.time()
        result = count_and_say(25)
        end_time = time.time()
        
        # Should complete within 1 second for n=25
        assert end_time - start_time < 1.0
        assert isinstance(result, str)
        assert len(result) > 0
    
    def test_memory_efficiency(self):
        """Test that the algorithm doesn't consume excessive memory."""
        # For n=20, result should be manageable (not exponentially large)
        result = count_and_say(20)
        
        # Result should be less than 10000 characters
        assert len(result) < 10000
        assert isinstance(result, str)
    
    @pytest.mark.parametrize("implementation", [count_and_say, count_and_say_cleaner])
    def test_performance_comparison(self, implementation):
        """Test performance of both implementations."""
        start_time = time.time()
        result = implementation(20)
        end_time = time.time()
        
        # Both should complete quickly
        assert end_time - start_time < 1.0
        assert isinstance(result, str)
        assert len(result) > 0


class TestErrorHandling:
    """Test error handling and input validation."""
    
    def test_zero_input_handling(self):
        """Test behavior with n=0 (outside constraint but worth testing)."""
        # Both functions should handle this gracefully
        # Based on the constraint, n should be >= 1, but let's see behavior
        try:
            result1 = count_and_say(0)
            result2 = count_and_say_cleaner(0)
            # If no exception, results should be consistent
            assert result1 == result2
        except (ValueError, IndexError, RecursionError):
            # Either function may raise an exception for invalid input
            pass
    
    def test_negative_input_handling(self):
        """Test behavior with negative input."""
        try:
            result1 = count_and_say(-1)
            result2 = count_and_say_cleaner(-1)
            assert result1 == result2
        except (ValueError, IndexError, RecursionError):
            pass
    
    def test_large_input_beyond_constraint(self):
        """Test behavior with input beyond constraint (n > 30)."""
        # Test n=31 (just beyond constraint)
        try:
            result1 = count_and_say(31)
            result2 = count_and_say_cleaner(31)
            assert result1 == result2
            assert isinstance(result1, str)
        except (RecursionError, MemoryError):
            # May fail due to memory/recursion limits
            pass


class TestSpecificAlgorithmPaths:
    """Test specific code paths in the algorithms."""
    
    def test_first_implementation_loop_paths(self):
        """Test different paths through the first implementation's loops."""
        # Test when index_i != index_j (line 57 condition)
        result = count_and_say(3)  # "21" - exercises this path
        assert result == "21"
        
        # Test the final count > 0 condition (line 65)
        result = count_and_say(2)  # "11" - exercises final segment handling
        assert result == "11"
    
    def test_cleaner_implementation_loop_paths(self):
        """Test different paths through the cleaner implementation's loops."""
        # Test consecutive character counting (line 97-98)
        result = count_and_say_cleaner(5)  # "111221" has consecutive 1s
        assert result == "111221"
        
        # Test single character handling
        result = count_and_say_cleaner(3)  # "21" - single chars
        assert result == "21"
    
    def test_inner_loop_boundary_conditions(self):
        """Test boundary conditions in inner loops."""
        # Test when we reach end of string in inner loop
        for n in range(1, 8):
            result1 = count_and_say(n)
            result2 = count_and_say_cleaner(n)
            assert result1 == result2
            
            # Verify string properties
            assert len(result1) > 0
            assert result1.isdigit()


class TestRegressionTests:
    """Regression tests for specific scenarios that might cause issues."""
    
    def test_string_building_correctness(self):
        """Test that string building works correctly in both implementations."""
        # Test a case that exercises string concatenation thoroughly
        result = count_and_say(6)  # "312211"
        expected = "312211"
        assert result == expected
        
        # Verify each character is correct
        assert result[0] == '3'  # count of 1s
        assert result[1] == '1'  # the character
        assert result[2] == '2'  # count of 2s  
        assert result[3] == '2'  # the character
        assert result[4] == '1'  # count of 1s
        assert result[5] == '1'  # the character
    
    def test_index_management(self):
        """Test that index management works correctly."""
        # Test progression through sequence to ensure indices are managed properly
        sequence = []
        for n in range(1, 8):
            result = count_and_say(n)
            sequence.append(result)
        
        expected_sequence = ["1", "11", "21", "1211", "111221", "312211", "13112221"]
        assert sequence == expected_sequence
    
    def test_count_accuracy(self):
        """Test that character counting is accurate."""
        # Test specific cases where counting could be error-prone
        result = count_and_say(5)  # "111221" - three 1s, two 2s, one 1
        assert result == "111221"
        
        # Verify the next iteration counts correctly
        result_6 = count_and_say(6)  # Should be "312211"
        assert result_6 == "312211"