"""
Comprehensive pytest unit tests for pascals_triangle.py

Tests cover:
- All code paths and edge cases
- Boundary conditions
- Performance considerations
- Error handling validation
- Multiple implementation variants
"""

import pytest
import time
from typing import List, Callable
from leetcode_problems.pascals_triangle import (
    generate,
    generate_optimized,
    generate_mathematical
)


class TestPascalsTriangle:
    """Test suite for all Pascal's triangle implementations."""
    
    # All implementations to test
    IMPLEMENTATIONS = [
        generate,
        generate_optimized,
        generate_mathematical
    ]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_basic_examples(self, func: Callable):
        """Test basic examples from problem description."""
        # Example 1: numRows = 5
        result = func(5)
        expected = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
        assert result == expected
        
        # Example 2: numRows = 1
        result = func(1)
        expected = [[1]]
        assert result == expected
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_edge_case_zero_rows(self, func: Callable):
        """Test edge case: zero rows."""
        result = func(0)
        assert result == []
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_edge_case_negative_rows(self, func: Callable):
        """Test edge case: negative rows."""
        result = func(-1)
        assert result == []
        
        result = func(-5)
        assert result == []
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_single_row(self, func: Callable):
        """Test single row case."""
        result = func(1)
        assert result == [[1]]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_two_rows(self, func: Callable):
        """Test two rows case."""
        result = func(2)
        expected = [[1], [1, 1]]
        assert result == expected
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_three_rows(self, func: Callable):
        """Test three rows case."""
        result = func(3)
        expected = [[1], [1, 1], [1, 2, 1]]
        assert result == expected
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_four_rows(self, func: Callable):
        """Test four rows case."""
        result = func(4)
        expected = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]
        assert result == expected
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_medium_size_triangle(self, func: Callable):
        """Test medium size triangle (10 rows)."""
        result = func(10)
        
        # Verify structure
        assert len(result) == 10
        for i, row in enumerate(result):
            assert len(row) == i + 1
            assert row[0] == 1  # First element is always 1
            assert row[-1] == 1  # Last element is always 1
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_triangle_properties(self, func: Callable):
        """Test mathematical properties of Pascal's triangle."""
        result = func(8)
        
        # Test that each row has correct length
        for i, row in enumerate(result):
            assert len(row) == i + 1, f"Row {i} should have {i+1} elements"
        
        # Test that first and last elements are always 1
        for i, row in enumerate(result):
            assert row[0] == 1, f"First element of row {i} should be 1"
            assert row[-1] == 1, f"Last element of row {i} should be 1"
        
        # Test symmetry property
        for row in result:
            assert row == row[::-1], "Each row should be symmetric"
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_pascal_triangle_values(self, func: Callable):
        """Test specific known values in Pascal's triangle."""
        result = func(6)
        
        # Test specific known values
        assert result[0] == [1]
        assert result[1] == [1, 1]
        assert result[2] == [1, 2, 1]
        assert result[3] == [1, 3, 3, 1]
        assert result[4] == [1, 4, 6, 4, 1]
        assert result[5] == [1, 5, 10, 10, 5, 1]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_sum_of_rows(self, func: Callable):
        """Test that sum of each row equals 2^n."""
        result = func(10)
        
        for i, row in enumerate(result):
            expected_sum = 2 ** i
            actual_sum = sum(row)
            assert actual_sum == expected_sum, f"Sum of row {i} should be {expected_sum}, got {actual_sum}"
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_binomial_coefficients(self, func: Callable):
        """Test that values match binomial coefficients."""
        result = func(7)
        
        # Row 6 should be [1, 6, 15, 20, 15, 6, 1]
        expected_row_6 = [1, 6, 15, 20, 15, 6, 1]
        assert result[6] == expected_row_6
        
        # Test some specific binomial coefficients
        # C(5,2) = 10, should be at result[5][2]
        assert result[5][2] == 10
        
        # C(6,3) = 20, should be at result[6][3]
        assert result[6][3] == 20
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_return_type_structure(self, func: Callable):
        """Test return type and structure."""
        result = func(5)
        
        # Should return list of lists
        assert isinstance(result, list)
        for row in result:
            assert isinstance(row, list)
            for element in row:
                assert isinstance(element, int)
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_constraint_boundary_values(self, func: Callable):
        """Test boundary values from constraints."""
        # Test minimum valid value
        result = func(1)
        assert result == [[1]]
        
        # Test maximum constraint value
        result = func(30)
        assert len(result) == 30
        assert len(result[29]) == 30  # Last row should have 30 elements
        
        # Verify structure is correct for large triangle
        for i, row in enumerate(result):
            assert len(row) == i + 1
            assert row[0] == 1
            assert row[-1] == 1


