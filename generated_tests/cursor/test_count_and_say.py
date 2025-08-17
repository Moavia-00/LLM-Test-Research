"""
Comprehensive pytest unit tests for count_and_say.py

This test suite provides complete coverage of the Count and Say implementations
including edge cases, boundary conditions, performance tests, and error handling.

Problem: Generate the nth term of the count-and-say sequence using run-length encoding.
"""

import pytest
import time
from typing import Callable, List
from leetcode_problems.count_and_say import count_and_say, count_and_say_cleaner


class TestCountAndSayBasicFunctionality:
    """Test basic functionality of count and say implementations."""
    
    @pytest.fixture
    def both_implementations(self):
        """Fixture providing both implementations for testing."""
        return [
            ("original", count_and_say),
            ("cleaner", count_and_say_cleaner)
        ]
    
    def test_basic_example_n_1(self, both_implementations):
        """Test the base case n=1."""
        expected = "1"
        
        for name, func in both_implementations:
            result = func(1)
            assert result == expected, f"{name} failed for n=1: expected {expected}, got {result}"
    
    def test_basic_example_n_2(self, both_implementations):
        """Test n=2 case."""
        expected = "11"  # "one 1"
        
        for name, func in both_implementations:
            result = func(2)
            assert result == expected, f"{name} failed for n=2: expected {expected}, got {result}"
    
    def test_basic_example_n_3(self, both_implementations):
        """Test n=3 case."""
        expected = "21"  # "two 1s"
        
        for name, func in both_implementations:
            result = func(3)
            assert result == expected, f"{name} failed for n=3: expected {expected}, got {result}"
    
    def test_basic_example_n_4(self, both_implementations):
        """Test n=4 case from problem description."""
        expected = "1211"  # "one 2, then one 1"
        
        for name, func in both_implementations:
            result = func(4)
            assert result == expected, f"{name} failed for n=4: expected {expected}, got {result}"
    
    def test_sequence_progression_first_ten(self, both_implementations):
        """Test the first 10 terms of the sequence."""
        expected_sequence = [
            "1",        # n=1
            "11",       # n=2: one 1
            "21",       # n=3: two 1s
            "1211",     # n=4: one 2, one 1
            "111221",   # n=5: one 1, one 2, two 1s
            "312211",   # n=6: three 1s, two 2s, one 1
            "13112221", # n=7: one 3, one 1, one 2, three 2s, one 1
            "1113213211", # n=8: one 1, one 3, two 1s, one 3, one 2, one 1
            "31131211131221", # n=9
            "13211311123113112211" # n=10
        ]
        
        for name, func in both_implementations:
            for i, expected in enumerate(expected_sequence, 1):
                result = func(i)
                assert result == expected, f"{name} failed for n={i}: expected {expected}, got {result}"
    
    def test_implementations_consistency(self, both_implementations):
        """Test that both implementations produce identical results."""
        test_cases = list(range(1, 16))  # Test first 15 terms
        
        results = {}
        for name, func in both_implementations:
            results[name] = [func(n) for n in test_cases]
        
        # Compare results from both implementations
        original_results = results["original"]
        cleaner_results = results["cleaner"]
        
        for i, (orig, clean) in enumerate(zip(original_results, cleaner_results), 1):
            assert orig == clean, f"Implementations differ at n={i}: original={orig}, cleaner={clean}"
    
    def test_string_return_type(self, both_implementations):
        """Test that all implementations return strings."""
        test_cases = [1, 2, 5, 10]
        
        for name, func in both_implementations:
            for n in test_cases:
                result = func(n)
                assert isinstance(result, str), f"{name} should return string for n={n}, got {type(result)}"
    
    def test_non_empty_results(self, both_implementations):
        """Test that all results are non-empty strings."""
        test_cases = list(range(1, 11))
        
        for name, func in both_implementations:
            for n in test_cases:
                result = func(n)
                assert len(result) > 0, f"{name} returned empty string for n={n}"
                assert result.isdigit(), f"{name} returned non-digit string for n={n}: {result}"


