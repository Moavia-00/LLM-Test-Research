"""
Comprehensive pytest unit tests for sqrtx.py

This test suite provides complete coverage of all functions with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Robust assertions for bug detection
- Performance validation
- Error handling verification
- Mathematical correctness validation
- Large number handling within constraint limits

Tests cover multiple square root implementations:
1. Binary search approach (my_sqrt)
2. Newton's method approach (my_sqrt_newton)
3. Linear search approach (for validation)
4. Bit manipulation approach
5. Built-in math.sqrt (for verification)
"""

import pytest
import time
import math
from typing import List, Tuple
from leetcode_problems.sqrtx import my_sqrt, my_sqrt_newton


class EnhancedSqrtImplementations:
    """Enhanced sqrt implementations for comprehensive testing."""
    
    @staticmethod
    def sqrt_linear_search(x: int) -> int:
        """
        Linear search approach for finding square root.
        
        Time complexity: O(sqrt(x))
        Space complexity: O(1)
        
        Note: Only efficient for small numbers, used for validation.
        """
        if x < 2:
            return x
        
        for i in range(1, x + 1):
            if i * i == x:
                return i
            elif i * i > x:
                return i - 1
        
        return 0  # Should never reach here for valid input
    
    @staticmethod
    def sqrt_bit_manipulation(x: int) -> int:
        """
        Bit manipulation approach for finding square root.
        
        Time complexity: O(log x)
        Space complexity: O(1)
        """
        if x < 2:
            return x
        
        # Find the highest set bit
        bit = 1
        while bit * bit <= x:
            bit <<= 1
        bit >>= 1
        
        result = 0
        
        # Try all bits from highest to lowest
        while bit > 0:
            temp = result + bit
            if temp * temp <= x:
                result = temp
            bit >>= 1
        
        return result
    
    @staticmethod
    def sqrt_binary_search_optimized(x: int) -> int:
        """
        Optimized binary search with better initial bounds.
        
        Time complexity: O(log x)
        Space complexity: O(1)
        """
        if x < 2:
            return x
        
        # Optimized initial bounds
        if x < 4:
            right = 2
        elif x < 16:
            right = 4
        elif x < 256:
            right = 16
        else:
            # For larger numbers, use x // 2 as upper bound
            right = x // 2
        
        left = 1
        
        while left <= right:
            mid = (left + right) // 2
            square = mid * mid
            
            if square == x:
                return mid
            elif square < x:
                left = mid + 1
            else:
                right = mid - 1
        
        return right
    
    @staticmethod
    def sqrt_babylonian_method(x: int) -> int:
        """
        Babylonian method (Newton's method variant) for square root.
        
        Time complexity: O(log log x)
        Space complexity: O(1)
        """
        if x < 2:
            return x
        
        # Initial guess - can be optimized
        guess = x
        
        while True:
            next_guess = (guess + x // guess) // 2
            if next_guess >= guess:
                break
            guess = next_guess
        
        return guess
    
    @staticmethod
    def sqrt_builtin_validation(x: int) -> int:
        """
        Built-in math.sqrt for result validation (not part of actual solution).
        
        This is used only for validation purposes.
        """
        if x < 0:
            raise ValueError("Negative input")
        
        return int(math.sqrt(x))


class TestHelperFunctions:
    """Helper functions and utilities for testing."""
    
    @staticmethod
    def is_valid_sqrt(x: int, result: int) -> bool:
        """Validate that result is the correct integer square root of x."""
        if result < 0:
            return False
        
        # result^2 should be <= x
        if result * result > x:
            return False
        
        # (result+1)^2 should be > x
        if (result + 1) * (result + 1) <= x:
            return False
        
        return True
    
    @staticmethod
    def generate_perfect_squares(limit: int) -> List[Tuple[int, int]]:
        """Generate perfect squares up to limit."""
        result = []
        i = 0
        while i * i <= limit:
            result.append((i * i, i))
            i += 1
        return result
    
    @staticmethod
    def generate_test_cases() -> List[Tuple[int, int]]:
        """Generate comprehensive test cases with expected results."""
        cases = []
        
        # Edge cases
        cases.extend([(0, 0), (1, 1)])
        
        # Perfect squares
        perfect_squares = TestHelperFunctions.generate_perfect_squares(10000)
        cases.extend(perfect_squares[:100])  # First 100 perfect squares
        
        # Non-perfect squares
        non_perfect = [
            (2, 1), (3, 1), (5, 2), (6, 2), (7, 2), (8, 2),
            (10, 3), (11, 3), (12, 3), (13, 3), (14, 3), (15, 3),
            (17, 4), (18, 4), (19, 4), (20, 4), (21, 4), (22, 4), (23, 4), (24, 4),
            (26, 5), (35, 5), (48, 6), (63, 7), (80, 8), (99, 9),
            (101, 10), (120, 10), (143, 11), (168, 12), (195, 13), (224, 14)
        ]
        cases.extend(non_perfect)
        
        # Boundary cases
        boundary_cases = [
            (2**31 - 1, 46340),  # Maximum constraint
            (2**30, 32768),      # Large power of 2
            (10**9, 31622),      # Large number
            (10**8, 10000),      # Medium large number
            (10**6, 1000),       # Medium number
        ]
        cases.extend(boundary_cases)
        
        return cases
    
    @staticmethod
    def validate_algorithm_consistency(x: int, algorithms: List) -> bool:
        """Validate that all algorithms produce the same result."""
        results = []
        for algorithm in algorithms:
            try:
                result = algorithm(x)
                results.append(result)
            except Exception:
                return False
        
        # All results should be the same
        return len(set(results)) == 1
    
    @staticmethod
    def benchmark_algorithm(algorithm, test_cases: List[int], iterations: int = 1) -> float:
        """Benchmark an algorithm with given test cases."""
        start_time = time.time()
        
        for _ in range(iterations):
            for x in test_cases:
                algorithm(x)
        
        end_time = time.time()
        return (end_time - start_time) / iterations


class TestMySqrtBinarySearch:
    """Test suite for the my_sqrt (binary search) implementation."""
    
    def test_edge_cases(self):
        """Test edge cases for binary search sqrt."""
        assert my_sqrt(0) == 0
        assert my_sqrt(1) == 1
    
    def test_perfect_squares_small(self):
        """Test small perfect squares."""
        perfect_squares = [(4, 2), (9, 3), (16, 4), (25, 5), (36, 6), (49, 7), (64, 8), (81, 9), (100, 10)]
        
        for x, expected in perfect_squares:
            result = my_sqrt(x)
            assert result == expected, f"my_sqrt({x}) = {result}, expected {expected}"
            assert TestHelperFunctions.is_valid_sqrt(x, result)
    
    def test_perfect_squares_large(self):
        """Test larger perfect squares."""
        large_squares = [
            (121, 11), (144, 12), (169, 13), (196, 14), (225, 15),
            (256, 16), (289, 17), (324, 18), (361, 19), (400, 20),
            (10000, 100), (40000, 200), (90000, 300), (160000, 400)
        ]
        
        for x, expected in large_squares:
            result = my_sqrt(x)
            assert result == expected, f"my_sqrt({x}) = {result}, expected {expected}"
            assert TestHelperFunctions.is_valid_sqrt(x, result)
    
    def test_non_perfect_squares_small(self):
        """Test small non-perfect squares."""
        test_cases = [
            (2, 1), (3, 1), (5, 2), (6, 2), (7, 2), (8, 2),
            (10, 3), (11, 3), (12, 3), (13, 3), (14, 3), (15, 3),
            (17, 4), (18, 4), (19, 4), (20, 4), (21, 4), (22, 4), (23, 4), (24, 4)
        ]
        
        for x, expected in test_cases:
            result = my_sqrt(x)
            assert result == expected, f"my_sqrt({x}) = {result}, expected {expected}"
            assert TestHelperFunctions.is_valid_sqrt(x, result)
    
    def test_non_perfect_squares_large(self):
        """Test larger non-perfect squares."""
        test_cases = [
            (1000, 31), (1500, 38), (2000, 44), (3000, 54),
            (5000, 70), (8000, 89), (10000, 100), (15000, 122),
            (50000, 223), (100000, 316), (500000, 707), (1000000, 1000)
        ]
        
        for x, expected in test_cases:
            result = my_sqrt(x)
            assert result == expected, f"my_sqrt({x}) = {result}, expected {expected}"
            assert TestHelperFunctions.is_valid_sqrt(x, result)
    
    def test_powers_of_two(self):
        """Test powers of two and numbers around them."""
        powers_of_two = [
            (2, 1), (4, 2), (8, 2), (16, 4), (32, 5), (64, 8),
            (128, 11), (256, 16), (512, 22), (1024, 32), (2048, 45),
            (4096, 64), (8192, 90), (16384, 128), (32768, 181), (65536, 256)
        ]
        
        for x, expected in powers_of_two:
            result = my_sqrt(x)
            assert result == expected, f"my_sqrt({x}) = {result}, expected {expected}"
            assert TestHelperFunctions.is_valid_sqrt(x, result)
    
    def test_boundary_values(self):
        """Test values at the boundaries of the constraints."""
        # Test maximum constraint value
        max_val = 2**31 - 1  # 2147483647
        result = my_sqrt(max_val)
        expected = 46340  # floor(sqrt(2^31 - 1))
        assert result == expected
        assert TestHelperFunctions.is_valid_sqrt(max_val, result)
        
        # Test large powers of 2
        large_cases = [
            (2**30, 32768),    # 1073741824
            (2**25, 5792),     # 33554432
            (2**20, 1024),     # 1048576
            (2**15, 181),      # 32768
            (2**10, 32)        # 1024
        ]
        
        for x, expected in large_cases:
            result = my_sqrt(x)
            assert result == expected, f"my_sqrt({x}) = {result}, expected {expected}"
            assert TestHelperFunctions.is_valid_sqrt(x, result)


class TestMySqrtNewton:
    """Test suite for the my_sqrt_newton (Newton's method) implementation."""
    
    def test_edge_cases(self):
        """Test edge cases for Newton's method sqrt."""
        assert my_sqrt_newton(0) == 0
        assert my_sqrt_newton(1) == 1
    
    def test_perfect_squares_small(self):
        """Test small perfect squares."""
        perfect_squares = [(4, 2), (9, 3), (16, 4), (25, 5), (36, 6), (49, 7), (64, 8), (81, 9), (100, 10)]
        
        for x, expected in perfect_squares:
            result = my_sqrt_newton(x)
            assert result == expected, f"my_sqrt_newton({x}) = {result}, expected {expected}"
            assert TestHelperFunctions.is_valid_sqrt(x, result)
    
    def test_perfect_squares_large(self):
        """Test larger perfect squares."""
        large_squares = [
            (121, 11), (144, 12), (169, 13), (196, 14), (225, 15),
            (256, 16), (289, 17), (324, 18), (361, 19), (400, 20),
            (10000, 100), (40000, 200), (90000, 300), (160000, 400)
        ]
        
        for x, expected in large_squares:
            result = my_sqrt_newton(x)
            assert result == expected, f"my_sqrt_newton({x}) = {result}, expected {expected}"
            assert TestHelperFunctions.is_valid_sqrt(x, result)
    
    def test_non_perfect_squares_small(self):
        """Test small non-perfect squares."""
        test_cases = [
            (2, 1), (3, 1), (5, 2), (6, 2), (7, 2), (8, 2),
            (10, 3), (11, 3), (12, 3), (13, 3), (14, 3), (15, 3),
            (17, 4), (18, 4), (19, 4), (20, 4), (21, 4), (22, 4), (23, 4), (24, 4)
        ]
        
        for x, expected in test_cases:
            result = my_sqrt_newton(x)
            assert result == expected, f"my_sqrt_newton({x}) = {result}, expected {expected}"
            assert TestHelperFunctions.is_valid_sqrt(x, result)
    
    def test_non_perfect_squares_large(self):
        """Test larger non-perfect squares."""
        test_cases = [
            (1000, 31), (1500, 38), (2000, 44), (3000, 54),
            (5000, 70), (8000, 89), (10000, 100), (15000, 122),
            (50000, 223), (100000, 316), (500000, 707), (1000000, 1000)
        ]
        
        for x, expected in test_cases:
            result = my_sqrt_newton(x)
            assert result == expected, f"my_sqrt_newton({x}) = {result}, expected {expected}"
            assert TestHelperFunctions.is_valid_sqrt(x, result)
    
    def test_powers_of_two(self):
        """Test powers of two and numbers around them."""
        powers_of_two = [
            (2, 1), (4, 2), (8, 2), (16, 4), (32, 5), (64, 8),
            (128, 11), (256, 16), (512, 22), (1024, 32), (2048, 45),
            (4096, 64), (8192, 90), (16384, 128), (32768, 181), (65536, 256)
        ]
        
        for x, expected in powers_of_two:
            result = my_sqrt_newton(x)
            assert result == expected, f"my_sqrt_newton({x}) = {result}, expected {expected}"
            assert TestHelperFunctions.is_valid_sqrt(x, result)
    
    def test_boundary_values(self):
        """Test values at the boundaries of the constraints."""
        # Test maximum constraint value
        max_val = 2**31 - 1  # 2147483647
        result = my_sqrt_newton(max_val)
        expected = 46340  # floor(sqrt(2^31 - 1))
        assert result == expected
        assert TestHelperFunctions.is_valid_sqrt(max_val, result)
        
        # Test large powers of 2
        large_cases = [
            (2**30, 32768),    # 1073741824
            (2**25, 5792),     # 33554432
            (2**20, 1024),     # 1048576
            (2**15, 181),      # 32768
            (2**10, 32)        # 1024
        ]
        
        for x, expected in large_cases:
            result = my_sqrt_newton(x)
            assert result == expected, f"my_sqrt_newton({x}) = {result}, expected {expected}"
            assert TestHelperFunctions.is_valid_sqrt(x, result)


class TestEnhancedImplementations:
    """Test suite for enhanced sqrt implementations."""
    
    def test_linear_search_small_numbers(self):
        """Test linear search approach with small numbers."""
        # Only test small numbers due to O(sqrt(x)) complexity
        test_cases = [
            (0, 0), (1, 1), (4, 2), (9, 3), (16, 4), (25, 5),
            (2, 1), (3, 1), (5, 2), (8, 2), (15, 3), (24, 4)
        ]
        
        for x, expected in test_cases:
            result = EnhancedSqrtImplementations.sqrt_linear_search(x)
            assert result == expected, f"linear_search({x}) = {result}, expected {expected}"
            assert TestHelperFunctions.is_valid_sqrt(x, result)
    
    def test_bit_manipulation_basic_cases(self):
        """Test bit manipulation approach with basic cases."""
        test_cases = [
            (0, 0), (1, 1), (4, 2), (9, 3), (16, 4), (25, 5), (36, 6),
            (2, 1), (3, 1), (5, 2), (8, 2), (15, 3), (24, 4), (35, 5),
            (100, 10), (144, 12), (256, 16), (1024, 32)
        ]
        
        for x, expected in test_cases:
            result = EnhancedSqrtImplementations.sqrt_bit_manipulation(x)
            assert result == expected, f"bit_manipulation({x}) = {result}, expected {expected}"
            assert TestHelperFunctions.is_valid_sqrt(x, result)
    
    def test_binary_search_optimized_basic_cases(self):
        """Test optimized binary search approach."""
        test_cases = [
            (0, 0), (1, 1), (4, 2), (9, 3), (16, 4), (25, 5),
            (2, 1), (3, 1), (5, 2), (8, 2), (15, 3), (24, 4),
            (100, 10), (1000, 31), (10000, 100), (100000, 316)
        ]
        
        for x, expected in test_cases:
            result = EnhancedSqrtImplementations.sqrt_binary_search_optimized(x)
            assert result == expected, f"binary_search_optimized({x}) = {result}, expected {expected}"
            assert TestHelperFunctions.is_valid_sqrt(x, result)
    
    def test_babylonian_method_basic_cases(self):
        """Test Babylonian method approach."""
        test_cases = [
            (0, 0), (1, 1), (4, 2), (9, 3), (16, 4), (25, 5),
            (2, 1), (3, 1), (5, 2), (8, 2), (15, 3), (24, 4),
            (100, 10), (1000, 31), (10000, 100), (100000, 316)
        ]
        
        for x, expected in test_cases:
            result = EnhancedSqrtImplementations.sqrt_babylonian_method(x)
            assert result == expected, f"babylonian_method({x}) = {result}, expected {expected}"
            assert TestHelperFunctions.is_valid_sqrt(x, result)


class TestBoundaryConditionsAndConstraints:
    """Test boundary conditions and constraint validation."""
    
    def test_minimum_constraint_values(self):
        """Test minimum constraint values."""
        algorithms = [
            ("my_sqrt", my_sqrt),
            ("my_sqrt_newton", my_sqrt_newton),
            ("bit_manipulation", EnhancedSqrtImplementations.sqrt_bit_manipulation),
            ("binary_search_optimized", EnhancedSqrtImplementations.sqrt_binary_search_optimized),
            ("babylonian", EnhancedSqrtImplementations.sqrt_babylonian_method)
        ]
        
        min_cases = [(0, 0), (1, 1)]
        
        for x, expected in min_cases:
            for name, algorithm in algorithms:
                result = algorithm(x)
                assert result == expected, f"{name}({x}) = {result}, expected {expected}"
    
    def test_maximum_constraint_values(self):
        """Test maximum constraint values."""
        max_val = 2**31 - 1  # 2147483647
        expected = 46340
        
        algorithms = [
            ("my_sqrt", my_sqrt),
            ("my_sqrt_newton", my_sqrt_newton),
            ("bit_manipulation", EnhancedSqrtImplementations.sqrt_bit_manipulation),
            ("binary_search_optimized", EnhancedSqrtImplementations.sqrt_binary_search_optimized),
            ("babylonian", EnhancedSqrtImplementations.sqrt_babylonian_method)
        ]
        
        for name, algorithm in algorithms:
            result = algorithm(max_val)
            assert result == expected, f"{name}({max_val}) = {result}, expected {expected}"
            assert TestHelperFunctions.is_valid_sqrt(max_val, result)
    
    def test_large_perfect_squares(self):
        """Test large perfect squares within constraints."""
        large_perfect_squares = [
            (46340**2, 46340),    # Largest perfect square within constraint
            (10000**2, 10000),    # 100,000,000
            (1000**2, 1000),      # 1,000,000
            (316**2, 316),        # 99,856
            (100**2, 100)         # 10,000
        ]
        
        algorithms = [my_sqrt, my_sqrt_newton, EnhancedSqrtImplementations.sqrt_bit_manipulation]
        
        for x, expected in large_perfect_squares:
            if x <= 2**31 - 1:  # Within constraint
                for algorithm in algorithms:
                    result = algorithm(x)
                    assert result == expected, f"{algorithm.__name__}({x}) = {result}, expected {expected}"
    
    def test_boundary_around_perfect_squares(self):
        """Test numbers just around perfect squares."""
        # Test around some perfect squares
        test_cases = [
            (99, 9), (100, 10), (101, 10),     # Around 10^2
            (399, 19), (400, 20), (401, 20),   # Around 20^2
            (999, 31), (1000, 31), (1001, 31), # Around 31^2
            (9999, 99), (10000, 100), (10001, 100)  # Around 100^2
        ]
        
        algorithms = [my_sqrt, my_sqrt_newton]
        
        for x, expected in test_cases:
            for algorithm in algorithms:
                result = algorithm(x)
                assert result == expected, f"{algorithm.__name__}({x}) = {result}, expected {expected}"
                assert TestHelperFunctions.is_valid_sqrt(x, result)


class TestPerformanceAndComplexity:
    """Test performance characteristics and time complexity requirements."""
    
    def test_binary_search_performance(self):
        """Test binary search performance (should be O(log x))."""
        # Test with various sizes to verify logarithmic scaling
        test_cases = [1000, 10000, 100000, 1000000, 10000000]
        
        for x in test_cases:
            start_time = time.time()
            result = my_sqrt(x)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 0.1, f"my_sqrt({x}) too slow: {execution_time:.6f}s"
            assert TestHelperFunctions.is_valid_sqrt(x, result)
    
    def test_newton_method_performance(self):
        """Test Newton's method performance."""
        test_cases = [1000, 10000, 100000, 1000000, 10000000]
        
        for x in test_cases:
            start_time = time.time()
            result = my_sqrt_newton(x)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 0.1, f"my_sqrt_newton({x}) too slow: {execution_time:.6f}s"
            assert TestHelperFunctions.is_valid_sqrt(x, result)
    
    def test_performance_comparison(self):
        """Compare performance of different algorithms."""
        test_values = [1000, 10000, 100000, 1000000]
        
        algorithms = [
            ("my_sqrt", my_sqrt),
            ("my_sqrt_newton", my_sqrt_newton),
            ("bit_manipulation", EnhancedSqrtImplementations.sqrt_bit_manipulation),
            ("binary_search_optimized", EnhancedSqrtImplementations.sqrt_binary_search_optimized),
            ("babylonian", EnhancedSqrtImplementations.sqrt_babylonian_method)
        ]
        
        times = {}
        
        for name, algorithm in algorithms:
            start_time = time.time()
            for x in test_values:
                result = algorithm(x)
                assert TestHelperFunctions.is_valid_sqrt(x, result)
            end_time = time.time()
            
            times[name] = end_time - start_time
        
        # All should complete in reasonable time
        for name, exec_time in times.items():
            assert exec_time < 1.0, f"{name} too slow: {exec_time:.6f}s"
    
    def test_large_number_performance(self):
        """Test performance with the largest constraint value."""
        max_val = 2**31 - 1
        
        algorithms = [
            ("my_sqrt", my_sqrt),
            ("my_sqrt_newton", my_sqrt_newton),
            ("bit_manipulation", EnhancedSqrtImplementations.sqrt_bit_manipulation)
        ]
        
        for name, algorithm in algorithms:
            start_time = time.time()
            result = algorithm(max_val)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 0.5, f"{name} too slow for max value: {execution_time:.6f}s"
            assert TestHelperFunctions.is_valid_sqrt(max_val, result)
    
    def test_repeated_calculations(self):
        """Test performance with repeated calculations."""
        test_values = [100, 1000, 10000, 100000]
        iterations = 1000
        
        algorithms = [my_sqrt, my_sqrt_newton]
        
        for algorithm in algorithms:
            start_time = time.time()
            
            for _ in range(iterations):
                for x in test_values:
                    result = algorithm(x)
                    assert TestHelperFunctions.is_valid_sqrt(x, result)
            
            end_time = time.time()
            execution_time = end_time - start_time
            
            # Should handle 4000 calculations quickly
            assert execution_time < 2.0, f"{algorithm.__name__} too slow for repeated calc: {execution_time:.3f}s"


class TestCrossImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.mark.parametrize("test_case", [
        # Edge cases
        0, 1,
        
        # Perfect squares
        4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144, 169, 196, 225,
        256, 289, 324, 361, 400, 625, 900, 1024, 1600, 2500, 3600,
        4900, 6400, 8100, 10000, 14400, 19600, 25600, 32400, 40000,
        
        # Non-perfect squares
        2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20,
        50, 99, 101, 200, 300, 500, 999, 1001, 1500, 2000, 3000,
        5000, 7500, 9999, 10001, 15000, 20000, 50000, 99999,
        
        # Powers of 2 and around them
        2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192,
        1023, 1025, 2047, 2049, 4095, 4097,
        
        # Large numbers
        100000, 500000, 1000000, 2000000, 5000000, 10000000,
        50000000, 100000000, 500000000, 1000000000,
        
        # Maximum constraint
        2**31 - 1
    ])
    def test_all_implementations_consistent(self, test_case):
        """Parametrized test ensuring all implementations give identical results."""
        algorithms = [
            ("my_sqrt", my_sqrt),
            ("my_sqrt_newton", my_sqrt_newton),
            ("bit_manipulation", EnhancedSqrtImplementations.sqrt_bit_manipulation),
            ("binary_search_optimized", EnhancedSqrtImplementations.sqrt_binary_search_optimized),
            ("babylonian", EnhancedSqrtImplementations.sqrt_babylonian_method)
        ]
        
        results = {}
        for name, algorithm in algorithms:
            results[name] = algorithm(test_case)
        
        # All implementations should produce the same result
        first_result = results["my_sqrt"]
        for name, result in results.items():
            assert result == first_result, \
                f"{name}({test_case}) = {result}, my_sqrt = {first_result}"
        
        # Verify result is mathematically correct
        assert TestHelperFunctions.is_valid_sqrt(test_case, first_result)
    
    def test_consistency_with_builtin_validation(self):
        """Test consistency with built-in math.sqrt for validation."""
        test_cases = [0, 1, 4, 9, 16, 25, 100, 1000, 10000, 100000, 1000000]
        
        algorithms = [
            ("my_sqrt", my_sqrt),
            ("my_sqrt_newton", my_sqrt_newton),
            ("bit_manipulation", EnhancedSqrtImplementations.sqrt_bit_manipulation)
        ]
        
        for x in test_cases:
            expected = EnhancedSqrtImplementations.sqrt_builtin_validation(x)
            
            for name, algorithm in algorithms:
                result = algorithm(x)
                assert result == expected, \
                    f"{name}({x}) = {result}, builtin validation = {expected}"
    
    def test_consistency_random_sampling(self):
        """Test consistency with random sampling of values."""
        import random
        random.seed(42)  # For reproducible tests
        
        # Generate random test cases within constraint
        random_cases = []
        for _ in range(100):
            x = random.randint(0, 2**20)  # Use smaller range for efficiency
            random_cases.append(x)
        
        algorithms = [
            my_sqrt,
            my_sqrt_newton,
            EnhancedSqrtImplementations.sqrt_bit_manipulation,
            EnhancedSqrtImplementations.sqrt_binary_search_optimized
        ]
        
        for x in random_cases:
            results = [algorithm(x) for algorithm in algorithms]
            
            # All should give the same result
            assert len(set(results)) == 1, f"Inconsistent results for {x}: {results}"
            
            # Result should be mathematically correct
            assert TestHelperFunctions.is_valid_sqrt(x, results[0])


class TestErrorHandlingAndValidation:
    """Test error handling and edge cases."""
    
    def test_negative_input_handling(self):
        """Test behavior with negative inputs (violates constraint)."""
        # Note: The problem states x >= 0, so negative inputs are invalid
        # The current implementations return the negative input as-is for negative values
        negative_cases = [-1, -5, -100]
        
        algorithms = [my_sqrt, my_sqrt_newton]
        
        for algorithm in algorithms:
            for x in negative_cases:
                # Current implementation returns the input value for negative numbers
                # This is due to the if x < 2: return x condition
                result = algorithm(x)
                assert result == x, f"{algorithm.__name__}({x}) = {result}, expected {x}"
    
    def test_type_validation(self):
        """Test that functions work with valid integer inputs."""
        # Test with different valid integer types
        test_cases = [
            0, 1, 4, 9, 16, 25,
            int(0), int(1), int(4), int(9),
        ]
        
        algorithms = [my_sqrt, my_sqrt_newton]
        
        for algorithm in algorithms:
            for x in test_cases:
                result = algorithm(x)
                assert isinstance(result, int), f"{algorithm.__name__}({x}) should return int"
                assert TestHelperFunctions.is_valid_sqrt(x, result)
    
    def test_mathematical_correctness_validation(self):
        """Test mathematical correctness with comprehensive validation."""
        # Generate a wide range of test cases
        test_cases = TestHelperFunctions.generate_test_cases()
        
        algorithms = [my_sqrt, my_sqrt_newton, EnhancedSqrtImplementations.sqrt_bit_manipulation]
        
        for x, expected in test_cases[:50]:  # Test first 50 cases for efficiency
            for algorithm in algorithms:
                result = algorithm(x)
                
                # Verify mathematical correctness
                assert TestHelperFunctions.is_valid_sqrt(x, result), \
                    f"{algorithm.__name__}({x}) = {result} is not valid sqrt"
                
                # Verify against expected result
                assert result == expected, \
                    f"{algorithm.__name__}({x}) = {result}, expected {expected}"
    
    def test_constraint_boundary_stress(self):
        """Stress test with values at constraint boundaries."""
        # Test values around constraint boundaries
        boundary_cases = [
            0, 1, 2, 3,  # Minimum boundary
            2**31 - 2, 2**31 - 1,  # Maximum boundary
        ]
        
        # Test values around perfect square boundaries
        sqrt_boundaries = []
        for i in [10, 100, 1000, 10000]:
            sqrt_boundaries.extend([i*i - 1, i*i, i*i + 1])
        
        all_cases = boundary_cases + sqrt_boundaries
        
        algorithms = [my_sqrt, my_sqrt_newton]
        
        for x in all_cases:
            if 0 <= x <= 2**31 - 1:  # Within valid constraint
                for algorithm in algorithms:
                    result = algorithm(x)
                    assert TestHelperFunctions.is_valid_sqrt(x, result)
                    
                    # Cross-validate with builtin
                    expected = int(math.sqrt(x))
                    assert result == expected, \
                        f"{algorithm.__name__}({x}) = {result}, expected {expected}"


class TestMathematicalProperties:
    """Test mathematical properties and edge cases."""
    
    def test_monotonicity_property(self):
        """Test that sqrt function is monotonically increasing."""
        test_ranges = [(0, 100), (100, 1000), (1000, 10000)]
        
        algorithms = [my_sqrt, my_sqrt_newton]
        
        for algorithm in algorithms:
            for start, end in test_ranges:
                prev_result = algorithm(start)
                
                for x in range(start + 1, end, 10):
                    result = algorithm(x)
                    assert result >= prev_result, \
                        f"{algorithm.__name__} not monotonic: f({x-10})={prev_result}, f({x})={result}"
                    prev_result = result
    
    def test_perfect_square_property(self):
        """Test that sqrt of perfect squares returns exact integer."""
        perfect_squares = [(i*i, i) for i in range(1, 101)]
        
        algorithms = [my_sqrt, my_sqrt_newton, EnhancedSqrtImplementations.sqrt_bit_manipulation]
        
        for x, expected in perfect_squares:
            for algorithm in algorithms:
                result = algorithm(x)
                assert result == expected, \
                    f"{algorithm.__name__}({x}) = {result}, expected exact {expected}"
                assert result * result == x, \
                    f"Perfect square property violated: {result}^2 = {result*result} != {x}"
    
    def test_floor_property(self):
        """Test that result is floor of actual square root."""
        test_cases = [2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20]
        
        algorithms = [my_sqrt, my_sqrt_newton]
        
        for x in test_cases:
            actual_sqrt = math.sqrt(x)
            expected_floor = int(actual_sqrt)
            
            for algorithm in algorithms:
                result = algorithm(x)
                assert result == expected_floor, \
                    f"{algorithm.__name__}({x}) = {result}, floor(sqrt({x})) = {expected_floor}"
    
    def test_bounds_property(self):
        """Test that result satisfies bounds: result^2 <= x < (result+1)^2."""
        test_cases = list(range(0, 1000, 37)) + [10000, 100000, 1000000]
        
        algorithms = [my_sqrt, my_sqrt_newton, EnhancedSqrtImplementations.sqrt_bit_manipulation]
        
        for x in test_cases:
            for algorithm in algorithms:
                result = algorithm(x)
                
                # Lower bound: result^2 <= x
                assert result * result <= x, \
                    f"{algorithm.__name__}({x}) = {result}, but {result}^2 = {result*result} > {x}"
                
                # Upper bound: x < (result+1)^2
                assert x < (result + 1) * (result + 1), \
                    f"{algorithm.__name__}({x}) = {result}, but {x} >= {result+1}^2 = {(result+1)*(result+1)}"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
