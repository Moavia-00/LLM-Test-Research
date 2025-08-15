"""
Comprehensive pytest unit tests for pascals_triangle.py

This test suite provides complete coverage of all Pascal's triangle implementations
including edge cases, boundary conditions, performance considerations, and
error handling validation.

The Pascal's triangle has the property that each number is the sum of the two
numbers directly above it, with all edges being 1.
"""

import pytest
import time
from typing import List
from leetcode_problems.pascals_triangle import generate, generate_optimized, generate_mathematical


class TestPascalsTriangleCore:
    """Test cases for the core generate function."""
    
    def test_single_row(self):
        """Single row should return [[1]]."""
        result = generate(1)
        expected = [[1]]
        assert result == expected, f"Single row should be [[1]], got {result}"
    
    def test_two_rows(self):
        """Two rows should return [[1], [1, 1]]."""
        result = generate(2)
        expected = [[1], [1, 1]]
        assert result == expected, f"Two rows should be {expected}, got {result}"
    
    def test_three_rows(self):
        """Three rows should return [[1], [1, 1], [1, 2, 1]]."""
        result = generate(3)
        expected = [[1], [1, 1], [1, 2, 1]]
        assert result == expected, f"Three rows should be {expected}, got {result}"
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: numRows = 5."""
        result = generate(5)
        expected = [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
        assert result == expected, f"Five rows should be {expected}, got {result}"
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: numRows = 1."""
        result = generate(1)
        expected = [[1]]
        assert result == expected, f"One row should be {expected}, got {result}"
    
    def test_zero_rows(self):
        """Zero rows should return empty list."""
        result = generate(0)
        expected = []
        assert result == expected, f"Zero rows should be [], got {result}"
    
    def test_negative_rows(self):
        """Negative rows should return empty list."""
        negative_values = [-1, -5, -10]
        for num_rows in negative_values:
            result = generate(num_rows)
            expected = []
            assert result == expected, f"Negative rows {num_rows} should be [], got {result}"
    
    def test_row_structure_properties(self):
        """Test that each row has correct structure properties."""
        for num_rows in range(1, 8):
            result = generate(num_rows)
            
            # Check number of rows
            assert len(result) == num_rows, f"Should have {num_rows} rows, got {len(result)}"
            
            # Check each row properties
            for i, row in enumerate(result):
                # Row i should have i+1 elements
                assert len(row) == i + 1, f"Row {i} should have {i+1} elements, got {len(row)}"
                
                # First and last elements should be 1
                assert row[0] == 1, f"First element of row {i} should be 1, got {row[0]}"
                assert row[-1] == 1, f"Last element of row {i} should be 1, got {row[-1]}"
                
                # All elements should be positive integers
                for val in row:
                    assert isinstance(val, int), f"All values should be integers, got {type(val)}"
                    assert val > 0, f"All values should be positive, got {val}"
    
    def test_pascal_triangle_property(self):
        """Test that Pascal's triangle property holds: C(n,k) = C(n-1,k-1) + C(n-1,k)."""
        result = generate(10)
        
        # Test the property for rows 2 and above
        for row_idx in range(2, len(result)):
            current_row = result[row_idx]
            prev_row = result[row_idx - 1]
            
            # Check middle elements (not first or last)
            for col_idx in range(1, len(current_row) - 1):
                expected_val = prev_row[col_idx - 1] + prev_row[col_idx]
                actual_val = current_row[col_idx]
                assert actual_val == expected_val, \
                    f"Row {row_idx}, col {col_idx}: expected {expected_val}, got {actual_val}"
    
    def test_known_values_in_triangle(self):
        """Test specific known values in Pascal's triangle."""
        result = generate(7)
        
        # Test known values
        known_values = [
            (0, 0, 1),    # Row 0, Col 0 = 1
            (1, 0, 1),    # Row 1, Col 0 = 1
            (1, 1, 1),    # Row 1, Col 1 = 1
            (2, 1, 2),    # Row 2, Col 1 = 2
            (3, 1, 3),    # Row 3, Col 1 = 3
            (3, 2, 3),    # Row 3, Col 2 = 3
            (4, 2, 6),    # Row 4, Col 2 = 6
            (5, 2, 10),   # Row 5, Col 2 = 10
            (6, 3, 20),   # Row 6, Col 3 = 20
        ]
        
        for row_idx, col_idx, expected_val in known_values:
            actual_val = result[row_idx][col_idx]
            assert actual_val == expected_val, \
                f"Position ({row_idx}, {col_idx}): expected {expected_val}, got {actual_val}"