class TestPerformance:
    """Performance tests for Pascal's triangle implementations."""
    
    def test_performance_comparison(self):
        """Compare performance of different implementations."""
        test_size = 20
        results = {}
        
        for func in TestPascalsTriangle.IMPLEMENTATIONS:
            start_time = time.perf_counter()
            result = func(test_size)
            end_time = time.perf_counter()
            
            results[func.__name__] = end_time - start_time
            
            # Verify correctness
            assert len(result) == test_size
        
        # All implementations should complete quickly
        for func_name, duration in results.items():
            assert duration < 0.1, f"{func_name} took too long: {duration:.4f}s"
    
    def test_large_triangle_performance(self):
        """Test performance with large triangle."""
        large_size = 30  # Maximum constraint
        
        for func in TestPascalsTriangle.IMPLEMENTATIONS:
            start_time = time.perf_counter()
            result = func(large_size)
            end_time = time.perf_counter()
            
            duration = end_time - start_time
            assert duration < 1.0, f"{func.__name__} took too long for size {large_size}: {duration:.4f}s"
            
            # Verify result structure
            assert len(result) == large_size
            assert len(result[-1]) == large_size
    
    def test_quadratic_time_complexity(self):
        """Test that implementations have reasonable time complexity."""
        sizes = [10, 15, 20]
        
        for func in TestPascalsTriangle.IMPLEMENTATIONS:
            times = []
            
            for size in sizes:
                start_time = time.perf_counter()
                func(size)
                end_time = time.perf_counter()
                times.append(end_time - start_time)
            
            # Time should scale reasonably (quadratic is expected)
            if times[0] > 0:
                ratio = times[2] / times[0]
                assert ratio < 10, f"{func.__name__} time scaling may be too high: ratio={ratio:.2f}"
    
    def test_memory_efficiency(self):
        """Test memory usage is reasonable."""
        import sys
        
        for func in TestPascalsTriangle.IMPLEMENTATIONS:
            result = func(20)
            
            # Calculate expected memory usage
            expected_elements = sum(range(1, 21))  # 1+2+3+...+20
            
            # Count actual elements
            actual_elements = sum(len(row) for row in result)
            assert actual_elements == expected_elements
            
            # Verify no excessive memory usage
            total_size = sys.getsizeof(result)
            for row in result:
                total_size += sys.getsizeof(row)
                for element in row:
                    total_size += sys.getsizeof(element)
            
            # Should be reasonable (less than 10KB for size 20)
            assert total_size < 10000, f"Memory usage too high: {total_size} bytes"


class TestErrorHandling:
    """Error handling and edge case tests."""
    
    def test_none_input_handling(self):
        """Test handling of None input."""
        for func in TestPascalsTriangle.IMPLEMENTATIONS:
            try:
                result = func(None)
                # If no exception, should handle gracefully
                assert result == [] or isinstance(result, list)
            except (TypeError, AttributeError):
                # Expected behavior for functions that don't handle None
                pass
    
    def test_float_input_handling(self):
        """Test handling of float input."""
        for func in TestPascalsTriangle.IMPLEMENTATIONS:
            try:
                result = func(5.5)
                # If no exception, should handle gracefully
                assert isinstance(result, list)
            except (TypeError, ValueError):
                # Expected behavior for functions that don't handle floats
                pass
    
    def test_string_input_handling(self):
        """Test handling of string input."""
        for func in TestPascalsTriangle.IMPLEMENTATIONS:
            try:
                result = func("5")
                # If no exception, should handle gracefully
                assert isinstance(result, list)
            except (TypeError, ValueError):
                # Expected behavior for functions that don't handle strings
                pass
    
    def test_boolean_input_handling(self):
        """Test handling of boolean input."""
        for func in TestPascalsTriangle.IMPLEMENTATIONS:
            try:
                # In Python, True == 1, False == 0
                result_true = func(True)
                result_false = func(False)
                
                # Should behave like integers
                assert result_true == [[1]]
                assert result_false == []
            except (TypeError, ValueError):
                # Some implementations might reject boolean input
                pass
    
    def test_very_large_input(self):
        """Test handling of very large input."""
        for func in TestPascalsTriangle.IMPLEMENTATIONS:
            try:
                # Test with input larger than constraint
                result = func(100)
                # If it completes, verify structure
                assert isinstance(result, list)
                assert len(result) == 100
            except (MemoryError, OverflowError):
                # Expected for very large inputs
                pass


