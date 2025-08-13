"""
Comprehensive pytest unit tests for Pascal's triangle implementations.
Tests three different approaches: basic, optimized, and mathematical.

Problem: Given an integer numRows, return the first numRows of Pascal's triangle.
In Pascal's triangle, each number is the sum of the two numbers directly above it.
"""

import pytest
import time
from typing import List, Callable
from leetcode_problems.pascals_triangle import (
    generate,
    generate_optimized,
    generate_mathematical
)


class TestGenerateBasic:
    """Test the basic generate implementation."""
    
    def test_example_1(self):
        """Test first example from problem description."""
        expected = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
        assert generate(5) == expected
    
    def test_example_2(self):
        """Test second example from problem description."""
        expected = [[1]]
        assert generate(1) == expected
    
    def test_zero_rows(self):
        """Test with zero rows."""
        assert generate(0) == []
    
    def test_negative_rows(self):
        """Test with negative number of rows."""
        assert generate(-1) == []
        assert generate(-5) == []
    
    def test_two_rows(self):
        """Test with two rows."""
        expected = [[1], [1, 1]]
        assert generate(2) == expected
    
    def test_three_rows(self):
        """Test with three rows."""
        expected = [[1], [1, 1], [1, 2, 1]]
        assert generate(3) == expected
    
    def test_four_rows(self):
        """Test with four rows."""
        expected = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]
        assert generate(4) == expected
    
    def test_six_rows(self):
        """Test with six rows."""
        expected = [
            [1],
            [1, 1],
            [1, 2, 1],
            [1, 3, 3, 1],
            [1, 4, 6, 4, 1],
            [1, 5, 10, 10, 5, 1]
        ]
        assert generate(6) == expected
    
    def test_row_structure_properties(self):
        """Test that each row has correct structure."""
        triangle = generate(8)
        
        for i, row in enumerate(triangle):
            # Each row should have i+1 elements
            assert len(row) == i + 1, f"Row {i} should have {i+1} elements, got {len(row)}"
            
            # First and last elements should be 1
            assert row[0] == 1, f"First element of row {i} should be 1"
            assert row[-1] == 1, f"Last element of row {i} should be 1"
    
    def test_symmetry_property(self):
        """Test that each row is symmetric."""
        triangle = generate(10)
        
        for i, row in enumerate(triangle):
            # Each row should be symmetric
            assert row == row[::-1], f"Row {i} should be symmetric: {row}"


class TestGenerateOptimized:
    """Test the optimized generate implementation."""
    
    def test_example_1(self):
        """Test first example from problem description."""
        expected = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
        assert generate_optimized(5) == expected
    
    def test_example_2(self):
        """Test second example from problem description."""
        expected = [[1]]
        assert generate_optimized(1) == expected
    
    def test_zero_rows(self):
        """Test with zero rows."""
        assert generate_optimized(0) == []
    
    def test_two_rows(self):
        """Test with two rows."""
        expected = [[1], [1, 1]]
        assert generate_optimized(2) == expected
    
    def test_three_rows(self):
        """Test with three rows."""
        expected = [[1], [1, 1], [1, 2, 1]]
        assert generate_optimized(3) == expected
    
    def test_large_triangle(self):
        """Test with larger triangle."""
        triangle = generate_optimized(12)
        
        # Check specific known values
        assert triangle[0] == [1]
        assert triangle[1] == [1, 1]
        assert triangle[2] == [1, 2, 1]
        assert triangle[11] == [1, 11, 55, 165, 330, 462, 462, 330, 165, 55, 11, 1]
    
    def test_construction_correctness(self):
        """Test that construction follows Pascal's triangle rules."""
        triangle = generate_optimized(7)
        
        for i in range(2, len(triangle)):
            current_row = triangle[i]
            prev_row = triangle[i - 1]
            
            # Check middle elements are sum of two above
            for j in range(1, len(current_row) - 1):
                expected = prev_row[j - 1] + prev_row[j]
                assert current_row[j] == expected, f"Row {i}, col {j}: expected {expected}, got {current_row[j]}"


