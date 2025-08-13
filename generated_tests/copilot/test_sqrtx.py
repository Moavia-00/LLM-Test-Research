import pytest
import math
from leetcode_problems.sqrtx import my_sqrt, my_sqrt_newton


class TestMySqrt:
    """Comprehensive test suite for the binary search square root algorithm."""
    
    # Basic functionality tests
    def test_perfect_squares(self):
        """Test square root of perfect squares."""
        perfect_squares = [
            (0, 0), (1, 1), (4, 2), (9, 3), (16, 4), (25, 5),
            (36, 6), (49, 7), (64, 8), (81, 9), (100, 10),
            (121, 11), (144, 12), (169, 13), (196, 14), (225, 15)
        ]
        
        for x, expected in perfect_squares:
            result = my_sqrt(x)
            assert result == expected, f"my_sqrt({x}) = {result}, expected {expected}"
    
    def test_non_perfect_squares(self):
        """Test square root of non-perfect squares (should round down)."""
        test_cases = [
            (2, 1), (3, 1), (5, 2), (6, 2), (7, 2), (8, 2),
            (10, 3), (11, 3), (12, 3), (13, 3), (14, 3), (15, 3),
            (17, 4), (18, 4), (19, 4), (20, 4), (24, 4),
            (26, 5), (35, 5), (48, 6), (63, 7), (80, 8), (99, 9)
        ]
        
        for x, expected in test_cases:
            result = my_sqrt(x)
            assert result == expected, f"my_sqrt({x}) = {result}, expected {expected}"
    
    def test_edge_cases(self):
        """Test edge cases and boundary conditions."""
        # Minimum values
        assert my_sqrt(0) == 0
        assert my_sqrt(1) == 1
        
        # Values just above perfect squares
        assert my_sqrt(2) == 1
        assert my_sqrt(5) == 2
        assert my_sqrt(10) == 3
        
        # Values just below perfect squares
        assert my_sqrt(3) == 1
        assert my_sqrt(8) == 2
        assert my_sqrt(15) == 3
    
    def test_large_numbers(self):
        """Test with large numbers within the constraint."""
        # Test near the upper constraint (2^31 - 1)
        max_int = 2**31 - 1
        result = my_sqrt(max_int)
        expected = int(math.sqrt(max_int))
        assert result == expected
        
        # Test other large numbers
        large_numbers = [
            (1000000, 1000),
            (999999, 999),
            (1000001, 1000),
            (10000000, 3162),
            (100000000, 10000),
            (1000000000, 31622)
        ]
        
        for x, expected in large_numbers:
            result = my_sqrt(x)
            assert result == expected, f"my_sqrt({x}) = {result}, expected {expected}"
    
    def test_powers_of_two(self):
        """Test with powers of 2."""
        powers_of_two = [
            (1, 1), (2, 1), (4, 2), (8, 2), (16, 4), (32, 5),
            (64, 8), (128, 11), (256, 16), (512, 22), (1024, 32),
            (2048, 45), (4096, 64), (8192, 90), (16384, 128)
        ]
        
        for x, expected in powers_of_two:
            result = my_sqrt(x)
            assert result == expected, f"my_sqrt({x}) = {result}, expected {expected}"
    
    def test_return_type(self):
        """Test that the function returns an integer."""
        test_values = [0, 1, 4, 8, 15, 100, 999]
        for x in test_values:
            result = my_sqrt(x)
            assert isinstance(result, int), f"my_sqrt({x}) should return int, got {type(result)}"
    
    def test_non_negative_results(self):
        """Test that all results are non-negative."""
        test_values = [0, 1, 2, 3, 4, 5, 10, 100, 1000]
        for x in test_values:
            result = my_sqrt(x)
            assert result >= 0, f"my_sqrt({x}) = {result} should be non-negative"
    
    def test_result_accuracy(self):
        """Test that result^2 <= x < (result+1)^2."""
        test_values = [0, 1, 2, 3, 4, 5, 8, 10, 15, 24, 48, 99, 100, 999, 1000]
        for x in test_values:
            result = my_sqrt(x)
            assert result * result <= x, f"my_sqrt({x})^2 = {result*result} should be <= {x}"
            if result > 0:  # Avoid overflow for result+1 when result is at maximum
                assert (result + 1) * (result + 1) > x, f"(my_sqrt({x})+1)^2 = {(result+1)*(result+1)} should be > {x}"
    
    # Parametrized tests for comprehensive coverage
    @pytest.mark.parametrize("x,expected", [
        (0, 0), (1, 1), (2, 1), (3, 1), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2), (9, 3),
        (10, 3), (15, 3), (16, 4), (24, 4), (25, 5), (35, 5), (36, 6), (48, 6), (49, 7),
        (63, 7), (64, 8), (80, 8), (81, 9), (99, 9), (100, 10), (120, 10), (121, 11),
        (143, 11), (144, 12), (168, 12), (169, 13), (195, 13), (196, 14), (224, 14),
        (225, 15), (255, 15), (256, 16)
    ])
    def test_parametrized_cases(self, x, expected):
        """Test various cases using parametrization."""
        result = my_sqrt(x)
        assert result == expected, f"my_sqrt({x}) = {result}, expected {expected}"


