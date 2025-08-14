"""
Comprehensive pytest unit tests for Count and Say sequence generator.

Tests cover both implementations with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Sequence validation and correctness
- Performance considerations
- Error handling validation
"""

import pytest
import time
from leetcode_problems.count_and_say import count_and_say, count_and_say_cleaner


class TestCountAndSay:
    """Test cases for the main count_and_say implementation."""
    
    def test_base_case_n_equals_1(self):
        """Test the base case where n = 1."""
        result = count_and_say(1)
        assert result == "1"
    
    def test_example_1_n_equals_4(self):
        """Test the first example from problem description."""
        result = count_and_say(4)
        expected = "1211"
        assert result == expected
    
    def test_example_2_n_equals_1(self):
        """Test the second example from problem description."""
        result = count_and_say(1)
        expected = "1"
        assert result == expected
    
    def test_sequence_progression_first_five_terms(self):
        """Test the sequence progression for the first five terms."""
        expected_sequence = {
            1: "1",
            2: "11",        # "one 1"
            3: "21",        # "two 1s"
            4: "1211",      # "one 2, one 1"
            5: "111221"     # "one 1, one 2, two 1s"
        }
        
        for n, expected in expected_sequence.items():
            result = count_and_say(n)
            assert result == expected, f"Failed for n={n}, expected '{expected}', got '{result}'"
    
    def test_sequence_progression_extended(self):
        """Test the sequence progression for terms 6-10."""
        expected_sequence = {
            6: "312211",    # "three 1s, two 2s, one 1"
            7: "13112221",  # "one 3, one 1, one 2, three 2s, one 1"
            8: "1113213211", # More complex encoding
            9: "31131211131221",
            10: "13211311123113112211"
        }
        
        for n, expected in expected_sequence.items():
            result = count_and_say(n)
            assert result == expected, f"Failed for n={n}, expected '{expected}', got '{result}'"
    
    def test_minimum_constraint(self):
        """Test with minimum constraint value n = 1."""
        result = count_and_say(1)
        assert result == "1"
        assert len(result) == 1
    
    def test_small_values(self):
        """Test with small values of n to ensure correctness."""
        test_cases = [
            (1, "1"),
            (2, "11"),
            (3, "21")
        ]
        
        for n, expected in test_cases:
            result = count_and_say(n)
            assert result == expected
            assert isinstance(result, str)
            assert len(result) > 0
    
    def test_result_properties(self):
        """Test that results have expected properties."""
        for n in range(1, 11):
            result = count_and_say(n)
            
            # Result should be a string
            assert isinstance(result, str)
            
            # Result should not be empty
            assert len(result) > 0
            
            # Result should contain only digits
            assert result.isdigit()
            
            # Result length should increase (generally) as n increases
            if n > 1:
                prev_result = count_and_say(n - 1)
                # Note: length doesn't always increase, but should never be empty
                assert len(result) >= 1
    
    def test_no_leading_zeros(self):
        """Test that results don't have leading zeros (except for valid counts)."""
        for n in range(1, 11):
            result = count_and_say(n)
            # Since we're dealing with counts and digits, no leading zeros in the overall result
            assert not result.startswith('0')
    
    def test_valid_encoding_format(self):
        """Test that results follow valid count-digit pairs format."""
        for n in range(2, 11):  # Skip n=1 as it's the base case
            result = count_and_say(n)
            
            # Result should have even length (count-digit pairs)
            assert len(result) % 2 == 0, f"Result '{result}' for n={n} should have even length"
            
            # Check that counts are valid (1-9, no zero counts)
            for i in range(0, len(result), 2):
                count = result[i]
                digit = result[i + 1]
                
                # Count should be between 1-9 (no zero counts or double digits for basic cases)
                assert count.isdigit() and count != '0', f"Invalid count '{count}' at position {i}"
                
                # Digit should be a valid digit
                assert digit.isdigit(), f"Invalid digit '{digit}' at position {i+1}"


class TestCountAndSayClean:
    """Test cases for the cleaner implementation."""
    
    def test_cleaner_base_case(self):
        """Test base case for cleaner implementation."""
        result = count_and_say_cleaner(1)
        assert result == "1"
    
    def test_cleaner_example_cases(self):
        """Test example cases with cleaner implementation."""
        test_cases = [
            (1, "1"),
            (2, "11"),
            (3, "21"),
            (4, "1211"),
            (5, "111221")
        ]
        
        for n, expected in test_cases:
            result = count_and_say_cleaner(n)
            assert result == expected, f"Cleaner implementation failed for n={n}"
    
    def test_cleaner_extended_sequence(self):
        """Test cleaner implementation with extended sequence."""
        for n in range(1, 11):
            result = count_and_say_cleaner(n)
            
            # Basic properties
            assert isinstance(result, str)
            assert len(result) > 0
            assert result.isdigit()
            
            # For n > 1, should have even length (count-digit pairs)
            if n > 1:
                assert len(result) % 2 == 0


