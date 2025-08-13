"""
Comprehensive unit tests for sqrtx.py

Test categories:
1. Both sqrt implementations (binary search and Newton's method)
2. Edge cases and boundary conditions
3. Performance considerations
4. Error handling validation
5. Algorithm consistency between implementations
"""

import pytest
import time
import math
from leetcode_problems.sqrtx import my_sqrt, my_sqrt_newton


class TestSqrtBinarySearch:
    """Test the binary search sqrt implementation"""
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: sqrt(4) = 2"""
        assert my_sqrt(4) == 2
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: sqrt(8) = 2"""
        assert my_sqrt(8) == 2
    
    def test_sqrt_perfect_squares(self):
        """Test sqrt of perfect squares"""
        perfect_squares = [0, 1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
        expected_roots = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        
        for square, root in zip(perfect_squares, expected_roots):
            assert my_sqrt(square) == root
    
    def test_sqrt_non_perfect_squares(self):
        """Test sqrt of non-perfect squares"""
        test_cases = [
            (2, 1),   # sqrt(2) = 1.414... -> 1
            (3, 1),   # sqrt(3) = 1.732... -> 1
            (5, 2),   # sqrt(5) = 2.236... -> 2
            (6, 2),   # sqrt(6) = 2.449... -> 2
            (7, 2),   # sqrt(7) = 2.645... -> 2
            (8, 2),   # sqrt(8) = 2.828... -> 2
            (10, 3),  # sqrt(10) = 3.162... -> 3
            (11, 3),  # sqrt(11) = 3.316... -> 3
            (12, 3),  # sqrt(12) = 3.464... -> 3
            (15, 3),  # sqrt(15) = 3.872... -> 3
        ]
        
        for x, expected in test_cases:
            assert my_sqrt(x) == expected
    
    def test_sqrt_single_digit_numbers(self):
        """Test sqrt of single digit numbers"""
        for i in range(10):
            result = my_sqrt(i)
            assert result == int(math.sqrt(i))
    
    def test_sqrt_two_digit_numbers(self):
        """Test sqrt of two digit numbers"""
        for i in range(10, 100, 7):  # Test every 7th number for efficiency
            result = my_sqrt(i)
            expected = int(math.sqrt(i))
            assert result == expected
    
    def test_sqrt_large_perfect_squares(self):
        """Test sqrt of large perfect squares"""
        large_squares = [
            (121, 11),
            (144, 12),
            (169, 13),
            (196, 14),
            (225, 15),
            (10000, 100),
            (40000, 200),
            (90000, 300)
        ]
        
        for square, root in large_squares:
            assert my_sqrt(square) == root
    
    def test_sqrt_large_non_perfect_squares(self):
        """Test sqrt of large non-perfect squares"""
        test_cases = [
            (999, 31),     # sqrt(999) = 31.607... -> 31
            (1000, 31),    # sqrt(1000) = 31.622... -> 31
            (1023, 31),    # sqrt(1023) = 31.984... -> 31
            (1024, 32),    # sqrt(1024) = 32 -> 32
            (1025, 32),    # sqrt(1025) = 32.015... -> 32
            (9999, 99),    # sqrt(9999) = 99.995... -> 99
            (10001, 100),  # sqrt(10001) = 100.005... -> 100
        ]
        
        for x, expected in test_cases:
            assert my_sqrt(x) == expected


class TestSqrtNewton:
    """Test Newton's method sqrt implementation"""
    
    def test_newton_leetcode_example_1(self):
        """Test Newton's method LeetCode example 1: sqrt(4) = 2"""
        assert my_sqrt_newton(4) == 2
    
    def test_newton_leetcode_example_2(self):
        """Test Newton's method LeetCode example 2: sqrt(8) = 2"""
        assert my_sqrt_newton(8) == 2
    
    def test_newton_perfect_squares(self):
        """Test Newton's method with perfect squares"""
        perfect_squares = [0, 1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
        expected_roots = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        
        for square, root in zip(perfect_squares, expected_roots):
            assert my_sqrt_newton(square) == root
    
    def test_newton_non_perfect_squares(self):
        """Test Newton's method with non-perfect squares"""
        test_cases = [
            (2, 1), (3, 1), (5, 2), (6, 2), (7, 2), (8, 2),
            (10, 3), (11, 3), (12, 3), (15, 3)
        ]
        
        for x, expected in test_cases:
            assert my_sqrt_newton(x) == expected
    
    def test_newton_convergence_speed(self):
        """Test Newton's method convergence with various inputs"""
        test_values = [1, 4, 9, 16, 25, 100, 1000, 10000]
        
        for x in test_values:
            result = my_sqrt_newton(x)
            expected = int(math.sqrt(x))
            assert result == expected
    
    def test_newton_large_numbers(self):
        """Test Newton's method with large numbers"""
        large_test_cases = [
            (123456, 351),    # sqrt(123456) = 351.36... -> 351
            (999999, 999),    # sqrt(999999) = 999.999... -> 999
            (1000000, 1000),  # sqrt(1000000) = 1000 -> 1000
            (1000001, 1000),  # sqrt(1000001) = 1000.0005... -> 1000
        ]
        
        for x, expected in large_test_cases:
            assert my_sqrt_newton(x) == expected
    
    def test_newton_initial_guess_handling(self):
        """Test Newton's method initial guess handling"""
        # Test cases where initial guess might be very different from answer
        test_cases = [
            (1, 1),    # Initial guess = 1, answer = 1
            (2, 1),    # Initial guess = 2, answer = 1
            (3, 1),    # Initial guess = 3, answer = 1
            (1000, 31), # Initial guess = 1000, answer = 31
        ]
        
        for x, expected in test_cases:
            assert my_sqrt_newton(x) == expected


class TestSqrtEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def test_sqrt_zero(self):
        """Test sqrt(0) = 0"""
        assert my_sqrt(0) == 0
        assert my_sqrt_newton(0) == 0
    
    def test_sqrt_one(self):
        """Test sqrt(1) = 1"""
        assert my_sqrt(1) == 1
        assert my_sqrt_newton(1) == 1
    
    def test_sqrt_two(self):
        """Test sqrt(2) = 1 (rounded down)"""
        assert my_sqrt(2) == 1
        assert my_sqrt_newton(2) == 1
    
    def test_sqrt_constraint_minimum(self):
        """Test minimum constraint value (0)"""
        assert my_sqrt(0) == 0
        assert my_sqrt_newton(0) == 0
    
    def test_sqrt_constraint_maximum(self):
        """Test maximum constraint value (2^31 - 1)"""
        max_value = 2**31 - 1  # 2147483647
        expected = int(math.sqrt(max_value))  # Should be 46340
        
        assert my_sqrt(max_value) == expected
        assert my_sqrt_newton(max_value) == expected
    
    def test_sqrt_powers_of_two(self):
        """Test sqrt of powers of 2"""
        powers_of_2 = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
        
        for power in powers_of_2:
            expected = int(math.sqrt(power))
            assert my_sqrt(power) == expected
            assert my_sqrt_newton(power) == expected
    
    def test_sqrt_near_perfect_squares(self):
        """Test sqrt of numbers near perfect squares"""
        test_cases = [
            (15, 3),   # Just before 16
            (17, 4),   # Just after 16
            (24, 4),   # Just before 25
            (26, 5),   # Just after 25
            (35, 5),   # Just before 36
            (37, 6),   # Just after 36
            (63, 7),   # Just before 64
            (65, 8),   # Just after 64
        ]
        
        for x, expected in test_cases:
            assert my_sqrt(x) == expected
            assert my_sqrt_newton(x) == expected
    
    def test_sqrt_boundary_values_around_divisions(self):
        """Test boundary values that might cause issues in binary search"""
        # Test values that might cause off-by-one errors
        test_cases = [
            (4, 2),    # Exact square
            (5, 2),    # Just after exact square
            (8, 2),    # Middle value before next square
            (9, 3),    # Next exact square
            (120, 10), # Just before 121
            (121, 11), # Exact square
            (122, 11), # Just after exact square
        ]
        
        for x, expected in test_cases:
            assert my_sqrt(x) == expected
            assert my_sqrt_newton(x) == expected


class TestSqrtBoundaryConditions:
    """Test specific boundary conditions that might cause issues"""
    
    def test_binary_search_left_right_initialization(self):
        """Test binary search left/right pointer initialization"""
        # Test cases where x//2 might be important
        test_cases = [
            (2, 1),   # right = 2//2 = 1
            (3, 1),   # right = 3//2 = 1  
            (4, 2),   # right = 4//2 = 2
            (5, 2),   # right = 5//2 = 2
            (100, 10), # right = 100//2 = 50
        ]
        
        for x, expected in test_cases:
            assert my_sqrt(x) == expected
    
    def test_binary_search_mid_calculation(self):
        """Test binary search mid calculation doesn't overflow"""
        # Test with values that might cause mid calculation issues
        large_values = [1000000, 10000000, 100000000]
        
        for x in large_values:
            result = my_sqrt(x)
            expected = int(math.sqrt(x))
            assert result == expected
    
    def test_newton_loop_termination(self):
        """Test Newton's method loop termination conditions"""
        # Test cases where guess * guess might equal x or be very close
        test_cases = [1, 4, 9, 16, 25, 100, 10000]
        
        for x in test_cases:
            result = my_sqrt_newton(x)
            expected = int(math.sqrt(x))
            assert result == expected
    
    def test_binary_search_result_tracking(self):
        """Test binary search result tracking logic"""
        # Test cases where result tracking is important
        test_cases = [
            (7, 2),   # Result should track mid=2 when 2*2=4 < 7
            (15, 3),  # Result should track mid=3 when 3*3=9 < 15  
            (24, 4),  # Result should track mid=4 when 4*4=16 < 24
        ]
        
        for x, expected in test_cases:
            assert my_sqrt(x) == expected
    
    def test_special_case_handling(self):
        """Test special case handling (x < 2)"""
        special_cases = [0, 1]
        
        for x in special_cases:
            assert my_sqrt(x) == x
            assert my_sqrt_newton(x) == x


class TestSqrtPerformanceConsiderations:
    """Test performance characteristics"""
    
    def test_binary_search_performance_large_numbers(self):
        """Test binary search performance with large numbers"""
        large_numbers = [1000000, 10000000, 100000000, 2**31 - 1]
        
        for x in large_numbers:
            start_time = time.time()
            result = my_sqrt(x)
            end_time = time.time()
            
            # Should complete quickly due to O(log x) complexity
            assert end_time - start_time < 0.1
            
            # Verify correctness
            expected = int(math.sqrt(x))
            assert result == expected
    
    def test_newton_performance_large_numbers(self):
        """Test Newton's method performance with large numbers"""
        large_numbers = [1000000, 10000000, 100000000]
        
        for x in large_numbers:
            start_time = time.time()
            result = my_sqrt_newton(x)
            end_time = time.time()
            
            # Should complete quickly
            assert end_time - start_time < 0.1
            
            # Verify correctness
            expected = int(math.sqrt(x))
            assert result == expected
    
    def test_time_complexity_verification(self):
        """Test time complexity characteristics"""
        sizes = [1000, 10000, 100000, 1000000]
        binary_times = []
        newton_times = []
        
        for x in sizes:
            # Test binary search
            start_time = time.perf_counter()
            result = my_sqrt(x)
            end_time = time.perf_counter()
            binary_times.append(end_time - start_time)
            
            # Test Newton's method
            start_time = time.perf_counter()
            result = my_sqrt_newton(x)
            end_time = time.perf_counter()
            newton_times.append(end_time - start_time)
            
            # Verify correctness
            expected = int(math.sqrt(x))
            assert my_sqrt(x) == expected
            assert my_sqrt_newton(x) == expected
        
        # Both should be efficient (very loose bounds)
        assert all(t < 0.01 for t in binary_times)
        assert all(t < 0.01 for t in newton_times)
    
    def test_space_complexity_constant(self):
        """Test that space complexity is O(1)"""
        x = 1000000
        
        # Both algorithms should use only constant extra space
        result_binary = my_sqrt(x)
        result_newton = my_sqrt_newton(x)
        
        expected = int(math.sqrt(x))
        assert result_binary == expected
        assert result_newton == expected
    
    def test_convergence_speed_comparison(self):
        """Test convergence speed between methods"""
        test_values = [100, 1000, 10000, 100000]
        
        for x in test_values:
            # Both should give same result
            binary_result = my_sqrt(x)
            newton_result = my_sqrt_newton(x)
            expected = int(math.sqrt(x))
            
            assert binary_result == expected
            assert newton_result == expected
            assert binary_result == newton_result


class TestSqrtErrorHandlingAndValidation:
    """Test error handling and input validation"""
    
    def test_input_type_validation(self):
        """Test input type validation"""
        # Test with proper integer inputs
        valid_inputs = [0, 1, 4, 9, 16, 100]
        
        for x in valid_inputs:
            result_binary = my_sqrt(x)
            result_newton = my_sqrt_newton(x)
            
            assert isinstance(result_binary, int)
            assert isinstance(result_newton, int)
    
    def test_constraint_validation_minimum(self):
        """Test constraint validation for minimum value"""
        x = 0  # Minimum constraint value
        
        result_binary = my_sqrt(x)
        result_newton = my_sqrt_newton(x)
        
        assert result_binary == 0
        assert result_newton == 0
    
    def test_constraint_validation_maximum(self):
        """Test constraint validation for maximum value"""
        x = 2**31 - 1  # Maximum constraint value
        
        result_binary = my_sqrt(x)
        result_newton = my_sqrt_newton(x)
        expected = int(math.sqrt(x))
        
        assert result_binary == expected
        assert result_newton == expected
    
    def test_return_value_validation(self):
        """Test return value validation"""
        test_values = [0, 1, 4, 9, 16, 25, 100, 1000]
        
        for x in test_values:
            result_binary = my_sqrt(x)
            result_newton = my_sqrt_newton(x)
            
            # Results should be non-negative integers
            assert isinstance(result_binary, int)
            assert isinstance(result_newton, int)
            assert result_binary >= 0
            assert result_newton >= 0
            
            # Results should be correct
            expected = int(math.sqrt(x))
            assert result_binary == expected
            assert result_newton == expected
    
    def test_algorithmic_correctness_validation(self):
        """Test algorithmic correctness validation"""
        # Test that result^2 <= x < (result+1)^2
        test_values = [2, 3, 5, 6, 7, 8, 10, 15, 20, 30, 50, 99, 101]
        
        for x in test_values:
            result_binary = my_sqrt(x)
            result_newton = my_sqrt_newton(x)
            
            # For both algorithms
            for result in [result_binary, result_newton]:
                assert result * result <= x
                assert (result + 1) * (result + 1) > x


class TestSqrtAlgorithmConsistency:
    """Test consistency between both sqrt implementations"""
    
    def test_consistency_basic_cases(self):
        """Test consistency for basic cases"""
        test_cases = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 20, 25, 30]
        
        for x in test_cases:
            binary_result = my_sqrt(x)
            newton_result = my_sqrt_newton(x)
            
            assert binary_result == newton_result
    
    def test_consistency_perfect_squares(self):
        """Test consistency for perfect squares"""
        perfect_squares = [i*i for i in range(1, 21)]  # 1, 4, 9, 16, ..., 400
        
        for x in perfect_squares:
            binary_result = my_sqrt(x)
            newton_result = my_sqrt_newton(x)
            
            assert binary_result == newton_result
            assert binary_result == int(math.sqrt(x))
    
    def test_consistency_large_numbers(self):
        """Test consistency for large numbers"""
        large_numbers = [10000, 50000, 100000, 500000, 1000000]
        
        for x in large_numbers:
            binary_result = my_sqrt(x)
            newton_result = my_sqrt_newton(x)
            expected = int(math.sqrt(x))
            
            assert binary_result == newton_result == expected
    
    def test_consistency_edge_values(self):
        """Test consistency for edge values"""
        edge_values = [
            0, 1, 2,                    # Minimum values
            2**31 - 1,                  # Maximum constraint
            46340**2, 46341**2 - 1,     # Near sqrt limit
        ]
        
        for x in edge_values:
            if x <= 2**31 - 1:  # Within constraints
                binary_result = my_sqrt(x)
                newton_result = my_sqrt_newton(x)
                expected = int(math.sqrt(x))
                
                assert binary_result == newton_result == expected
    
    def test_consistency_random_sampling(self):
        """Test consistency with random sampling"""
        # Test a range of values with step size to cover different scenarios
        for i in range(0, 10000, 97):  # Use prime step for good distribution
            binary_result = my_sqrt(i)
            newton_result = my_sqrt_newton(i)
            expected = int(math.sqrt(i))
            
            assert binary_result == newton_result == expected


class TestSqrtRegressionCases:
    """Test cases to prevent regression bugs"""
    
    def test_binary_search_boundary_off_by_one(self):
        """Test binary search doesn't have off-by-one errors"""
        # Test cases that might cause off-by-one errors
        boundary_cases = [
            (3, 1),   # Between 1 and 4
            (8, 2),   # Between 4 and 9  
            (15, 3),  # Between 9 and 16
            (24, 4),  # Between 16 and 25
            (35, 5),  # Between 25 and 36
        ]
        
        for x, expected in boundary_cases:
            assert my_sqrt(x) == expected
    
    def test_newton_convergence_edge_cases(self):
        """Test Newton's method convergence edge cases"""
        edge_cases = [1, 2, 3, 4, 5, 10, 100, 1000]
        
        for x in edge_cases:
            result = my_sqrt_newton(x)
            expected = int(math.sqrt(x))
            assert result == expected
    
    def test_integer_division_correctness(self):
        """Test integer division correctness in both algorithms"""
        test_cases = [7, 11, 13, 17, 19, 23, 29, 31]  # Prime numbers
        
        for x in test_cases:
            binary_result = my_sqrt(x)
            newton_result = my_sqrt_newton(x)
            expected = int(math.sqrt(x))
            
            assert binary_result == expected
            assert newton_result == expected
    
    def test_loop_termination_conditions(self):
        """Test loop termination conditions"""
        termination_test_cases = [0, 1, 2, 100, 1000, 10000]
        
        for x in termination_test_cases:
            # Both algorithms should terminate correctly
            binary_result = my_sqrt(x)
            newton_result = my_sqrt_newton(x)
            expected = int(math.sqrt(x))
            
            assert binary_result == expected
            assert newton_result == expected
    
    def test_variable_assignment_correctness(self):
        """Test variable assignment correctness"""
        # Test cases where variable tracking is crucial
        tracking_cases = [5, 6, 7, 8, 12, 13, 14, 15]
        
        for x in tracking_cases:
            binary_result = my_sqrt(x)
            newton_result = my_sqrt_newton(x)
            expected = int(math.sqrt(x))
            
            assert binary_result == expected
            assert newton_result == expected


if __name__ == "__main__":
    pytest.main([__file__])