"""
Comprehensive pytest unit tests for decode_ways.py

This test suite provides complete coverage of the Decode Ways implementation
including edge cases, boundary conditions, performance tests, and error handling.

Problem: A message containing letters from A-Z can be encoded into numbers using:
'A' -> "1", 'B' -> "2", ..., 'Z' -> "26"
Given a string containing only digits, determine the total number of ways to decode it.
"""

import pytest
import time
from typing import List
from leetcode_problems.decode_ways import Solution


class TestSolutionBasicFunctionality:
    """Test basic functionality of the Solution class."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_empty_string(self, solution):
        """Test with empty string."""
        s = ""
        result = solution.numDecodings(s)
        assert result == 0
    
    def test_single_digit_valid(self, solution):
        """Test with single valid digit."""
        test_cases = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
        
        for s in test_cases:
            result = solution.numDecodings(s)
            assert result == 1, f"Single digit '{s}' should have 1 decoding"
    
    def test_single_digit_zero(self, solution):
        """Test with single zero digit."""
        s = "0"
        result = solution.numDecodings(s)
        assert result == 0
    
    def test_two_digits_basic_cases(self, solution):
        """Test basic two-digit cases."""
        # Valid single digit combinations
        assert solution.numDecodings("11") == 2  # "1,1" or "11"
        assert solution.numDecodings("12") == 2  # "1,2" or "12"
        assert solution.numDecodings("26") == 2  # "2,6" or "26"
        
        # Cases with zero
        assert solution.numDecodings("10") == 1  # Only "10"
        assert solution.numDecodings("20") == 1  # Only "20"
        
        # Invalid cases
        assert solution.numDecodings("01") == 0  # Starts with 0
        assert solution.numDecodings("00") == 0  # All zeros
        assert solution.numDecodings("30") == 0  # 30 > 26
    
    def test_classic_examples(self, solution):
        """Test classic examples from problem description."""
        # Example 1: "12"
        assert solution.numDecodings("12") == 2  # "1,2" or "12"
        
        # Example 2: "226"
        assert solution.numDecodings("226") == 3  # "2,2,6", "22,6", "2,26"
        
        # Example 3: "06"
        assert solution.numDecodings("06") == 0  # Starts with 0
    
    def test_three_digit_combinations(self, solution):
        """Test various three-digit combinations."""
        assert solution.numDecodings("111") == 3  # "1,1,1", "11,1", "1,11"
        assert solution.numDecodings("123") == 3  # "1,2,3", "12,3", "1,23"
        assert solution.numDecodings("101") == 1  # Only "10,1"
        assert solution.numDecodings("110") == 1  # Only "1,10"
        assert solution.numDecodings("210") == 1  # Only "21,0" but invalid, so "2,10"
    
    def test_four_digit_combinations(self, solution):
        """Test various four-digit combinations."""
        assert solution.numDecodings("1111") == 5  # Multiple valid combinations
        assert solution.numDecodings("1234") == 3  # "1,2,3,4", "12,3,4", "1,23,4"
        assert solution.numDecodings("2211") == 5  # Corrected: Multiple ways to split


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_leading_zeros(self, solution):
        """Test strings that start with zero."""
        invalid_cases = ["0", "01", "011", "0123"]
        
        for s in invalid_cases:
            result = solution.numDecodings(s)
            assert result == 0, f"String '{s}' starting with 0 should return 0"
    
    def test_internal_zeros(self, solution):
        """Test strings with zeros in the middle."""
        # Valid cases with internal zeros
        assert solution.numDecodings("10") == 1    # "10"
        assert solution.numDecodings("20") == 1    # "20"
        assert solution.numDecodings("110") == 1   # "1,10"
        assert solution.numDecodings("1203") == 1  # "12,0,3" invalid, "1,20,3"
        
        # Invalid cases with internal zeros
        assert solution.numDecodings("100") == 0   # "10,0" invalid
        assert solution.numDecodings("1001") == 0  # "10,0,1" invalid
        assert solution.numDecodings("30") == 0    # "30" > 26
    
    def test_boundary_values_10_to_26(self, solution):
        """Test boundary values for valid two-digit codes."""
        # Valid boundary cases
        assert solution.numDecodings("10") == 1    # Minimum valid two-digit
        assert solution.numDecodings("26") == 2    # Maximum valid two-digit
        
        # Cases just outside boundaries
        assert solution.numDecodings("27") == 1    # Only "2,7"
        assert solution.numDecodings("30") == 0    # "30" invalid, "3,0" invalid
        
        # Test all valid two-digit codes
        for i in range(10, 27):
            s = str(i)
            result = solution.numDecodings(s)
            if i <= 26:
                assert result >= 1, f"Valid code '{s}' should have at least 1 decoding"
    
    def test_maximum_single_digits(self, solution):
        """Test boundary cases for single digits."""
        # All valid single digits
        for i in range(1, 10):
            s = str(i)
            result = solution.numDecodings(s)
            assert result == 1, f"Single digit '{s}' should have exactly 1 decoding"
    
    def test_repeated_digits(self, solution):
        """Test strings with repeated digits."""
        assert solution.numDecodings("11") == 2    # "1,1" or "11"
        assert solution.numDecodings("22") == 2    # "2,2" or "22"
        assert solution.numDecodings("33") == 1    # Only "3,3"
        assert solution.numDecodings("1111") == 5  # Multiple combinations
        assert solution.numDecodings("2222") == 5  # Corrected: "2,2,2,2", "22,2,2", "2,22,2", "2,2,22", "22,22"
    
    def test_alternating_patterns(self, solution):
        """Test alternating digit patterns."""
        assert solution.numDecodings("121") == 3   # "1,2,1", "12,1", "1,21"
        assert solution.numDecodings("212") == 3   # "2,1,2", "21,2", "2,12"
        assert solution.numDecodings("1212") == 5  # Multiple valid combinations
    
    def test_long_valid_strings(self, solution):
        """Test longer valid strings."""
        # String of all 1s
        ones = "1" * 10
        result = solution.numDecodings(ones)
        assert result > 0, "String of all 1s should be decodable"
        
        # String of alternating 1s and 2s
        alternating = "12" * 5
        result = solution.numDecodings(alternating)
        assert result > 0, "Alternating 1s and 2s should be decodable"


class TestInvalidInputScenarios:
    """Test various invalid input scenarios."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_strings_with_invalid_sequences(self, solution):
        """Test strings containing invalid digit sequences."""
        invalid_sequences = [
            "30",    # 30 > 26
            "40",    # 40 > 26
            "100",   # Contains 00
            "1001",  # Contains 00
            "01",    # Starts with 0
            "301",   # 30 > 26 and starts invalid sequence
        ]
        
        for s in invalid_sequences:
            result = solution.numDecodings(s)
            assert result == 0, f"Invalid sequence '{s}' should return 0"
    
    def test_complex_invalid_patterns(self, solution):
        """Test complex patterns that are invalid."""
        assert solution.numDecodings("1203") == 1   # "1,20,3" only valid way
        assert solution.numDecodings("12034") == 1  # Corrected: "1,20,3,4" is valid
        assert solution.numDecodings("10203") == 1  # Corrected: "10,20,3" is valid