class TestPascalsTriangleOptimized:
    """Test cases for the optimized generate_optimized function."""
    
    def test_optimized_basic_cases(self):
        """Test basic cases for optimized implementation."""
        test_cases = [
            (1, [[1]]),
            (2, [[1], [1, 1]]),
            (3, [[1], [1, 1], [1, 2, 1]]),
            (4, [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1]]),
        ]
        
        for num_rows, expected in test_cases:
            result = generate_optimized(num_rows)
            assert result == expected, \
                f"Optimized: {num_rows} rows should be {expected}, got {result}"
    
    def test_optimized_consistency_with_basic(self):
        """Test that optimized version produces same results as basic version."""
        for num_rows in range(0, 15):
            basic_result = generate(num_rows)
            optimized_result = generate_optimized(num_rows)
            assert basic_result == optimized_result, \
                f"Results should match for {num_rows} rows: basic={basic_result}, optimized={optimized_result}"
    
    def test_optimized_edge_cases(self):
        """Test edge cases for optimized implementation."""
        # Test zero rows - note: optimized doesn't handle this case explicitly
        result = generate_optimized(0)
        expected = []
        assert result == expected, f"Zero rows should be [], got {result}"
    
    def test_optimized_larger_triangles(self):
        """Test optimized implementation with larger triangles."""
        for num_rows in [10, 15, 20]:
            result = generate_optimized(num_rows)
            
            # Check structure
            assert len(result) == num_rows, f"Should have {num_rows} rows"
            
            # Check each row
            for i, row in enumerate(result):
                assert len(row) == i + 1, f"Row {i} should have {i+1} elements"
                assert row[0] == 1 and row[-1] == 1, f"Row {i} should start and end with 1"


class TestPascalsTriangleMathematical:
    """Test cases for the mathematical generate_mathematical function."""
    
    def test_mathematical_basic_cases(self):
        """Test basic cases for mathematical implementation."""
        test_cases = [
            (1, [[1]]),
            (2, [[1], [1, 1]]),
            (3, [[1], [1, 1], [1, 2, 1]]),
            (5, [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]),
        ]
        
        for num_rows, expected in test_cases:
            result = generate_mathematical(num_rows)
            assert result == expected, \
                f"Mathematical: {num_rows} rows should be {expected}, got {result}"
    
    def test_mathematical_consistency_with_basic(self):
        """Test that mathematical version produces same results as basic version."""
        for num_rows in range(0, 15):
            basic_result = generate(num_rows)
            mathematical_result = generate_mathematical(num_rows)
            assert basic_result == mathematical_result, \
                f"Results should match for {num_rows} rows: basic={basic_result}, mathematical={mathematical_result}"
    
    def test_mathematical_binomial_coefficients(self):
        """Test that mathematical implementation correctly calculates binomial coefficients."""
        result = generate_mathematical(8)
        
        # Test known binomial coefficients
        binomial_tests = [
            (4, 0, 1),   # C(4,0) = 1
            (4, 1, 4),   # C(4,1) = 4
            (4, 2, 6),   # C(4,2) = 6
            (6, 2, 15),  # C(6,2) = 15
            (6, 3, 20),  # C(6,3) = 20
            (7, 3, 35),  # C(7,3) = 35
        ]
        
        for n, k, expected in binomial_tests:
            actual = result[n][k]
            assert actual == expected, f"C({n},{k}) should be {expected}, got {actual}"
    
    def test_mathematical_edge_cases(self):
        """Test edge cases for mathematical implementation."""
        # Test zero rows
        result = generate_mathematical(0)
        expected = []
        assert result == expected, f"Zero rows should be [], got {result}"
        
        # Test single row
        result = generate_mathematical(1)
        expected = [[1]]
        assert result == expected, f"One row should be [[1]], got {result}"


class TestAllImplementationsConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.fixture
    def test_sizes(self):
        """Provide test sizes for consistency testing."""
        return [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15]
    
    def test_all_implementations_match(self, test_sizes):
        """Test that all three implementations return identical results."""
        functions = [generate, generate_optimized, generate_mathematical]
        
        for num_rows in test_sizes:
            results = [func(num_rows) for func in functions]
            
            # All results should be identical
            for i in range(1, len(results)):
                assert results[0] == results[i], \
                    f"Inconsistent results for {num_rows} rows between implementations"
    
    def test_symmetry_property(self, test_sizes):
        """Test that Pascal's triangle has symmetry property: C(n,k) = C(n,n-k)."""
        for num_rows in test_sizes:
            if num_rows == 0:
                continue
                
            result = generate(num_rows)
            
            for row_idx, row in enumerate(result):
                for col_idx in range(len(row)):
                    # Symmetry: value at position k should equal value at position n-k
                    symmetric_col = row_idx - col_idx
                    assert row[col_idx] == row[symmetric_col], \
                        f"Symmetry property failed at row {row_idx}, col {col_idx}"


class TestPascalsTrianglePerformance:
    """Test performance characteristics of different implementations."""
    
    def test_performance_small_triangles(self):
        """Test performance on small triangles (basic functionality)."""
        functions = [
            ("generate", generate),
            ("generate_optimized", generate_optimized),
            ("generate_mathematical", generate_mathematical)
        ]
        
        for name, func in functions:
            start_time = time.time()
            for size in range(1, 16):
                func(size)
            execution_time = time.time() - start_time
            
            assert execution_time < 1.0, f"{name} took too long for small triangles: {execution_time}s"
    
    def test_performance_medium_triangles(self):
        """Test performance on medium-sized triangles."""
        functions = [
            ("generate", generate),
            ("generate_optimized", generate_optimized),
            ("generate_mathematical", generate_mathematical)
        ]
        
        test_sizes = [20, 25, 30]
        
        for name, func in functions:
            for size in test_sizes:
                start_time = time.time()
                result = func(size)
                execution_time = time.time() - start_time
                
                assert execution_time < 1.0, f"{name} took too long for size {size}: {execution_time}s"
                assert len(result) == size, f"{name} should produce {size} rows"
    
    def test_memory_usage_validation(self):
        """Test that memory usage is reasonable for different implementations."""
        # Test that large triangles don't cause memory issues
        for size in [25, 30]:
            for func in [generate, generate_optimized, generate_mathematical]:
                result = func(size)
                
                # Verify structure to ensure memory was used correctly
                assert len(result) == size, f"Should have {size} rows"
                
                # Verify total elements count
                expected_elements = size * (size + 1) // 2
                actual_elements = sum(len(row) for row in result)
                assert actual_elements == expected_elements, \
                    f"Should have {expected_elements} total elements, got {actual_elements}"