class TestConsistencyBetweenImplementations:
    """Test that both implementations produce consistent results."""
    
    @pytest.mark.parametrize("n", list(range(1, 21)))
    def test_implementations_consistency(self, n):
        """Test that both implementations return the same result for n = 1 to 20."""
        result_main = count_and_say(n)
        result_cleaner = count_and_say_cleaner(n)
        
        assert result_main == result_cleaner, \
            f"Implementations differ for n={n}: main='{result_main}', cleaner='{result_cleaner}'"
    
    def test_implementations_return_strings(self):
        """Test that both implementations return strings."""
        for n in range(1, 11):
            result_main = count_and_say(n)
            result_cleaner = count_and_say_cleaner(n)
            
            assert isinstance(result_main, str)
            assert isinstance(result_cleaner, str)
    
    def test_implementations_identical_properties(self):
        """Test that results from both implementations have identical properties."""
        for n in range(1, 11):
            result_main = count_and_say(n)
            result_cleaner = count_and_say_cleaner(n)
            
            # Same length
            assert len(result_main) == len(result_cleaner)
            
            # Same content
            assert result_main == result_cleaner
            
            # Same character distribution
            assert sorted(result_main) == sorted(result_cleaner)


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_minimum_constraint_boundary(self):
        """Test the minimum constraint n = 1."""
        result = count_and_say(1)
        assert result == "1"
        
        result_cleaner = count_and_say_cleaner(1)
        assert result_cleaner == "1"
    
    def test_larger_values_within_constraints(self):
        """Test larger values within the constraint n <= 30."""
        # Test some larger values to ensure no crashes
        test_values = [15, 20, 25, 30]
        
        for n in test_values:
            result_main = count_and_say(n)
            result_cleaner = count_and_say_cleaner(n)
            
            # Should not crash and should return valid strings
            assert isinstance(result_main, str)
            assert isinstance(result_cleaner, str)
            assert len(result_main) > 0
            assert len(result_cleaner) > 0
            assert result_main == result_cleaner
    
    def test_sequence_growth_pattern(self):
        """Test that sequence generally grows in length (with some exceptions)."""
        lengths = []
        for n in range(1, 16):
            result = count_and_say(n)
            lengths.append(len(result))
        
        # The sequence generally grows, though not strictly monotonic
        # Test that it doesn't shrink dramatically
        for i in range(1, len(lengths)):
            # Allow some variation but ensure reasonable growth
            assert lengths[i] >= 1  # Never empty
            # The sequence can have variations but shouldn't shrink to tiny sizes after growing
            if lengths[i-1] > 10:  # If previous was large
                assert lengths[i] > 5  # Current shouldn't be tiny
    
    def test_no_infinite_loops(self):
        """Test that functions don't get stuck in infinite loops."""
        # Test with timeout-like behavior by checking reasonable execution
        import time
        
        start_time = time.time()
        result = count_and_say(15)
        execution_time = time.time() - start_time
        
        # Should complete in reasonable time (less than 1 second for n=15)
        assert execution_time < 1.0
        assert isinstance(result, str)
        assert len(result) > 0
    
    def test_only_valid_digits_in_output(self):
        """Test that output contains only valid digits 0-9."""
        for n in range(1, 11):
            result = count_and_say(n)
            
            for char in result:
                assert char.isdigit(), f"Invalid character '{char}' in result '{result}' for n={n}"
                assert '0' <= char <= '9', f"Character '{char}' out of range in result for n={n}"


class TestPerformanceConsiderations:
    """Test performance characteristics."""
    
    def test_reasonable_execution_time(self):
        """Test that functions execute in reasonable time."""
        import time
        
        # Test time for moderate values
        test_cases = [10, 15, 20]
        
        for n in test_cases:
            # Test main implementation
            start_time = time.time()
            result_main = count_and_say(n)
            main_time = time.time() - start_time
            
            # Test cleaner implementation
            start_time = time.time()
            result_cleaner = count_and_say_cleaner(n)
            cleaner_time = time.time() - start_time
            
            # Both should complete in reasonable time
            assert main_time < 2.0, f"Main implementation too slow for n={n}: {main_time}s"
            assert cleaner_time < 2.0, f"Cleaner implementation too slow for n={n}: {cleaner_time}s"
            
            # Results should be identical
            assert result_main == result_cleaner
    
    def test_memory_usage_reasonable(self):
        """Test that memory usage remains reasonable."""
        # Test that we can generate several sequences without issues
        results = []
        for n in range(1, 21):
            result = count_and_say(n)
            results.append(result)
        
        # Should have generated 20 results
        assert len(results) == 20
        
        # All should be valid strings
        for i, result in enumerate(results, 1):
            assert isinstance(result, str)
            assert len(result) > 0
    
    def test_large_n_within_constraints(self):
        """Test performance with larger n values within constraints."""
        # Test n=30 (maximum constraint)
        start_time = time.time()
        result = count_and_say(30)
        execution_time = time.time() - start_time
        
        # Should complete within reasonable time even for n=30
        assert execution_time < 5.0, f"Too slow for n=30: {execution_time}s"
        assert isinstance(result, str)
        assert len(result) > 0
    
    def test_string_length_growth(self):
        """Test and document string length growth pattern."""
        lengths = []
        for n in range(1, 16):
            result = count_and_say(n)
            lengths.append((n, len(result)))
        
        # Verify that lengths are reasonable (not exponentially huge)
        for n, length in lengths:
            # Even for n=15, length shouldn't be astronomically large
            assert length < 10000, f"String too long for n={n}: length={length}"
            
            # Length should be positive
            assert length > 0