class TestAlgorithmSpecificCases:
    """Tests for algorithm-specific edge cases."""
    
    def test_generate_basic_algorithm_paths(self):
        """Test specific paths in the basic generate algorithm."""
        # Test the row initialization and filling logic
        result = generate(4)
        
        # Verify each row is constructed correctly
        assert result[0] == [1]  # First row
        assert result[1] == [1, 1]  # Second row
        assert result[2] == [1, 2, 1]  # Third row with middle element
        assert result[3] == [1, 3, 3, 1]  # Fourth row with two middle elements
    
    def test_generate_optimized_algorithm_paths(self):
        """Test specific paths in the optimized generate algorithm."""
        # Test the direct construction logic
        result = generate_optimized(5)
        
        # Should produce same result as basic algorithm
        expected = generate(5)
        assert result == expected
    
    def test_generate_mathematical_algorithm_paths(self):
        """Test specific paths in the mathematical generate algorithm."""
        # Test the binomial coefficient calculation
        result = generate_mathematical(6)
        
        # Should produce same result as other algorithms
        expected = generate(6)
        assert result == expected
        
        # Test specific mathematical properties
        # C(5,0) = C(5,5) = 1
        assert result[5][0] == 1
        assert result[5][5] == 1
        
        # C(5,1) = C(5,4) = 5
        assert result[5][1] == 5
        assert result[5][4] == 5
    
    def test_edge_cases_in_loops(self):
        """Test edge cases that might cause issues in loops."""
        for func in TestPascalsTriangle.IMPLEMENTATIONS:
            # Test cases that exercise loop boundaries
            edge_cases = [0, 1, 2, 3]
            
            for num_rows in edge_cases:
                result = func(num_rows)
                
                if num_rows <= 0:
                    assert result == []
                else:
                    assert len(result) == num_rows
                    for i, row in enumerate(result):
                        assert len(row) == i + 1


class TestConsistencyAcrossImplementations:
    """Test consistency across all implementations."""
    
    def test_consistency_comprehensive(self):
        """Test that all implementations give consistent results."""
        test_cases = [0, 1, 2, 3, 4, 5, 8, 10, 15, 20]
        
        for num_rows in test_cases:
            results = []
            for func in TestPascalsTriangle.IMPLEMENTATIONS:
                results.append(func(num_rows))
            
            # All implementations should give the same result
            for i in range(1, len(results)):
                assert results[i] == results[0], \
                    f"Inconsistent results for {num_rows} rows: {[f.__name__ for f in TestPascalsTriangle.IMPLEMENTATIONS]}"
    
    def test_mathematical_properties_consistency(self):
        """Test that mathematical properties hold across implementations."""
        for func in TestPascalsTriangle.IMPLEMENTATIONS:
            result = func(12)
            
            # Test Pascal's identity: C(n,k) = C(n-1,k-1) + C(n-1,k)
            for n in range(2, 12):
                for k in range(1, n):
                    pascal_identity = result[n-1][k-1] + result[n-1][k]
                    assert result[n][k] == pascal_identity, \
                        f"Pascal's identity failed at ({n},{k}) for {func.__name__}"
    
    def test_boundary_consistency(self):
        """Test consistency at boundary values."""
        boundary_cases = [0, 1, 30]  # Including constraint boundaries
        
        for num_rows in boundary_cases:
            results = []
            for func in TestPascalsTriangle.IMPLEMENTATIONS:
                try:
                    results.append(func(num_rows))
                except (MemoryError, OverflowError):
                    results.append(None)
            
            # Filter out None results and check consistency
            valid_results = [r for r in results if r is not None]
            if len(valid_results) > 1:
                for i in range(1, len(valid_results)):
                    assert valid_results[i] == valid_results[0], \
                        f"Inconsistent boundary results for {num_rows} rows"


class TestMathematicalCorrectness:
    """Test mathematical correctness of Pascal's triangle."""
    
    def test_binomial_theorem_verification(self):
        """Test that triangle values satisfy binomial theorem."""
        result = generate(8)
        
        # For (x+y)^n, coefficients are the nth row of Pascal's triangle
        # Test with x=1, y=1: (1+1)^n = 2^n = sum of nth row
        for n, row in enumerate(result):
            assert sum(row) == 2**n, f"Binomial theorem failed for row {n}"
    
    def test_hockey_stick_identity(self):
        """Test hockey stick identity pattern exists in Pascal's triangle."""
        result = generate(10)
        
        # Simplified test: verify that diagonal sums follow expected patterns
        # Hockey stick identity: C(r,r) + C(r+1,r) + ... + C(n,r) = C(n+1,r+1)
        # Test one specific case: C(2,2) + C(3,2) + C(4,2) = C(5,3)
        diagonal_sum = result[2][2] + result[3][2] + result[4][2]  # 1 + 3 + 6 = 10
        expected = result[5][3]  # C(5,3) = 10
        assert diagonal_sum == expected, f"Hockey stick identity failed: {diagonal_sum} != {expected}"
    
    def test_symmetry_property(self):
        """Test that each row is symmetric."""
        result = generate(15)
        
        for i, row in enumerate(result):
            assert row == row[::-1], f"Row {i} is not symmetric: {row}"
    
    def test_specific_known_values(self):
        """Test specific known values in Pascal's triangle."""
        result = generate(20)
        
        # Test some well-known values
        known_values = [
            (4, 2, 6),    # C(4,2) = 6
            (6, 3, 20),   # C(6,3) = 20
            (8, 4, 70),   # C(8,4) = 70
            (10, 5, 252), # C(10,5) = 252
        ]
        
        for n, k, expected in known_values:
            if n < len(result) and k < len(result[n]):
                assert result[n][k] == expected, \
                    f"C({n},{k}) should be {expected}, got {result[n][k]}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])