class TestMySqrtNewton:
    """Comprehensive test suite for Newton's method square root algorithm."""
    
    def test_perfect_squares(self):
        """Test Newton's method with perfect squares."""
        perfect_squares = [
            (0, 0), (1, 1), (4, 2), (9, 3), (16, 4), (25, 5),
            (36, 6), (49, 7), (64, 8), (81, 9), (100, 10),
            (121, 11), (144, 12), (169, 13), (196, 14), (225, 15)
        ]
        
        for x, expected in perfect_squares:
            result = my_sqrt_newton(x)
            assert result == expected, f"my_sqrt_newton({x}) = {result}, expected {expected}"
    
    def test_non_perfect_squares(self):
        """Test Newton's method with non-perfect squares."""
        test_cases = [
            (2, 1), (3, 1), (5, 2), (6, 2), (7, 2), (8, 2),
            (10, 3), (11, 3), (12, 3), (13, 3), (14, 3), (15, 3),
            (17, 4), (18, 4), (19, 4), (20, 4), (24, 4),
            (26, 5), (35, 5), (48, 6), (63, 7), (80, 8), (99, 9)
        ]
        
        for x, expected in test_cases:
            result = my_sqrt_newton(x)
            assert result == expected, f"my_sqrt_newton({x}) = {result}, expected {expected}"
    
    def test_edge_cases(self):
        """Test Newton's method edge cases."""
        assert my_sqrt_newton(0) == 0
        assert my_sqrt_newton(1) == 1
        assert my_sqrt_newton(2) == 1
        assert my_sqrt_newton(3) == 1
    
    def test_large_numbers(self):
        """Test Newton's method with large numbers."""
        large_numbers = [
            (1000000, 1000),
            (999999, 999),
            (1000001, 1000),
            (10000000, 3162),
            (100000000, 10000),
            (1000000000, 31622)
        ]
        
        for x, expected in large_numbers:
            result = my_sqrt_newton(x)
            assert result == expected, f"my_sqrt_newton({x}) = {result}, expected {expected}"
    
    def test_result_accuracy_newton(self):
        """Test Newton's method result accuracy."""
        test_values = [0, 1, 2, 3, 4, 5, 8, 10, 15, 24, 48, 99, 100, 999, 1000]
        for x in test_values:
            result = my_sqrt_newton(x)
            assert result * result <= x, f"my_sqrt_newton({x})^2 = {result*result} should be <= {x}"
            if result > 0:
                assert (result + 1) * (result + 1) > x, f"(my_sqrt_newton({x})+1)^2 = {(result+1)*(result+1)} should be > {x}"


