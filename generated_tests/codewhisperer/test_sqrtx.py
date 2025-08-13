import pytest
import time
import math
from leetcode_problems.sqrtx import my_sqrt, my_sqrt_newton


class TestSqrtX:
    """Comprehensive test suite for sqrt(x) implementations."""
    
    # Basic functionality tests
    def test_my_sqrt_perfect_squares(self):
        """Test perfect square inputs."""
        perfect_squares = [
            (0, 0), (1, 1), (4, 2), (9, 3), (16, 4), (25, 5),
            (36, 6), (49, 7), (64, 8), (81, 9), (100, 10),
            (121, 11), (144, 12), (169, 13), (196, 14), (225, 15)
        ]
        
        for x, expected in perfect_squares:
            assert my_sqrt(x) == expected
            assert my_sqrt_newton(x) == expected
    
    def test_my_sqrt_non_perfect_squares(self):
        """Test non-perfect square inputs (should round down)."""
        test_cases = [
            (2, 1), (3, 1), (5, 2), (6, 2), (7, 2), (8, 2),
            (10, 3), (11, 3), (12, 3), (13, 3), (14, 3), (15, 3),
            (17, 4), (18, 4), (19, 4), (20, 4), (21, 4), (22, 4), (23, 4), (24, 4),
            (26, 5), (27, 5), (28, 5), (29, 5), (30, 5), (31, 5), (32, 5), (33, 5), (34, 5), (35, 5)
        ]
        
        for x, expected in test_cases:
            assert my_sqrt(x) == expected
            assert my_sqrt_newton(x) == expected
    
    def test_my_sqrt_edge_cases(self):
        """Test edge cases and boundary conditions."""
        # Minimum values
        assert my_sqrt(0) == 0
        assert my_sqrt(1) == 1
        assert my_sqrt_newton(0) == 0
        assert my_sqrt_newton(1) == 1
        
        # Values just below perfect squares
        assert my_sqrt(3) == 1  # Just below 4
        assert my_sqrt(8) == 2  # Just below 9
        assert my_sqrt(15) == 3  # Just below 16
        assert my_sqrt_newton(3) == 1
        assert my_sqrt_newton(8) == 2
        assert my_sqrt_newton(15) == 3
        
        # Values just above perfect squares
        assert my_sqrt(5) == 2  # Just above 4
        assert my_sqrt(10) == 3  # Just above 9
        assert my_sqrt(17) == 4  # Just above 16
        assert my_sqrt_newton(5) == 2
        assert my_sqrt_newton(10) == 3
        assert my_sqrt_newton(17) == 4
    
    def test_my_sqrt_large_perfect_squares(self):
        """Test large perfect square values."""
        large_squares = [
            (400, 20), (625, 25), (900, 30), (1600, 40),
            (2500, 50), (10000, 100), (40000, 200), (90000, 300)
        ]
        
        for x, expected in large_squares:
            assert my_sqrt(x) == expected
            assert my_sqrt_newton(x) == expected
    
    def test_my_sqrt_large_non_perfect_squares(self):
        """Test large non-perfect square values."""
        test_cases = [
            (999, 31), (1000, 31), (1001, 31),  # Around 31^2 = 961, 32^2 = 1024
            (9999, 99), (10000, 100), (10001, 100),  # Around 100^2 = 10000
            (99999, 316), (100000, 316), (100001, 316)  # Around 316^2 = 99856, 317^2 = 100489
        ]
        
        for x, expected in test_cases:
            assert my_sqrt(x) == expected
            assert my_sqrt_newton(x) == expected
    
    def test_my_sqrt_maximum_constraint_values(self):
        """Test values near the maximum constraint (2^31 - 1)."""
        max_int = 2**31 - 1  # 2147483647
        
        # Test maximum value
        result_binary = my_sqrt(max_int)
        result_newton = my_sqrt_newton(max_int)
        expected = int(math.sqrt(max_int))  # Should be 46340
        
        assert result_binary == expected
        assert result_newton == expected
        assert result_binary == 46340
        assert result_newton == 46340
        
        # Test values around perfect squares near max
        large_perfect = 46340 * 46340  # 2147395600
        assert my_sqrt(large_perfect) == 46340
        assert my_sqrt_newton(large_perfect) == 46340
        
        # Test value just below max perfect square
        assert my_sqrt(large_perfect - 1) == 46339
        assert my_sqrt_newton(large_perfect - 1) == 46339
    
    # Validation against built-in math.sqrt
    def test_my_sqrt_validation_against_builtin(self):
        """Validate results against built-in math.sqrt for various inputs."""
        test_values = [0, 1, 2, 3, 4, 5, 8, 9, 10, 15, 16, 17, 24, 25, 26,
                      50, 99, 100, 101, 999, 1000, 1001, 9999, 10000, 10001]
        
        for x in test_values:
            expected = int(math.sqrt(x))
            assert my_sqrt(x) == expected
            assert my_sqrt_newton(x) == expected
    
    def test_my_sqrt_comprehensive_range(self):
        """Test comprehensive range of values."""
        # Test every value from 0 to 1000
        for x in range(1001):
            expected = int(math.sqrt(x))
            assert my_sqrt(x) == expected
            assert my_sqrt_newton(x) == expected
    
    # Performance tests
    def test_my_sqrt_performance_large_values(self):
        """Test performance with large values."""
        large_values = [10**6, 10**7, 10**8, 2**31 - 1]
        
        for x in large_values:
            start_time = time.time()
            result_binary = my_sqrt(x)
            binary_time = time.time() - start_time
            
            start_time = time.time()
            result_newton = my_sqrt_newton(x)
            newton_time = time.time() - start_time
            
            # Both should complete quickly
            assert binary_time < 0.001  # Less than 1ms
            assert newton_time < 0.001  # Less than 1ms
            
            # Results should match
            expected = int(math.sqrt(x))
            assert result_binary == expected
            assert result_newton == expected
    
    def test_my_sqrt_logarithmic_complexity(self):
        """Test that binary search maintains O(log n) complexity."""
        # Test with increasing input sizes
        sizes = [1000, 10000, 100000, 1000000]
        times = []
        
        for size in sizes:
            start_time = time.time()
            my_sqrt(size)
            end_time = time.time()
            times.append(end_time - start_time)
        
        # Verify reasonable time growth (logarithmic should be very fast)
        for t in times:
            assert t < 0.001  # All should be very fast
    
    # Correctness validation
    def test_my_sqrt_rounding_behavior(self):
        """Test correct rounding down behavior."""
        # Test cases where we need to verify rounding down
        test_cases = [
            (2, 1),    # sqrt(2) ≈ 1.414, should return 1
            (3, 1),    # sqrt(3) ≈ 1.732, should return 1
            (5, 2),    # sqrt(5) ≈ 2.236, should return 2
            (6, 2),    # sqrt(6) ≈ 2.449, should return 2
            (7, 2),    # sqrt(7) ≈ 2.646, should return 2
            (8, 2),    # sqrt(8) ≈ 2.828, should return 2
            (10, 3),   # sqrt(10) ≈ 3.162, should return 3
            (15, 3),   # sqrt(15) ≈ 3.873, should return 3
            (24, 4),   # sqrt(24) ≈ 4.899, should return 4
            (99, 9),   # sqrt(99) ≈ 9.950, should return 9
        ]
        
        for x, expected in test_cases:
            assert my_sqrt(x) == expected
            assert my_sqrt_newton(x) == expected
            
            # Verify it's actually rounded down
            actual_sqrt = math.sqrt(x)
            assert expected <= actual_sqrt < expected + 1
    
    def test_my_sqrt_boundary_perfect_squares(self):
        """Test boundaries around perfect squares."""
        perfect_squares = [4, 9, 16, 25, 36, 49, 64, 81, 100]
        
        for perfect in perfect_squares:
            sqrt_val = int(math.sqrt(perfect))
            
            # Perfect square itself
            assert my_sqrt(perfect) == sqrt_val
            assert my_sqrt_newton(perfect) == sqrt_val
            
            # One less than perfect square
            if perfect > 1:
                assert my_sqrt(perfect - 1) == sqrt_val - 1
                assert my_sqrt_newton(perfect - 1) == sqrt_val - 1
            
            # One more than perfect square
            assert my_sqrt(perfect + 1) == sqrt_val
            assert my_sqrt_newton(perfect + 1) == sqrt_val
    
    # Algorithm-specific tests
    def test_my_sqrt_binary_search_path_coverage(self):
        """Test different paths in binary search algorithm."""
        # Test case where mid*mid == x (exact match)
        assert my_sqrt(16) == 4  # 4*4 = 16 exactly
        assert my_sqrt(25) == 5  # 5*5 = 25 exactly
        
        # Test case where mid*mid < x (left branch)
        assert my_sqrt(10) == 3  # Will go through left branch
        
        # Test case where mid*mid > x (right branch)
        assert my_sqrt(15) == 3  # Will go through right branch
    
    def test_my_sqrt_newton_convergence(self):
        """Test Newton's method convergence."""
        # Test that Newton's method converges correctly
        test_values = [2, 5, 10, 50, 100, 1000, 10000]
        
        for x in test_values:
            result = my_sqrt_newton(x)
            expected = int(math.sqrt(x))
            assert result == expected
            
            # Verify the result is actually the floor of sqrt
            assert result * result <= x
            assert (result + 1) * (result + 1) > x
    
    # Error conditions and robustness
    def test_my_sqrt_return_types(self):
        """Test that functions return integers."""
        test_values = [0, 1, 4, 10, 100]
        
        for x in test_values:
            result_binary = my_sqrt(x)
            result_newton = my_sqrt_newton(x)
            
            assert isinstance(result_binary, int)
            assert isinstance(result_newton, int)
    
    def test_my_sqrt_consistency_between_methods(self):
        """Test that both methods return consistent results."""
        test_values = list(range(0, 1000, 7))  # Test every 7th value
        test_values.extend([10000, 50000, 100000, 1000000, 2**31 - 1])
        
        for x in test_values:
            result_binary = my_sqrt(x)
            result_newton = my_sqrt_newton(x)
            assert result_binary == result_newton, f"Inconsistent results for x={x}: binary={result_binary}, newton={result_newton}"
    
    # Stress tests
    def test_my_sqrt_stress_test_random_values(self):
        """Stress test with various values."""
        import random
        random.seed(42)  # For reproducible results
        
        # Test 1000 random values
        for _ in range(1000):
            x = random.randint(0, 1000000)
            expected = int(math.sqrt(x))
            
            assert my_sqrt(x) == expected
            assert my_sqrt_newton(x) == expected
    
    def test_my_sqrt_powers_of_two(self):
        """Test powers of 2 and nearby values."""
        powers_of_two = [2**i for i in range(0, 31)]  # 2^0 to 2^30
        
        for power in powers_of_two:
            if power <= 2**31 - 1:  # Within constraint
                expected = int(math.sqrt(power))
                assert my_sqrt(power) == expected
                assert my_sqrt_newton(power) == expected
                
                # Test nearby values
                if power > 0:
                    assert my_sqrt(power - 1) == int(math.sqrt(power - 1))
                    assert my_sqrt_newton(power - 1) == int(math.sqrt(power - 1))
                
                if power < 2**31 - 1:
                    assert my_sqrt(power + 1) == int(math.sqrt(power + 1))
                    assert my_sqrt_newton(power + 1) == int(math.sqrt(power + 1))
    
    def test_my_sqrt_mathematical_properties(self):
        """Test mathematical properties of square root."""
        test_values = [4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144]
        
        for x in test_values:
            result = my_sqrt(x)
            
            # Property: result^2 <= x < (result+1)^2
            assert result * result <= x
            assert (result + 1) * (result + 1) > x
            
            # Same for Newton's method
            result_newton = my_sqrt_newton(x)
            assert result_newton * result_newton <= x
            assert (result_newton + 1) * (result_newton + 1) > x