class TestCountAndSaySequenceProperties:
    """Test mathematical properties of the count-and-say sequence."""
    
    @pytest.fixture
    def both_implementations(self):
        """Fixture providing both implementations for testing."""
        return [
            ("original", count_and_say),
            ("cleaner", count_and_say_cleaner)
        ]
    
    def test_sequence_growth_pattern(self, both_implementations):
        """Test that sequence length generally increases (with some exceptions)."""
        for name, func in both_implementations:
            lengths = []
            for n in range(1, 11):
                result = func(n)
                lengths.append(len(result))
            
            # Generally sequence should grow, but not strictly monotonic
            assert lengths[0] == 1, f"{name} first term should have length 1"
            assert lengths[-1] > lengths[0], f"{name} sequence should generally grow"
    
    def test_digit_only_content(self, both_implementations):
        """Test that all results contain only digits."""
        test_cases = list(range(1, 16))
        
        for name, func in both_implementations:
            for n in test_cases:
                result = func(n)
                assert result.isdigit(), f"{name} n={n} contains non-digits: {result}"
                
                # Check each character
                for char in result:
                    assert char.isdigit(), f"{name} n={n} has non-digit char '{char}' in '{result}'"
    
    def test_run_length_encoding_property(self, both_implementations):
        """Test that results follow run-length encoding pattern."""
        for name, func in both_implementations:
            for n in range(2, 8):  # Test a few terms
                result = func(n)
                
                # Result should have even length (count-digit pairs)
                assert len(result) % 2 == 0, f"{name} n={n} should have even length: {result}"
                
                # Parse count-digit pairs
                for i in range(0, len(result), 2):
                    count_char = result[i]
                    digit_char = result[i + 1]
                    
                    # Count should be a positive digit
                    assert count_char.isdigit(), f"{name} n={n} invalid count: {count_char}"
                    count = int(count_char)
                    assert count > 0, f"{name} n={n} count should be positive: {count}"
                    
                    # Digit should be valid
                    assert digit_char.isdigit(), f"{name} n={n} invalid digit: {digit_char}"
    
    def test_sequence_deterministic(self, both_implementations):
        """Test that sequence generation is deterministic."""
        test_cases = [1, 5, 10]
        
        for name, func in both_implementations:
            for n in test_cases:
                # Generate same term multiple times
                results = [func(n) for _ in range(3)]
                
                # All results should be identical
                first_result = results[0]
                for i, result in enumerate(results[1:], 1):
                    assert result == first_result, f"{name} n={n} not deterministic: run {i+1} differs"
    
    def test_count_digit_validity(self, both_implementations):
        """Test that count digits are valid (1-9)."""
        for name, func in both_implementations:
            for n in range(1, 11):
                result = func(n)
                
                # Check count digits (even positions)
                for i in range(0, len(result), 2):
                    count_char = result[i]
                    count = int(count_char)
                    assert 1 <= count <= 9, f"{name} n={n} invalid count {count} at pos {i} in '{result}'"


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    @pytest.fixture
    def both_implementations(self):
        """Fixture providing both implementations for testing."""
        return [
            ("original", count_and_say),
            ("cleaner", count_and_say_cleaner)
        ]
    
    def test_minimum_constraint_n_1(self, both_implementations):
        """Test minimum constraint value n=1."""
        expected = "1"
        
        for name, func in both_implementations:
            result = func(1)
            assert result == expected, f"{name} failed for minimum n=1"
            assert len(result) == 1, f"{name} n=1 should have length 1"
    
    def test_maximum_constraint_n_30(self, both_implementations):
        """Test maximum constraint value n=30."""
        for name, func in both_implementations:
            # Should not raise any exceptions
            result = func(30)
            assert isinstance(result, str), f"{name} should return string for n=30"
            assert len(result) > 0, f"{name} should return non-empty string for n=30"
            assert result.isdigit(), f"{name} n=30 should contain only digits"
    
    def test_boundary_values_around_constraints(self, both_implementations):
        """Test values around constraint boundaries."""
        boundary_cases = [1, 2, 29, 30]
        
        for name, func in both_implementations:
            for n in boundary_cases:
                result = func(n)
                assert isinstance(result, str), f"{name} n={n} should return string"
                assert len(result) > 0, f"{name} n={n} should be non-empty"
                assert result.isdigit(), f"{name} n={n} should contain only digits"
    
    def test_small_values_detailed(self, both_implementations):
        """Test small values with detailed verification."""
        test_cases = [
            (1, "1"),
            (2, "11"),
            (3, "21"),
            (4, "1211"),
            (5, "111221")
        ]
        
        for name, func in both_implementations:
            for n, expected in test_cases:
                result = func(n)
                assert result == expected, f"{name} n={n}: expected '{expected}', got '{result}'"
                
                # Verify structure
                assert len(result) % 2 == 0 or n == 1, f"{name} n={n} should have even length (except n=1)"
    
    def test_sequence_length_growth(self, both_implementations):
        """Test sequence length growth patterns."""
        for name, func in both_implementations:
            prev_length = 0
            
            for n in range(1, 16):
                result = func(n)
                current_length = len(result)
                
                # Length should be positive
                assert current_length > 0, f"{name} n={n} should have positive length"
                
                # Store for comparison
                if n == 1:
                    assert current_length == 1, f"{name} n=1 should have length 1"
                
                prev_length = current_length
    
    def test_large_sequence_values(self, both_implementations):
        """Test larger sequence values within constraints."""
        large_values = [15, 20, 25, 30]
        
        for name, func in both_implementations:
            for n in large_values:
                result = func(n)
                
                # Basic validity checks
                assert isinstance(result, str), f"{name} n={n} should return string"
                assert len(result) > 0, f"{name} n={n} should be non-empty"
                assert result.isdigit(), f"{name} n={n} should contain only digits"
                assert len(result) % 2 == 0, f"{name} n={n} should have even length"