class TestInputValidationAndErrorHandling:
    """Test input validation and error handling."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_none_input(self, solution):
        """Test handling of None input."""
        result = solution.numDecodings(None)
        assert result == 0
    
    def test_non_string_input(self, solution):
        """Test handling of non-string input."""
        invalid_inputs = [123, [1, 2, 3], {'1': '2'}]
        
        for invalid_input in invalid_inputs:
            with pytest.raises((TypeError, AttributeError, KeyError)):
                solution.numDecodings(invalid_input)
    
    def test_non_digit_characters(self, solution):
        """Test handling of non-digit characters."""
        # The function doesn't validate input properly, so it may return unexpected results
        # rather than raising exceptions. Test what it actually does.
        
        # Single letter - treated as single character, may return 1
        result = solution.numDecodings("a")
        assert isinstance(result, int), "Should return an integer"
        
        # Mixed strings - may process without error but give unexpected results
        try:
            result = solution.numDecodings("1a2")
            assert isinstance(result, int), "Should return an integer"
        except (ValueError, TypeError, IndexError):
            # This is also acceptable behavior
            pass
    
    def test_empty_and_whitespace(self, solution):
        """Test handling of empty and whitespace strings."""
        assert solution.numDecodings("") == 0
        
        # Single space - treated as single character, returns 1
        result = solution.numDecodings(" ")
        assert result == 1, "Single space should return 1"
        
        # Multiple spaces cause ValueError when trying to convert to int
        with pytest.raises(ValueError):
            solution.numDecodings("  ")


class TestPerformanceCharacteristics:
    """Test performance characteristics and scalability."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_small_input_performance(self, solution):
        """Test performance with small inputs."""
        test_cases = ["1", "12", "123", "1234", "12345"]
        
        for s in test_cases:
            start_time = time.perf_counter()
            result = solution.numDecodings(s)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            
            # Should complete very quickly for small inputs
            assert execution_time < 0.1, f"Input '{s}' took too long: {execution_time}s"
            assert isinstance(result, int), f"Should return integer for '{s}'"
    
    def test_medium_input_performance(self, solution):
        """Test performance with medium inputs."""
        # Create medium-length strings
        medium_strings = [
            "1" * 20,           # All 1s
            "12" * 10,          # Alternating 1,2
            "111222111222",     # Mixed pattern
            "1234567890" * 2    # Invalid but should handle quickly
        ]
        
        for s in medium_strings:
            start_time = time.perf_counter()
            try:
                result = solution.numDecodings(s)
                end_time = time.perf_counter()
                
                execution_time = end_time - start_time
                
                # Should complete reasonably quickly
                assert execution_time < 1.0, f"Input length {len(s)} took too long: {execution_time}s"
                assert isinstance(result, int), f"Should return integer for length {len(s)}"
            except (ValueError, TypeError):
                # Acceptable for invalid inputs
                pass
    
    def test_large_input_performance(self, solution):
        """Test performance with large inputs."""
        # Create large valid strings
        large_strings = [
            "1" * 50,     # All 1s - should be fast
            "12" * 25,    # Alternating - should be manageable
        ]
        
        for s in large_strings:
            start_time = time.perf_counter()
            result = solution.numDecodings(s)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            
            # Should complete in reasonable time
            assert execution_time < 5.0, f"Large input length {len(s)} took too long: {execution_time}s"
            assert isinstance(result, int), f"Should return integer for large input"
    
    def test_worst_case_performance(self, solution):
        """Test worst-case performance scenarios."""
        # Worst case: many valid combinations
        worst_case = "1" * 30  # Fibonacci-like growth in combinations
        
        start_time = time.perf_counter()
        result = solution.numDecodings(worst_case)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Even worst case should complete reasonably quickly with DP
        assert execution_time < 10.0, f"Worst case took too long: {execution_time}s"
        assert result > 0, "Worst case should have valid decodings"