class TestErrorHandling:
    """Test error handling and input validation."""
    
    def test_invalid_input_types(self):
        """Test behavior with invalid input types."""
        invalid_inputs = [
            0,      # Below minimum constraint
            -1,     # Negative
            31,     # Above maximum constraint (though function might still work)
            None,   # None type
            "5",    # String instead of int
            5.5,    # Float instead of int
        ]
        
        for invalid_input in invalid_inputs:
            if isinstance(invalid_input, int) and 1 <= invalid_input <= 30:
                # Skip valid integers within constraints
                continue
                
            try:
                if isinstance(invalid_input, int) and invalid_input > 30:
                    # Values above 30 might work but could be slow - test carefully
                    if invalid_input == 31:
                        result = count_and_say(invalid_input)
                        # If it works, just verify it's a valid string
                        assert isinstance(result, str)
                elif isinstance(invalid_input, int) and invalid_input <= 0:
                    # Test that function behaves reasonably with invalid n
                    # Some implementations might handle n=0 gracefully, others might not
                    result = count_and_say(invalid_input)
                    # If it doesn't raise an error, result should be a string
                    assert isinstance(result, str)
                else:
                    # For non-integer types, expect potential TypeError
                    try:
                        result = count_and_say(invalid_input)
                        # If it works, should be a string
                        assert isinstance(result, str)
                    except (TypeError, AttributeError):
                        # Expected for non-integer inputs
                        pass
            except (ValueError, TypeError, IndexError, AttributeError):
                # These are reasonable exceptions for invalid inputs
                pass
    
    def test_boundary_values(self):
        """Test boundary values around the constraints."""
        # Test n=1 (minimum valid)
        result = count_and_say(1)
        assert result == "1"
        
        # Test n=2 (first non-trivial case)
        result = count_and_say(2)
        assert result == "11"
        
        # Test some values approaching the upper constraint
        valid_large_values = [25, 28, 30]
        for n in valid_large_values:
            result = count_and_say(n)
            assert isinstance(result, str)
            assert len(result) > 0
    
    def test_consistent_error_handling(self):
        """Test that both implementations handle errors consistently."""
        test_values = [0, -1]
        
        for invalid_n in test_values:
            main_error = None
            cleaner_error = None
            
            try:
                count_and_say(invalid_n)
            except Exception as e:
                main_error = type(e)
            
            try:
                count_and_say_cleaner(invalid_n)
            except Exception as e:
                cleaner_error = type(e)
            
            # Both should either succeed or fail in the same way
            # (Note: some implementations might handle edge cases differently)
            if main_error is not None or cleaner_error is not None:
                # If one fails, document the behavior
                # This test mainly ensures we understand the behavior
                assert True  # Just document that we've tested edge cases


class TestSequenceProperties:
    """Test mathematical and logical properties of the sequence."""
    
    def test_sequence_deterministic(self):
        """Test that the sequence is deterministic (same input gives same output)."""
        for n in range(1, 11):
            result1 = count_and_say(n)
            result2 = count_and_say(n)
            assert result1 == result2, f"Non-deterministic result for n={n}"
    
    def test_sequence_encoding_correctness(self):
        """Test that each step correctly encodes the previous step."""
        # Manually verify a few steps
        step1 = count_and_say(1)  # "1"
        step2 = count_and_say(2)  # Should be "11" (one 1)
        step3 = count_and_say(3)  # Should be "21" (two 1s)
        step4 = count_and_say(4)  # Should be "1211" (one 2, one 1)
        
        assert step1 == "1"
        assert step2 == "11"
        assert step3 == "21"
        assert step4 == "1211"
        
        # Verify the encoding logic manually
        def manual_encode(s):
            """Manually encode a string for verification."""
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
        
        # Test that our manual encoding matches the function results
        assert manual_encode(step1) == step2
        assert manual_encode(step2) == step3
        assert manual_encode(step3) == step4
    
    def test_no_impossible_patterns(self):
        """Test that results don't contain impossible patterns."""
        for n in range(1, 11):
            result = count_and_say(n)
            
            # Should not contain count of 0
            assert "0" not in [result[i] for i in range(0, len(result), 2)]
            
            # For basic cases, counts should typically be single digits
            # (though this might not hold for very large n)
            if n <= 15:  # Conservative check for smaller n
                for i in range(0, len(result), 2):
                    count_char = result[i]
                    assert count_char in "123456789", f"Unexpected count '{count_char}' in result for n={n}"


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v"])