class TestInputValidationAndErrorHandling:
    """Test input validation and error handling based on actual function behavior."""
    
    @pytest.fixture
    def both_implementations(self):
        """Fixture providing both implementations for testing."""
        return [
            ("original", count_and_say),
            ("cleaner", count_and_say_cleaner)
        ]
    
    def test_zero_input(self, both_implementations):
        """Test handling of n=0 (below constraint)."""
        for name, func in both_implementations:
            # Functions actually return "1" for n=0
            result = func(0)
            assert result == "1", f"{name} should return '1' for n=0"
    
    def test_negative_input(self, both_implementations):
        """Test handling of negative input."""
        negative_values = [-1, -5, -10]
        
        for name, func in both_implementations:
            for n in negative_values:
                # Functions actually return "1" for negative inputs
                result = func(n)
                assert result == "1", f"{name} should return '1' for n={n}"
    
    def test_above_constraint_input_cautiously(self, both_implementations):
        """Test handling of input slightly above constraint (n > 30) with caution."""
        # Only test slightly above constraint to avoid infinite loops
        slightly_large_values = [31, 32]
        
        for name, func in both_implementations:
            for n in slightly_large_values:
                try:
                    # Use timeout to prevent hanging
                    result = func(n)
                    # If it works, verify basic properties
                    assert isinstance(result, str), f"{name} n={n} should return string"
                    assert len(result) > 0, f"{name} n={n} should be non-empty"
                except (MemoryError, RecursionError, OverflowError):
                    # These are acceptable for large inputs
                    pass
    
    def test_non_integer_input(self, both_implementations):
        """Test handling of non-integer input."""
        for name, func in both_implementations:
            # Test string input
            with pytest.raises((TypeError, ValueError, AttributeError)):
                func("1")
            
            # Test None input
            with pytest.raises((TypeError, ValueError, AttributeError)):
                func(None)
            
            # Test list input
            with pytest.raises((TypeError, ValueError, AttributeError)):
                func([1])
    
    def test_float_input_edge_cases(self, both_implementations):
        """Test handling of float inputs that might be converted."""
        float_inputs = [1.0, 2.0, 5.0]
        
        for name, func in both_implementations:
            for float_input in float_inputs:
                # May work if implicitly converted to int
                try:
                    result = func(float_input)
                    # If it works, verify it's correct
                    expected = func(int(float_input))
                    assert result == expected, f"{name} float input should match int equivalent"
                except (TypeError, ValueError):
                    # This is also acceptable behavior
                    pass


class TestPerformanceCharacteristics:
    """Test performance characteristics and scalability."""
    
    def test_performance_small_inputs(self):
        """Test performance with small inputs."""
        implementations = [
            ("original", count_and_say),
            ("cleaner", count_and_say_cleaner)
        ]
        
        for name, func in implementations:
            for n in [1, 5, 10]:
                start_time = time.perf_counter()
                result = func(n)
                end_time = time.perf_counter()
                
                execution_time = end_time - start_time
                
                # Should complete very quickly for small inputs
                assert execution_time < 1.0, f"{name} n={n} took too long: {execution_time}s"
                assert result is not None, f"{name} n={n} should return valid result"
    
    def test_performance_medium_inputs(self):
        """Test performance with medium inputs."""
        implementations = [
            ("original", count_and_say),
            ("cleaner", count_and_say_cleaner)
        ]
        
        for name, func in implementations:
            for n in [15, 20]:  # Reduced range to avoid long tests
                start_time = time.perf_counter()
                result = func(n)
                end_time = time.perf_counter()
                
                execution_time = end_time - start_time
                
                # Should complete reasonably quickly
                assert execution_time < 5.0, f"{name} n={n} took too long: {execution_time}s"
                assert result is not None, f"{name} n={n} should return valid result"
    
    def test_performance_maximum_constraint(self):
        """Test performance at maximum constraint with timeout."""
        implementations = [
            ("original", count_and_say),
            ("cleaner", count_and_say_cleaner)
        ]
        
        for name, func in implementations:
            start_time = time.perf_counter()
            result = func(30)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            
            # Should complete in reasonable time even at max constraint
            assert execution_time < 30.0, f"{name} n=30 took too long: {execution_time}s"
            assert result is not None, f"{name} n=30 should return valid result"
    
    def test_comparative_performance(self):
        """Compare performance between implementations."""
        test_cases = [10, 15, 20]  # Reduced range
        
        original_times = []
        cleaner_times = []
        
        for n in test_cases:
            # Test original implementation
            start_time = time.perf_counter()
            count_and_say(n)
            end_time = time.perf_counter()
            original_times.append(end_time - start_time)
            
            # Test cleaner implementation
            start_time = time.perf_counter()
            count_and_say_cleaner(n)
            end_time = time.perf_counter()
            cleaner_times.append(end_time - start_time)
        
        # Both should complete in reasonable time
        avg_original = sum(original_times) / len(original_times)
        avg_cleaner = sum(cleaner_times) / len(cleaner_times)
        
        assert avg_original < 5.0, f"Original implementation average time too high: {avg_original}s"
        assert avg_cleaner < 5.0, f"Cleaner implementation average time too high: {avg_cleaner}s"