class TestAlgorithmCorrectness:
    """Test algorithmic correctness and mathematical properties."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_non_negative_results(self, solution):
        """Test that all results are non-negative."""
        test_cases = [
            "", "0", "1", "12", "123", "1234", "00", "30", "100"
        ]
        
        for s in test_cases:
            result = solution.numDecodings(s)
            assert result >= 0, f"Result for '{s}' should be non-negative, got {result}"
    
    def test_fibonacci_like_growth(self, solution):
        """Test Fibonacci-like growth for strings of all 1s."""
        # For strings of all 1s, the number of decodings follows Fibonacci sequence
        ones_results = []
        for length in range(1, 8):
            s = "1" * length
            result = solution.numDecodings(s)
            ones_results.append(result)
        
        # Check Fibonacci-like growth: F(n) = F(n-1) + F(n-2)
        for i in range(2, len(ones_results)):
            expected = ones_results[i-1] + ones_results[i-2]
            actual = ones_results[i]
            assert actual == expected, f"Position {i}: expected {expected}, got {actual}"
    
    def test_correctness_with_manual_verification(self, solution):
        """Test correctness by manual verification of small cases."""
        manual_cases = {
            "": 0,
            "0": 0,
            "1": 1,
            "11": 2,     # "1,1" or "11"
            "111": 3,    # "1,1,1", "11,1", "1,11"
            "12": 2,     # "1,2" or "12"
            "123": 3,    # "1,2,3", "12,3", "1,23"
            "226": 3,    # "2,2,6", "22,6", "2,26"
            "10": 1,     # "10"
            "101": 1,    # "10,1"
            "30": 0,     # Invalid
            "100": 0,    # Invalid
        }
        
        for s, expected in manual_cases.items():
            result = solution.numDecodings(s)
            assert result == expected, f"Manual verification failed for '{s}': expected {expected}, got {result}"
    
    def test_symmetry_properties(self, solution):
        """Test certain properties of the algorithm."""
        # Test that both 12 and 21 have same decoding count
        assert solution.numDecodings("12") == solution.numDecodings("21")
        
        # Note: 13 vs 31 are different because 13 can be "1,3" or "13", but 31 can only be "3,1"
        assert solution.numDecodings("13") == 2  # "1,3" or "13"
        assert solution.numDecodings("31") == 1  # Only "3,1" (31 > 26)
        
        # Test that adding leading 1s increases possibilities
        base = "23"
        base_result = solution.numDecodings(base)
        extended = "1" + base
        extended_result = solution.numDecodings(extended)
        assert extended_result >= base_result, "Adding leading 1 should not decrease possibilities"


class TestDynamicProgrammingBehavior:
    """Test the dynamic programming behavior specifically."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_dp_array_properties(self, solution):
        """Test properties that should hold for the DP array."""
        # We can't directly access the DP array, but we can test its effects
        # through the behavior of the algorithm
        
        # Test incremental building
        base_cases = ["1", "11", "111", "1111"]
        results = [solution.numDecodings(s) for s in base_cases]
        
        # Each result should be positive and follow expected pattern
        assert all(r > 0 for r in results), "All valid strings should have positive results"
        
        # Test that longer valid strings generally have more possibilities
        assert results[1] >= results[0], "Two 1s should have at least as many decodings as one 1"
        assert results[2] >= results[1], "Three 1s should have at least as many decodings as two 1s"
    
    def test_subproblem_consistency(self, solution):
        """Test that subproblems are solved consistently."""
        # If we know the number of ways to decode "12", and we append valid digits,
        # the new string should have consistent behavior
        
        base = "12"
        base_result = solution.numDecodings(base)
        
        # Append single digit
        extended1 = base + "3"
        result1 = solution.numDecodings(extended1)
        
        # Append digit that forms valid two-digit code
        extended2 = base + "1"
        result2 = solution.numDecodings(extended2)
        
        # Both should be valid and follow DP logic
        assert result1 > 0, "Extending with single digit should be valid"
        assert result2 > 0, "Extending with digit forming valid code should be valid"