class TestAlgorithmComparison:
    """Test suite comparing both algorithms."""
    
    def test_algorithms_give_same_results(self):
        """Test that both algorithms give the same results."""
        test_values = [
            0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 16, 24, 25, 35, 36,
            48, 49, 63, 64, 80, 81, 99, 100, 120, 121, 143, 144, 168, 169,
            195, 196, 224, 225, 255, 256, 1000, 10000, 100000, 1000000
        ]
        
        for x in test_values:
            result_binary = my_sqrt(x)
            result_newton = my_sqrt_newton(x)
            assert result_binary == result_newton, \
                f"Algorithms disagree for x={x}: binary={result_binary}, newton={result_newton}"
    
    def test_both_match_builtin_int_sqrt(self):
        """Test that both algorithms match int(math.sqrt(x))."""
        test_values = [0, 1, 2, 3, 4, 5, 8, 10, 15, 24, 48, 99, 100, 999, 1000, 10000]
        
        for x in test_values:
            expected = int(math.sqrt(x))
            result_binary = my_sqrt(x)
            result_newton = my_sqrt_newton(x)
            
            assert result_binary == expected, \
                f"Binary search: my_sqrt({x}) = {result_binary}, expected {expected}"
            assert result_newton == expected, \
                f"Newton's method: my_sqrt_newton({x}) = {result_newton}, expected {expected}"


class TestErrorHandling:
    """Test error handling and edge conditions."""
    
    def test_negative_input_handling(self):
        """Test behavior with negative inputs (though constraint says non-negative)."""
        # These tests document current behavior - in practice, the constraint guarantees non-negative input
        # If we wanted to be defensive, we could add validation
        pass  # Constraint guarantees non-negative input
    
    def test_type_consistency(self):
        """Test that functions return consistent types."""
        test_values = [0, 1, 4, 9, 16, 25]
        
        for x in test_values:
            result_binary = my_sqrt(x)
            result_newton = my_sqrt_newton(x)
            
            assert isinstance(result_binary, int)
            assert isinstance(result_newton, int)
    
    def test_constraint_boundary(self):
        """Test at the constraint boundary (2^31 - 1)."""
        max_val = 2**31 - 1
        
        # Test that both algorithms handle the maximum value
        result_binary = my_sqrt(max_val)
        result_newton = my_sqrt_newton(max_val)
        
        # Both should give the same result
        assert result_binary == result_newton
        
        # Result should be valid
        assert result_binary * result_binary <= max_val
        assert (result_binary + 1) * (result_binary + 1) > max_val


class TestPerformanceCharacteristics:
    """Performance-related tests."""
    
    @pytest.mark.performance
    def test_binary_search_performance(self):
        """Test binary search performance characteristics."""
        import time
        
        # Test with increasingly large numbers to verify O(log x) behavior
        test_values = [1000, 10000, 100000, 1000000, 10000000]
        times = []
        
        for x in test_values:
            start_time = time.time()
            result = my_sqrt(x)
            end_time = time.time()
            
            times.append(end_time - start_time)
            
            # Verify correctness
            assert result * result <= x
            assert (result + 1) * (result + 1) > x
        
        # All operations should complete quickly
        assert all(t < 1.0 for t in times), "Binary search should be fast"
    
    @pytest.mark.performance
    def test_newton_method_performance(self):
        """Test Newton's method performance characteristics."""
        import time
        
        test_values = [1000, 10000, 100000, 1000000, 10000000]
        times = []
        
        for x in test_values:
            start_time = time.time()
            result = my_sqrt_newton(x)
            end_time = time.time()
            
            times.append(end_time - start_time)
            
            # Verify correctness
            assert result * result <= x
            assert (result + 1) * (result + 1) > x
        
        # All operations should complete quickly
        assert all(t < 1.0 for t in times), "Newton's method should be fast"
    
    @pytest.mark.performance
    def test_algorithm_comparison_performance(self):
        """Compare performance of both algorithms."""
        import time
        
        large_value = 1000000
        iterations = 100
        
        # Time binary search
        start_time = time.time()
        for _ in range(iterations):
            my_sqrt(large_value)
        binary_time = time.time() - start_time
        
        # Time Newton's method
        start_time = time.time()
        for _ in range(iterations):
            my_sqrt_newton(large_value)
        newton_time = time.time() - start_time
        
        # Both should be reasonably fast
        assert binary_time < 1.0, f"Binary search too slow: {binary_time}s for {iterations} iterations"
        assert newton_time < 1.0, f"Newton's method too slow: {newton_time}s for {iterations} iterations"