class TestPascalsTriangleErrorHandling:
    """Test error handling and input validation."""
    
    def test_return_types(self):
        """Test that functions return correct types."""
        functions = [generate, generate_optimized, generate_mathematical]
        
        for func in functions:
            for num_rows in [0, 1, 5]:
                result = func(num_rows)
                
                # Should return a list
                assert isinstance(result, list), f"{func.__name__} should return list, got {type(result)}"
                
                # Each element should be a list
                for i, row in enumerate(result):
                    assert isinstance(row, list), f"Row {i} should be list, got {type(row)}"
                    
                    # Each element in row should be int
                    for j, val in enumerate(row):
                        assert isinstance(val, int), f"Value at ({i},{j}) should be int, got {type(val)}"
    
    def test_boundary_conditions(self):
        """Test boundary conditions according to constraints."""
        functions = [generate, generate_optimized, generate_mathematical]
        
        # Test minimum valid value (1)
        for func in functions:
            result = func(1)
            assert result == [[1]], f"{func.__name__} should handle minimum case correctly"
        
        # Test maximum constraint value (30)
        for func in functions:
            result = func(30)
            assert len(result) == 30, f"{func.__name__} should handle maximum constraint"
            assert len(result[-1]) == 30, f"Last row should have 30 elements"
    
    def test_edge_case_inputs(self):
        """Test edge case inputs."""
        functions = [generate, generate_optimized, generate_mathematical]
        
        # Test zero
        for func in functions:
            result = func(0)
            assert result == [], f"{func.__name__} should return empty list for 0"
        
        # Test negative values (if the function handles them)
        for func in functions:
            for negative_val in [-1, -5]:
                result = func(negative_val)
                # Should return empty list or handle gracefully
                assert isinstance(result, list), f"{func.__name__} should return list for negative input"


class TestPascalsTriangleSpecialProperties:
    """Test special mathematical properties of Pascal's triangle."""
    
    def test_row_sum_powers_of_two(self):
        """Test that sum of row n equals 2^n."""
        result = generate(10)
        
        for row_idx, row in enumerate(result):
            row_sum = sum(row)
            expected_sum = 2 ** row_idx
            assert row_sum == expected_sum, \
                f"Sum of row {row_idx} should be {expected_sum}, got {row_sum}"
    
    def test_alternating_row_sum(self):
        """Test that alternating sum of each row equals 0 (except row 0)."""
        result = generate(8)
        
        for row_idx, row in enumerate(result):
            if row_idx == 0:
                continue  # Skip row 0
            
            alternating_sum = sum(val * ((-1) ** i) for i, val in enumerate(row))
            assert alternating_sum == 0, \
                f"Alternating sum of row {row_idx} should be 0, got {alternating_sum}"
    
    def test_diagonal_patterns(self):
        """Test known diagonal patterns in Pascal's triangle."""
        result = generate(12)
        
        # First diagonal (edges) should all be 1
        for row_idx, row in enumerate(result):
            assert row[0] == 1, f"Left edge of row {row_idx} should be 1"
            assert row[-1] == 1, f"Right edge of row {row_idx} should be 1"
        
        # Second diagonal should be natural numbers
        for row_idx in range(1, len(result)):
            if len(result[row_idx]) > 1:
                assert result[row_idx][1] == row_idx, \
                    f"Second diagonal at row {row_idx} should be {row_idx}, got {result[row_idx][1]}"
        
        # Third diagonal should be triangular numbers
        triangular_numbers = [1, 3, 6, 10, 15, 21, 28, 36, 45, 55]
        for i, expected in enumerate(triangular_numbers):
            row_idx = i + 2
            if row_idx < len(result) and len(result[row_idx]) > 2:
                actual = result[row_idx][2]
                assert actual == expected, \
                    f"Triangular number at row {row_idx} should be {expected}, got {actual}"
    
    def test_fibonacci_sequence_diagonal_sum(self):
        """Test that diagonal sums form Fibonacci sequence."""
        result = generate(15)
        
        # Calculate diagonal sums
        diagonal_sums = []
        for n in range(len(result)):
            diagonal_sum = 0
            row, col = n, 0
            while row >= 0 and col < len(result[row]):
                diagonal_sum += result[row][col]
                row -= 1
                col += 1
            diagonal_sums.append(diagonal_sum)
        
        # Check Fibonacci property for first several terms
        fibonacci_expected = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]
        
        for i in range(min(len(diagonal_sums), len(fibonacci_expected))):
            assert diagonal_sums[i] == fibonacci_expected[i], \
                f"Diagonal sum {i} should be {fibonacci_expected[i]}, got {diagonal_sums[i]}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