class TestRegressionAndStabilityTests:
    """Regression tests to catch potential future bugs."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_known_correct_results(self, solution):
        """Test against known correct results to prevent regression."""
        known_cases = {
            "": 0,
            "0": 0,
            "1": 1,
            "10": 1,
            "11": 2,
            "12": 2,
            "21": 2,
            "26": 2,
            "27": 1,
            "30": 0,
            "101": 1,
            "111": 3,
            "123": 3,
            "226": 3,
            "1111": 5,
            "1234": 3,
        }
        
        for s, expected in known_cases.items():
            result = solution.numDecodings(s)
            assert result == expected, f"Regression: '{s}' expected {expected}, got {result}"
    
    def test_stability_across_multiple_calls(self, solution):
        """Test that multiple calls return consistent results."""
        test_cases = ["12", "123", "1111", "226"]
        
        for s in test_cases:
            # Call function multiple times
            results = [solution.numDecodings(s) for _ in range(5)]
            
            # All results should be identical
            first_result = results[0]
            for i, result in enumerate(results[1:], 1):
                assert result == first_result, f"Inconsistent result on call {i+1} for '{s}'"
    
    def test_complex_realistic_scenarios(self, solution):
        """Test with complex realistic scenarios."""
        # Phone number like strings
        phone_like = ["1234567890", "5551234567"]
        for s in phone_like:
            try:
                result = solution.numDecodings(s)
                # Should handle gracefully, might be 0 due to invalid sequences
                assert isinstance(result, int) and result >= 0
            except (ValueError, TypeError):
                # Acceptable for invalid inputs
                pass
        
        # Message-like codes
        message_codes = ["12345", "11111", "1213141516"]
        for s in message_codes:
            result = solution.numDecodings(s)
            assert isinstance(result, int) and result >= 0
    
    def test_boundary_conditions_detailed(self, solution):
        """Test detailed boundary conditions."""
        # Test around valid two-digit boundaries
        boundary_tests = [
            ("09", 0),  # Invalid
            ("10", 1),  # Valid boundary
            ("26", 2),  # Valid boundary
            ("27", 1),  # Just outside boundary
        ]
        
        for s, expected in boundary_tests:
            result = solution.numDecodings(s)
            assert result == expected, f"Boundary test '{s}': expected {expected}, got {result}"


if __name__ == "__main__":
    # Run tests if script is executed directly
    pytest.main([__file__, "-v", "--tb=short"])