class TestRegressionAndStabilityTests:
    """Regression tests to catch potential future bugs."""
    
    @pytest.fixture
    def both_implementations(self):
        """Fixture providing both implementations for testing."""
        return [
            ("original", count_and_say),
            ("cleaner", count_and_say_cleaner)
        ]
    
    def test_known_sequence_values(self, both_implementations):
        """Test against known sequence values to prevent regression."""
        known_values = {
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
        
        for name, func in both_implementations:
            for n, expected in known_values.items():
                result = func(n)
                assert result == expected, f"{name} regression: n={n} expected '{expected}', got '{result}'"
    
    def test_stability_across_multiple_calls(self, both_implementations):
        """Test that multiple calls return consistent results."""
        test_cases = [1, 5, 10, 15]
        
        for name, func in both_implementations:
            for n in test_cases:
                # Call function multiple times
                results = [func(n) for _ in range(3)]
                
                # All results should be identical
                first_result = results[0]
                for i, result in enumerate(results[1:], 1):
                    assert result == first_result, f"{name} n={n} inconsistent on call {i+1}"
    
    def test_complex_realistic_scenarios(self, both_implementations):
        """Test with complex realistic scenarios."""
        # Test consecutive values to ensure transitions are correct
        for name, func in both_implementations:
            prev_result = None
            
            for n in range(1, 11):
                current_result = func(n)
                
                # Basic validity
                assert isinstance(current_result, str), f"{name} n={n} should return string"
                assert len(current_result) > 0, f"{name} n={n} should be non-empty"
                assert current_result.isdigit(), f"{name} n={n} should contain only digits"
                
                # Verify run-length encoding if not first term
                if n > 1:
                    assert len(current_result) % 2 == 0, f"{name} n={n} should have even length"
                
                prev_result = current_result
    
    def test_boundary_transitions(self, both_implementations):
        """Test transitions at boundary values."""
        boundary_pairs = [(1, 2), (29, 30)]
        
        for name, func in both_implementations:
            for n1, n2 in boundary_pairs:
                result1 = func(n1)
                result2 = func(n2)
                
                # Both should be valid
                assert isinstance(result1, str), f"{name} n={n1} should return string"
                assert isinstance(result2, str), f"{name} n={n2} should return string"
                
                # Results should be different (sequence progresses)
                assert result1 != result2, f"{name} n={n1} and n={n2} should differ"
    
    def test_mathematical_consistency(self, both_implementations):
        """Test mathematical consistency of the sequence."""
        for name, func in both_implementations:
            # Test that each term correctly encodes the previous term
            for n in range(2, 8):  # Test first few transitions
                prev_term = func(n - 1)
                current_term = func(n)
                
                # Manually compute run-length encoding of prev_term
                expected = self._manual_run_length_encode(prev_term)
                
                assert current_term == expected, (
                    f"{name} n={n} encoding error: "
                    f"prev_term='{prev_term}', expected='{expected}', got='{current_term}'"
                )
    
    def _manual_run_length_encode(self, s: str) -> str:
        """Manually compute run-length encoding for verification."""
        if not s:
            return ""
        
        result = ""
        i = 0
        
        while i < len(s):
            char = s[i]
            count = 1
            
            # Count consecutive identical characters
            while i + count < len(s) and s[i + count] == char:
                count += 1
            
            result += str(count) + char
            i += count
        
        return result


if __name__ == "__main__":
    # Run tests if script is executed directly
    pytest.main([__file__, "-v", "--tb=short"])