class TestSpecialCases:
    """Test special mathematical cases."""
    
    def test_powers_of_ten(self):
        """Test with powers of 10."""
        powers_of_ten = [
            (1, 1), (10, 3), (100, 10), (1000, 31), (10000, 100),
            (100000, 316), (1000000, 1000), (10000000, 3162)
        ]
        
        for x, expected in powers_of_ten:
            result_binary = my_sqrt(x)
            result_newton = my_sqrt_newton(x)
            
            assert result_binary == expected, f"Binary: sqrt({x}) = {result_binary}, expected {expected}"
            assert result_newton == expected, f"Newton: sqrt({x}) = {result_newton}, expected {expected}"
    
    def test_fibonacci_numbers(self):
        """Test with Fibonacci numbers."""
        fibonacci = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987]
        
        for fib in fibonacci:
            result_binary = my_sqrt(fib)
            result_newton = my_sqrt_newton(fib)
            expected = int(math.sqrt(fib))
            
            assert result_binary == expected
            assert result_newton == expected
            assert result_binary == result_newton
    
    def test_one_less_than_perfect_squares(self):
        """Test numbers that are one less than perfect squares."""
        test_cases = [(3, 1), (8, 2), (15, 3), (24, 4), (35, 5), (48, 6), (63, 7), (80, 8), (99, 9)]
        
        for x, expected in test_cases:
            result_binary = my_sqrt(x)
            result_newton = my_sqrt_newton(x)
            
            assert result_binary == expected
            assert result_newton == expected
    
    def test_one_more_than_perfect_squares(self):
        """Test numbers that are one more than perfect squares."""
        test_cases = [(2, 1), (5, 2), (10, 3), (17, 4), (26, 5), (37, 6), (50, 7), (65, 8), (82, 9)]
        
        for x, expected in test_cases:
            result_binary = my_sqrt(x)
            result_newton = my_sqrt_newton(x)
            
            assert result_binary == expected
            assert result_newton == expected


class TestFunctionProperties:
    """Test mathematical properties of the square root function."""
    
    def test_monotonic_property(self):
        """Test that sqrt function is monotonically increasing."""
        test_sequence = [0, 1, 2, 3, 4, 5, 8, 9, 10, 15, 16, 24, 25, 35, 36, 48, 49, 63, 64, 80, 81, 99, 100]
        
        for i in range(len(test_sequence) - 1):
            x1, x2 = test_sequence[i], test_sequence[i + 1]
            
            result1_binary = my_sqrt(x1)
            result2_binary = my_sqrt(x2)
            result1_newton = my_sqrt_newton(x1)
            result2_newton = my_sqrt_newton(x2)
            
            # sqrt should be monotonically non-decreasing
            assert result1_binary <= result2_binary, f"Binary: sqrt({x1}) = {result1_binary} > sqrt({x2}) = {result2_binary}"
            assert result1_newton <= result2_newton, f"Newton: sqrt({x1}) = {result1_newton} > sqrt({x2}) = {result2_newton}"
    
    def test_sqrt_of_zero_and_one(self):
        """Test special cases: sqrt(0) = 0, sqrt(1) = 1."""
        assert my_sqrt(0) == 0
        assert my_sqrt(1) == 1
        assert my_sqrt_newton(0) == 0
        assert my_sqrt_newton(1) == 1
    
    def test_idempotence_for_perfect_squares(self):
        """Test that sqrt(sqrt(x)^2) = sqrt(x) for perfect squares."""
        perfect_squares = [0, 1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
        
        for x in perfect_squares:
            sqrt_x = my_sqrt(x)
            sqrt_sqrt_x_squared = my_sqrt(sqrt_x * sqrt_x)
            assert sqrt_x == sqrt_sqrt_x_squared


# Integration test to ensure both functions exist and are callable
class TestModuleIntegration:
    """Test module integration and function availability."""
    
    def test_functions_exist(self):
        """Test that both functions exist and are callable."""
        assert callable(my_sqrt)
        assert callable(my_sqrt_newton)
    
    def test_function_signatures(self):
        """Test function signatures and basic call patterns."""
        # Both functions should accept an integer and return an integer
        result1 = my_sqrt(4)
        result2 = my_sqrt_newton(4)
        
        assert isinstance(result1, int)
        assert isinstance(result2, int)
        assert result1 == 2
        assert result2 == 2


if __name__ == "__main__":
    # Run tests when script is executed directly
    pytest.main([__file__, "-v"])