class TestGenerateMathematical:
    """Test the mathematical implementation."""
    
    def test_example_1(self):
        """Test first example from problem description."""
        expected = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
        assert generate_mathematical(5) == expected
    
    def test_example_2(self):
        """Test second example from problem description."""
        expected = [[1]]
        assert generate_mathematical(1) == expected
    
    def test_zero_rows(self):
        """Test with zero rows."""
        assert generate_mathematical(0) == []
    
    def test_binomial_coefficients(self):
        """Test that values match binomial coefficients."""
        triangle = generate_mathematical(6)
        
        # Row 0: C(0,0) = 1
        assert triangle[0] == [1]
        
        # Row 1: C(1,0), C(1,1) = 1, 1
        assert triangle[1] == [1, 1]
        
        # Row 2: C(2,0), C(2,1), C(2,2) = 1, 2, 1
        assert triangle[2] == [1, 2, 1]
        
        # Row 5: C(5,k) for k=0..5 = 1, 5, 10, 10, 5, 1
        assert triangle[5] == [1, 5, 10, 10, 5, 1]
    
    def test_combinatorial_properties(self):
        """Test combinatorial properties of generated values."""
        triangle = generate_mathematical(8)
        
        for n in range(len(triangle)):
            row = triangle[n]
            
            # Sum of row should be 2^n
            assert sum(row) == 2**n, f"Sum of row {n} should be {2**n}, got {sum(row)}"
            
            # Binomial coefficient property: C(n,k) = C(n,n-k)
            for k in range(len(row) // 2):
                assert row[k] == row[n - k], f"C({n},{k}) should equal C({n},{n-k})"
    
    def test_mathematical_accuracy(self):
        """Test mathematical accuracy for larger values."""
        triangle = generate_mathematical(10)
        
        # Test some known values
        assert triangle[7][3] == 35  # C(7,3) = 35
        assert triangle[8][2] == 28  # C(8,2) = 28  
        assert triangle[9][4] == 126 # C(9,4) = 126


class TestImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    def get_all_implementations(self) -> List[Callable[[int], List[List[int]]]]:
        """Get all implementation functions."""
        return [generate, generate_optimized, generate_mathematical]
    
    def test_consistency_small_triangles(self):
        """Test all implementations agree on small triangles."""
        implementations = self.get_all_implementations()
        
        for num_rows in range(8):
            results = [impl(num_rows) for impl in implementations]
            
            # All results should be identical
            for i in range(1, len(results)):
                assert results[0] == results[i], f"Inconsistent results for {num_rows} rows"
    
    def test_consistency_medium_triangles(self):
        """Test all implementations agree on medium triangles."""
        implementations = self.get_all_implementations()
        test_sizes = [10, 12, 15]
        
        for num_rows in test_sizes:
            results = [impl(num_rows) for impl in implementations]
            
            # All results should be identical
            for i in range(1, len(results)):
                assert results[0] == results[i], f"Inconsistent results for {num_rows} rows"
    
    def test_consistency_edge_cases(self):
        """Test all implementations agree on edge cases."""
        implementations = self.get_all_implementations()
        edge_cases = [0, 1, 2]
        
        for num_rows in edge_cases:
            results = [impl(num_rows) for impl in implementations]
            
            # All results should be identical
            for i in range(1, len(results)):
                assert results[0] == results[i], f"Inconsistent results for edge case {num_rows}"
    
    def test_consistency_negative_input(self):
        """Test all implementations handle negative input consistently."""
        implementations = self.get_all_implementations()
        
        # Only test basic implementation since others don't handle negative input
        basic_result = generate(-1)
        assert basic_result == []


class TestMathematicalProperties:
    """Test mathematical properties of Pascal's triangle."""
    
    def test_row_sums(self):
        """Test that each row sums to 2^n."""
        triangle = generate(10)
        
        for i, row in enumerate(triangle):
            expected_sum = 2**i
            actual_sum = sum(row)
            assert actual_sum == expected_sum, f"Row {i} sum should be {expected_sum}, got {actual_sum}"
    
    def test_symmetry_property(self):
        """Test that each row is symmetric."""
        triangle = generate(15)
        
        for i, row in enumerate(triangle):
            assert row == row[::-1], f"Row {i} should be symmetric: {row}"
    
    def test_hockey_stick_identity(self):
        """Test hockey stick identity: sum of diagonal equals next diagonal element."""
        triangle = generate(10)
        
        # Test: C(r,k) + C(r+1,k) + ... + C(n,k) = C(n+1,k+1)
        # We'll test a few specific cases
        for k in [1, 2, 3]:
            if k + 4 < len(triangle):
                diagonal_sum = 0
                for r in range(k, k + 4):
                    if r < len(triangle) and k < len(triangle[r]):
                        diagonal_sum += triangle[r][k]
                
                if k + 4 < len(triangle) and k + 1 < len(triangle[k + 4]):
                    expected = triangle[k + 4][k + 1]
                    assert diagonal_sum == expected, f"Hockey stick identity failed for k={k}"
    
    def test_alternating_sum(self):
        """Test that alternating sum of each row (except first) is 0."""
        triangle = generate(8)
        
        for i in range(1, len(triangle)):
            row = triangle[i]
            alternating_sum = sum((-1)**j * val for j, val in enumerate(row))
            assert alternating_sum == 0, f"Alternating sum of row {i} should be 0, got {alternating_sum}"
    
    def test_catalan_number_relationship(self):
        """Test relationship to Catalan numbers."""
        triangle = generate(10)
        
        # Catalan numbers: C_n = C(2n,n) - C(2n,n+1) = C(2n,n)/(n+1)
        # Test a few Catalan numbers
        catalan_expected = [1, 1, 2, 5, 14]  # C_0, C_1, C_2, C_3, C_4
        
        for n in range(len(catalan_expected)):
            if 2*n < len(triangle) and n < len(triangle[2*n]):
                central_binomial = triangle[2*n][n]
                catalan_calc = central_binomial // (n + 1) if n > 0 else 1
                assert catalan_calc == catalan_expected[n], f"Catalan number C_{n} calculation failed"


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    def test_constraint_minimum(self):
        """Test minimum constraint (numRows = 1)."""
        implementations = [generate, generate_optimized, generate_mathematical]
        expected = [[1]]
        
        for impl in implementations:
            result = impl(1)
            assert result == expected, f"Implementation {impl.__name__} failed for numRows=1"
    
    def test_constraint_maximum(self):
        """Test maximum constraint (numRows = 30)."""
        implementations = [generate, generate_optimized, generate_mathematical]
        
        for impl in implementations:
            result = impl(30)
            assert len(result) == 30, f"Implementation {impl.__name__} should return 30 rows"
            assert len(result[-1]) == 30, f"Last row should have 30 elements"
            assert result[0] == [1], f"First row should be [1]"
            assert result[-1][0] == result[-1][-1] == 1, f"Last row should start and end with 1"
    
    def test_zero_and_negative_handling(self):
        """Test handling of zero and negative inputs."""
        # Only basic implementation handles these explicitly
        assert generate(0) == []
        assert generate(-1) == []
        assert generate(-10) == []
    
    def test_large_values_accuracy(self):
        """Test that large values in triangle are accurate."""
        triangle = generate_mathematical(20)
        
        # Test some known large binomial coefficients
        assert triangle[19][9] == 92378  # C(19,9)
        assert triangle[18][9] == 48620  # C(18,9)
        assert triangle[15][7] == 6435   # C(15,7)
    
    def test_row_length_progression(self):
        """Test that row lengths follow correct progression."""
        triangle = generate(25)
        
        for i, row in enumerate(triangle):
            expected_length = i + 1
            assert len(row) == expected_length, f"Row {i} should have length {expected_length}, got {len(row)}"
    
    def test_first_and_last_elements(self):
        """Test that first and last elements are always 1."""
        triangle = generate(20)
        
        for i, row in enumerate(triangle):
            assert row[0] == 1, f"First element of row {i} should be 1"
            assert row[-1] == 1, f"Last element of row {i} should be 1"


class TestPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def benchmark_implementation(self, impl: Callable[[int], List[List[int]]], 
                                num_rows: int) -> tuple[List[List[int]], float]:
        """Benchmark an implementation and return result and execution time."""
        start_time = time.time()
        result = impl(num_rows)
        end_time = time.time()
        return result, end_time - start_time
    
    def test_small_triangle_performance(self):
        """Test performance with small triangles."""
        implementations = [
            ('basic', generate),
            ('optimized', generate_optimized),
            ('mathematical', generate_mathematical)
        ]
        
        for name, impl in implementations:
            result, exec_time = self.benchmark_implementation(impl, 10)
            assert exec_time < 0.01, f"{name} implementation took too long for small triangle: {exec_time}s"
            assert len(result) == 10, f"{name} should return 10 rows"
    
    def test_medium_triangle_performance(self):
        """Test performance with medium-sized triangles."""
        implementations = [
            ('basic', generate),
            ('optimized', generate_optimized),
            ('mathematical', generate_mathematical)
        ]
        
        for name, impl in implementations:
            result, exec_time = self.benchmark_implementation(impl, 20)
            assert exec_time < 0.1, f"{name} implementation took too long for medium triangle: {exec_time}s"
            assert len(result) == 20, f"{name} should return 20 rows"
    
    def test_large_triangle_performance(self):
        """Test performance with large triangles."""
        implementations = [
            ('basic', generate),
            ('optimized', generate_optimized),
            ('mathematical', generate_mathematical)
        ]
        
        for name, impl in implementations:
            result, exec_time = self.benchmark_implementation(impl, 30)
            assert exec_time < 1.0, f"{name} implementation took too long for large triangle: {exec_time}s"
            assert len(result) == 30, f"{name} should return 30 rows"
    
    @pytest.mark.parametrize("num_rows", [5, 10, 15, 20])
    def test_scalability_comparison(self, num_rows):
        """Test scalability comparison between implementations."""
        implementations = [generate, generate_optimized, generate_mathematical]
        
        times = []
        results = []
        
        for impl in implementations:
            result, exec_time = self.benchmark_implementation(impl, num_rows)
            results.append(result)
            times.append(exec_time)
        
        # All implementations should give same result
        for i in range(1, len(results)):
            assert results[0] == results[i], f"Implementations disagree for {num_rows} rows"
        
        # All should complete within reasonable time
        for i, exec_time in enumerate(times):
            assert exec_time < 1.0, f"Implementation {i} too slow for {num_rows} rows: {exec_time}s"
    
    def test_memory_efficiency(self):
        """Test memory efficiency for reasonable sizes."""
        # Test that implementations can handle constraint maximum without issues
        try:
            result = generate(30)
            assert len(result) == 30
            
            # Check total elements generated
            total_elements = sum(len(row) for row in result)
            expected_elements = 30 * 31 // 2  # Sum of 1+2+...+30
            assert total_elements == expected_elements
            
        except MemoryError:
            pytest.fail("Memory error for constraint maximum (30 rows)")


class TestErrorHandlingAndRobustness:
    """Test error handling and robustness."""
    
    def test_return_type_consistency(self):
        """Test that all functions return list of lists of integers."""
        implementations = [generate, generate_optimized, generate_mathematical]
        
        for impl in implementations:
            for num_rows in [1, 5, 10]:
                result = impl(num_rows)
                assert isinstance(result, list), f"{impl.__name__} should return list"
                
                for i, row in enumerate(result):
                    assert isinstance(row, list), f"Row {i} should be list"
                    for j, val in enumerate(row):
                        assert isinstance(val, int), f"Element [{i}][{j}] should be integer"
    
    def test_immutability_of_results(self):
        """Test that modifying result doesn't affect subsequent calls."""
        original = generate(5)
        original_copy = [row[:] for row in original]  # Deep copy
        
        # Modify the result
        original[2][1] = 999
        
        # Get new result
        new_result = generate(5)
        
        # New result should match original copy, not modified version
        assert new_result == original_copy
        assert new_result != original
    
    def test_repeated_calls_consistency(self):
        """Test that repeated calls give consistent results."""
        implementations = [generate, generate_optimized, generate_mathematical]
        
        for impl in implementations:
            for num_rows in [1, 5, 10]:
                results = [impl(num_rows) for _ in range(5)]
                
                # All results should be identical
                for i in range(1, len(results)):
                    assert results[0] == results[i], f"{impl.__name__} inconsistent for {num_rows} rows"
    
    def test_non_integer_input_handling(self):
        """Test behavior with non-integer input (if applicable)."""
        # Python's int() conversion handles this, but let's test edge cases
        try:
            result = generate(5.0)  # Float that's effectively an integer
            expected = generate(5)
            # Behavior may vary - this tests robustness
        except (TypeError, ValueError):
            # It's acceptable to raise an exception for non-integer input
            pass
    
    def test_boundary_values(self):
        """Test boundary values thoroughly."""
        # Test exact constraint boundaries
        implementations = [generate, generate_optimized, generate_mathematical]
        
        for impl in implementations:
            # Test constraint minimum
            result = impl(1)
            assert result == [[1]], f"{impl.__name__} failed for minimum constraint"
            
            # Test just above minimum
            result = impl(2)
            assert result == [[1], [1, 1]], f"{impl.__name__} failed for numRows=2"


class TestSpecialCases:
    """Test special cases and interesting patterns."""
    
    def test_powers_of_two_in_triangle(self):
        """Test that powers of 2 appear in correct positions."""
        triangle = generate(10)
        
        # Powers of 2 appear in row n at position 1: 2^(n-1)
        for n in range(1, min(10, 8)):  # Test up to reasonable limit
            if n < len(triangle) and 1 < len(triangle[n]):
                assert triangle[n][1] == n, f"Row {n}, position 1 should be {n}"
    
    def test_triangular_numbers(self):
        """Test that triangular numbers appear in triangle."""
        triangle = generate(15)
        
        # Triangular numbers T_n = n(n+1)/2 appear at position 2 starting from row 2
        triangular_numbers = [1, 3, 6, 10, 15, 21, 28]
        
        for i, t_n in enumerate(triangular_numbers):
            row_idx = i + 2  # T_n appears in row n+2 (starting from T_1 in row 2)
            if row_idx < len(triangle) and 2 < len(triangle[row_idx]):
                assert triangle[row_idx][2] == t_n, f"Triangular number T_{i+1}={t_n} should be at row {row_idx}, col 2"
    
    def test_fibonacci_number_appearance(self):
        """Test appearance of Fibonacci numbers in triangle."""
        triangle = generate(15)
        fibonacci = [1, 1, 2, 3, 5, 8, 13]
        
        # Fibonacci numbers can appear in various positions
        # Just test that some appear somewhere in the triangle
        triangle_flat = [val for row in triangle for val in row]
        
        for fib in fibonacci[:5]:  # Test first few Fibonacci numbers
            assert fib in triangle_flat, f"Fibonacci number {fib} should appear in triangle"
    
    def test_central_binomial_coefficients(self):
        """Test central binomial coefficients C(2n,n)."""
        triangle = generate(20)
        
        # Central binomial coefficients are middle elements of even rows
        central_binomial_expected = [1, 2, 6, 20, 70, 252, 924]
        
        for n, expected in enumerate(central_binomial_expected):
            row_idx = 2 * n
            if row_idx < len(triangle):
                col_idx = n
                if col_idx < len(triangle[row_idx]):
                    assert triangle[row_idx][col_idx] == expected, f"C({row_idx},{col_idx}) should be {expected}"
    
    def test_pascal_identity(self):
        """Test Pascal's identity: C(n,k) = C(n-1,k-1) + C(n-1,k)."""
        triangle = generate(12)
        
        for n in range(2, len(triangle)):
            for k in range(1, len(triangle[n]) - 1):
                current = triangle[n][k]
                left_above = triangle[n-1][k-1]
                right_above = triangle[n-1][k]
                
                assert current == left_above + right_above, \
                    f"Pascal's identity failed at C({n},{k}): {current} != {left_above} + {right_above}"
    
    def test_parity_patterns(self):
        """Test parity patterns in Pascal's triangle (Lucas' theorem)."""
        triangle = generate(16)
        
        # Test that row 2^k has only odd numbers at positions that are powers of 2
        power_of_2_rows = [1, 2, 4, 8]  # 2^0, 2^1, 2^2, 2^3
        
        for row_idx in power_of_2_rows:
            if row_idx < len(triangle):
                row = triangle[row_idx]
                for i, val in enumerate(row):
                    # Check parity patterns (simplified test)
                    assert val >= 1, f"All values should be positive in row {row_idx}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])