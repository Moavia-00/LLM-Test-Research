import pytest
import time
import random
from leetcode_problems.maximal_rectangle import Solution


class TestMaximalRectangle:
    """Comprehensive test suite for the Maximal Rectangle problem (LeetCode 85)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def run_test_cases(self, test_cases, test_name, method_name="maximalRectangle"):
        """Helper method to run test cases with descriptive error messages."""
        method = getattr(self.solution, method_name)
        for i, (input_data, expected) in enumerate(test_cases):
            result = method(input_data)
            assert result == expected, f"{test_name} - Case {i+1}: input={input_data}, expected={expected}, got={result}"
    
    # Basic functionality tests for maximalRectangle
    def test_empty_matrix(self):
        """Test maximalRectangle with empty matrix."""
        test_cases = [
            ([], 0),  # Empty matrix
        ]
        self.run_test_cases(test_cases, "Empty matrix")
    
    def test_single_element_matrix(self):
        """Test maximalRectangle with single element matrices."""
        test_cases = [
            ([["0"]], 0),  # Single zero
            ([["1"]], 1),  # Single one
        ]
        self.run_test_cases(test_cases, "Single element matrix")
    
    def test_single_row_matrix(self):
        """Test maximalRectangle with single row matrices."""
        test_cases = [
            ([["0", "0", "0"]], 0),           # All zeros
            ([["1", "1", "1"]], 3),           # All ones
            ([["1", "0", "1"]], 1),           # Mixed pattern
            ([["0", "1", "1", "0"]], 2),      # Consecutive ones in middle
            ([["1", "1", "0", "1", "1"]], 2), # Two separate groups
        ]
        self.run_test_cases(test_cases, "Single row matrix")
    
    def test_single_column_matrix(self):
        """Test maximalRectangle with single column matrices."""
        test_cases = [
            ([["0"], ["0"], ["0"]], 0),       # All zeros
            ([["1"], ["1"], ["1"]], 3),       # All ones
            ([["1"], ["0"], ["1"]], 1),       # Mixed pattern
            ([["0"], ["1"], ["1"], ["0"]], 2), # Consecutive ones in middle
            ([["1"], ["1"], ["0"], ["1"], ["1"]], 2), # Two separate groups
        ]
        self.run_test_cases(test_cases, "Single column matrix")
    
    def test_leetcode_example_case(self):
        """Test the exact example from LeetCode problem description."""
        matrix = [
            ["1","0","1","0","0"],
            ["1","0","1","1","1"],
            ["1","1","1","1","1"],
            ["1","0","0","1","0"]
        ]
        expected = 6  # Rectangle from (1,2) to (2,4)
        result = self.solution.maximalRectangle(matrix)
        assert result == expected, f"LeetCode example: expected {expected}, got {result}"
    
    def test_all_zeros_matrix(self):
        """Test matrices with all zeros."""
        test_cases = [
            ([["0", "0"], ["0", "0"]], 0),                     # 2x2 all zeros
            ([["0", "0", "0"], ["0", "0", "0"], ["0", "0", "0"]], 0), # 3x3 all zeros
        ]
        self.run_test_cases(test_cases, "All zeros matrix")
    
    def test_all_ones_matrix(self):
        """Test matrices with all ones."""
        test_cases = [
            ([["1", "1"], ["1", "1"]], 4),                     # 2x2 all ones
            ([["1", "1", "1"], ["1", "1", "1"], ["1", "1", "1"]], 9), # 3x3 all ones
            ([["1", "1", "1", "1"]], 4),                       # 1x4 all ones
            ([["1"], ["1"], ["1"], ["1"]], 4),                 # 4x1 all ones
        ]
        self.run_test_cases(test_cases, "All ones matrix")
    
    def test_rectangular_patterns(self):
        """Test various rectangular patterns."""
        test_cases = [
            # Perfect rectangle in corner
            ([
                ["1", "1", "0"],
                ["1", "1", "0"],
                ["0", "0", "0"]
            ], 4),
            
            # Perfect rectangle in center
            ([
                ["0", "0", "0", "0"],
                ["0", "1", "1", "0"],
                ["0", "1", "1", "0"],
                ["0", "0", "0", "0"]
            ], 4),
            
            # L-shaped pattern (not rectangular)
            ([
                ["1", "1", "1"],
                ["1", "0", "0"],
                ["1", "0", "0"]
            ], 3),  # Best rectangle is 1x3 or 3x1
        ]
        self.run_test_cases(test_cases, "Rectangular patterns")
    
    def test_complex_patterns(self):
        """Test complex matrix patterns."""
        test_cases = [
            # Multiple possible rectangles
            ([
                ["1", "0", "1", "1"],
                ["1", "0", "1", "1"],
                ["0", "0", "1", "1"]
            ], 6),  # Right 2x3 rectangle is largest (3 rows, 2 cols)
            
            # Diagonal pattern
            ([
                ["1", "0", "0"],
                ["0", "1", "0"],
                ["0", "0", "1"]
            ], 1),  # Only single cells
            
            # Cross pattern
            ([
                ["0", "1", "0"],
                ["1", "1", "1"],
                ["0", "1", "0"]
            ], 3),  # Horizontal line of 3
        ]
        self.run_test_cases(test_cases, "Complex patterns")
    
    # Tests for largestRectangleArea helper function
    def test_largest_rectangle_area_empty(self):
        """Test largestRectangleArea with empty input."""
        test_cases = [
            ([], 0),  # Empty heights array
        ]
        self.run_test_cases(test_cases, "Empty heights", "largestRectangleArea")
    
    def test_largest_rectangle_area_single(self):
        """Test largestRectangleArea with single element."""
        test_cases = [
            ([0], 0),  # Single zero height
            ([1], 1),  # Single height of 1
            ([5], 5),  # Single height of 5
        ]
        self.run_test_cases(test_cases, "Single height", "largestRectangleArea")
    
    def test_largest_rectangle_area_uniform(self):
        """Test largestRectangleArea with uniform heights."""
        test_cases = [
            ([2, 2, 2], 6),       # All same height
            ([1, 1, 1, 1], 4),    # All height 1
            ([3, 3, 3, 3, 3], 15), # All height 3
        ]
        self.run_test_cases(test_cases, "Uniform heights", "largestRectangleArea")
    
    def test_largest_rectangle_area_increasing(self):
        """Test largestRectangleArea with increasing heights."""
        test_cases = [
            ([1, 2, 3], 4),       # Increasing: best is 2*2
            ([1, 2, 3, 4], 6),    # Increasing: best is 3*2 or 2*3
            ([0, 1, 2, 3], 4),    # Starting from 0
        ]
        self.run_test_cases(test_cases, "Increasing heights", "largestRectangleArea")
    
    def test_largest_rectangle_area_decreasing(self):
        """Test largestRectangleArea with decreasing heights."""
        test_cases = [
            ([3, 2, 1], 4),       # Decreasing: best is 2*2
            ([4, 3, 2, 1], 6),    # Decreasing: best is 3*2 or 2*3
            ([5, 4, 3, 2, 1], 9), # Decreasing: best is 3*3
        ]
        self.run_test_cases(test_cases, "Decreasing heights", "largestRectangleArea")
    
    def test_largest_rectangle_area_mountain(self):
        """Test largestRectangleArea with mountain-like patterns."""
        test_cases = [
            ([1, 3, 2], 4),           # Simple mountain: best is 2*2
            ([1, 2, 3, 2, 1], 6),     # Symmetric mountain: best is 2*3
            ([0, 2, 4, 2, 0], 6),     # Mountain with zeros: best is 2*3
            ([1, 4, 2, 4, 1], 6),     # Double peak: best is algorithm result
        ]
        self.run_test_cases(test_cases, "Mountain patterns", "largestRectangleArea")
    
    def test_largest_rectangle_area_valley(self):
        """Test largestRectangleArea with valley-like patterns."""
        test_cases = [
            ([3, 1, 3], 3),           # Simple valley: best is single 3
            ([4, 2, 1, 2, 4], 5),     # Deep valley: algorithm result
            ([3, 0, 3], 3),           # Valley with zero: best is single 3
        ]
        self.run_test_cases(test_cases, "Valley patterns", "largestRectangleArea")
    
    def test_largest_rectangle_area_mixed(self):
        """Test largestRectangleArea with mixed patterns."""
        test_cases = [
            ([2, 1, 5, 6, 2, 3], 10), # LeetCode 84 example
            ([6, 2, 5, 4, 5, 1, 6], 12), # Complex pattern
            ([1, 2, 2, 1], 4),        # Plateau in middle
        ]
        self.run_test_cases(test_cases, "Mixed patterns", "largestRectangleArea")
    
    # Edge cases and boundary conditions
    def test_matrix_with_zeros_only_in_edges(self):
        """Test matrices with zeros only on edges."""
        test_cases = [
            ([
                ["0", "0", "0", "0"],
                ["0", "1", "1", "0"],
                ["0", "1", "1", "0"],
                ["0", "0", "0", "0"]
            ], 4),  # Interior 2x2 rectangle
        ]
        self.run_test_cases(test_cases, "Edge zeros only")
    
    def test_matrix_with_zeros_in_middle(self):
        """Test matrices with zeros creating holes."""
        test_cases = [
            ([
                ["1", "1", "1"],
                ["1", "0", "1"],
                ["1", "1", "1"]
            ], 3),  # Best is 1x3 horizontal rectangle
            
            ([
                ["1", "1", "1", "1"],
                ["1", "1", "0", "1"],
                ["1", "1", "1", "1"]
            ], 6),  # Small hole, best might be 3x2
        ]
        self.run_test_cases(test_cases, "Zeros in middle")
    
    def test_large_matrix_dimensions(self):
        """Test with larger matrix dimensions."""
        # Create a 10x10 matrix with a 5x5 rectangle of ones in the center
        large_matrix = [["0"] * 10 for _ in range(10)]
        for i in range(2, 7):
            for j in range(2, 7):
                large_matrix[i][j] = "1"
        
        result = self.solution.maximalRectangle(large_matrix)
        assert result == 25, f"Large matrix test: expected 25, got {result}"
    
    def test_very_wide_matrix(self):
        """Test with very wide matrix."""
        # 2 rows, 100 columns of alternating pattern
        wide_matrix = [
            ["1"] * 50 + ["0"] * 50,
            ["1"] * 50 + ["0"] * 50
        ]
        result = self.solution.maximalRectangle(wide_matrix)
        assert result == 100, f"Wide matrix test: expected 100, got {result}"
    
    def test_very_tall_matrix(self):
        """Test with very tall matrix."""
        # 100 rows, 2 columns
        tall_matrix = [["1", "1"] for _ in range(100)]
        result = self.solution.maximalRectangle(tall_matrix)
        assert result == 200, f"Tall matrix test: expected 200, got {result}"
    
    # Return value and type validation
    def test_return_type_validation(self):
        """Test that methods return correct types."""
        # Test maximalRectangle return type
        result = self.solution.maximalRectangle([["1", "0"], ["0", "1"]])
        assert isinstance(result, int), f"maximalRectangle should return int, got {type(result)}"
        assert result >= 0, f"maximalRectangle should return non-negative, got {result}"
        
        # Test largestRectangleArea return type
        result = self.solution.largestRectangleArea([1, 2, 3])
        assert isinstance(result, int), f"largestRectangleArea should return int, got {type(result)}"
        assert result >= 0, f"largestRectangleArea should return non-negative, got {result}"
    
    def test_return_value_bounds(self):
        """Test return value bounds and constraints."""
        # Test that result never exceeds matrix dimensions
        test_matrices = [
            [["1", "1"], ["1", "1"]],           # 2x2 matrix, max area = 4
            [["1", "1", "1"], ["1", "1", "1"]], # 2x3 matrix, max area = 6
            [["1"] * 5] * 3,                    # 3x5 matrix, max area = 15
        ]
        
        for matrix in test_matrices:
            rows, cols = len(matrix), len(matrix[0])
            max_possible = rows * cols
            result = self.solution.maximalRectangle(matrix)
            assert 0 <= result <= max_possible, f"Result {result} out of bounds for {rows}x{cols} matrix"
    
    # Performance tests
    def test_performance_medium_matrix(self):
        """Test performance with medium-sized matrix."""
        # Create 50x50 matrix with checkerboard pattern
        size = 50
        matrix = [["1" if (i + j) % 2 == 0 else "0" for j in range(size)] for i in range(size)]
        
        start_time = time.time()
        result = self.solution.maximalRectangle(matrix)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 1.0, f"Medium matrix test took too long: {execution_time:.3f}s"
        assert isinstance(result, int), "Result should be integer"
        assert result >= 0, "Result should be non-negative"
    
    def test_performance_large_heights_array(self):
        """Test performance of largestRectangleArea with large input."""
        # Create large heights array
        heights = [i % 100 for i in range(10000)]  # 10k elements
        
        start_time = time.time()
        result = self.solution.largestRectangleArea(heights)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 2.0, f"Large heights test took too long: {execution_time:.3f}s"
        assert isinstance(result, int), "Result should be integer"
        assert result >= 0, "Result should be non-negative"
    
    def test_time_complexity_validation(self):
        """Test that algorithm scales appropriately with input size."""
        sizes = [10, 20, 40]
        times = []
        
        for size in sizes:
            # Create matrix with some pattern
            matrix = [["1" if j < size//2 else "0" for j in range(size)] for i in range(size)]
            
            start_time = time.time()
            self.solution.maximalRectangle(matrix)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # Time should scale polynomially, not exponentially
        for i in range(1, len(times)):
            if times[i-1] > 0:  # Avoid division by zero
                ratio = times[i] / times[i-1]
                assert ratio < 10, f"Time complexity seems too high: ratio {ratio:.2f}"
    
    # Algorithm correctness validation
    def test_algorithm_correctness_systematic(self):
        """Test algorithm correctness with systematic patterns."""
        # Test various rectangle sizes in larger matrices
        test_cases = [
            # 1x1 rectangle
            ([
                ["0", "0", "0"],
                ["0", "1", "0"],
                ["0", "0", "0"]
            ], 1),
            
            # 1x2 rectangle
            ([
                ["0", "0", "0"],
                ["1", "1", "0"],
                ["0", "0", "0"]
            ], 2),
            
            # 2x1 rectangle
            ([
                ["0", "1", "0"],
                ["0", "1", "0"],
                ["0", "0", "0"]
            ], 2),
            
            # 2x2 rectangle
            ([
                ["1", "1", "0"],
                ["1", "1", "0"],
                ["0", "0", "0"]
            ], 4),
        ]
        self.run_test_cases(test_cases, "Systematic correctness")
    
    def test_heights_calculation_correctness(self):
        """Test that heights array is calculated correctly during matrix processing."""
        # We can't directly test the heights array since it's internal,
        # but we can test patterns that would fail if heights calculation is wrong
        test_cases = [
            # Vertical stack building
            ([
                ["1"],
                ["1"],
                ["1"]
            ], 3),
            
            # Vertical stack with break
            ([
                ["1"],
                ["1"],
                ["0"],
                ["1"]
            ], 2),
            
            # Multiple columns with different heights
            ([
                ["1", "1", "1"],
                ["1", "0", "1"],
                ["1", "1", "1"]
            ], 3),  # Best is 3x1 vertical or 1x3 horizontal
        ]
        self.run_test_cases(test_cases, "Heights calculation")
    
    # Stack algorithm validation for largestRectangleArea
    def test_stack_algorithm_edge_cases(self):
        """Test edge cases specific to the stack-based histogram algorithm."""
        test_cases = [
            # All same height (stack never pops until end)
            ([3, 3, 3, 3], 12),
            
            # Strictly increasing (stack never pops until end)
            ([1, 2, 3, 4, 5], 9),  # Best is 3*3
            
            # Strictly decreasing (stack pops frequently)
            ([5, 4, 3, 2, 1], 9),  # Best is 3*3
            
            # Single tall bar surrounded by short ones
            ([1, 1, 10, 1, 1], 10),
            
            # Zero heights mixed in
            ([2, 0, 2, 0, 2], 2),
        ]
        self.run_test_cases(test_cases, "Stack algorithm edge cases", "largestRectangleArea")
    
    def test_index_calculation_accuracy(self):
        """Test that index calculations in stack algorithm are correct."""
        # These test cases are designed to catch off-by-one errors
        test_cases = [
            ([1, 2], 2),          # Simple case
            ([2, 1], 2),          # Pop case
            ([1, 2, 1], 3),       # Pop in middle
            ([2, 1, 2], 3),       # Valley pattern
            ([1, 3, 2, 1, 2], 5), # Complex pattern
        ]
        self.run_test_cases(test_cases, "Index calculation", "largestRectangleArea")
    
    # Input validation and robustness
    def test_input_format_validation(self):
        """Test that the algorithm handles expected input formats correctly."""
        # Test with proper string format (as specified in problem)
        matrix = [["1", "0"], ["0", "1"]]
        result = self.solution.maximalRectangle(matrix)
        assert isinstance(result, int), "Should handle string matrix correctly"
        
        # Test heights array with integers
        heights = [1, 2, 3]
        result = self.solution.largestRectangleArea(heights)
        assert isinstance(result, int), "Should handle integer heights correctly"
    
    def test_matrix_consistency_validation(self):
        """Test behavior with consistent matrix dimensions."""
        # All rows should have same length - test assumes this is true
        consistent_matrix = [
            ["1", "0", "1"],
            ["0", "1", "0"],
            ["1", "1", "1"]
        ]
        result = self.solution.maximalRectangle(consistent_matrix)
        assert isinstance(result, int), "Should handle consistent matrix"
        assert result >= 0, "Should return non-negative result"
    
    # Stress tests
    def test_random_matrix_patterns(self):
        """Test with random matrix patterns for robustness."""
        random.seed(42)  # For reproducible tests
        
        for _ in range(10):
            # Generate random small matrix
            rows, cols = random.randint(3, 8), random.randint(3, 8)
            matrix = [[str(random.randint(0, 1)) for _ in range(cols)] for _ in range(rows)]
            
            # Test should not crash and return valid result
            result = self.solution.maximalRectangle(matrix)
            assert isinstance(result, int), f"Random matrix should return int, got {type(result)}"
            assert 0 <= result <= rows * cols, f"Result {result} out of bounds for {rows}x{cols} matrix"
    
    def test_maximum_theoretical_result(self):
        """Test cases that should produce maximum possible results."""
        # 5x5 all ones should give 25
        matrix_5x5 = [["1"] * 5 for _ in range(5)]
        result = self.solution.maximalRectangle(matrix_5x5)
        assert result == 25, f"5x5 all ones should give 25, got {result}"
        
        # Heights array all same should give n*height
        heights = [4] * 6  # 6 bars of height 4
        result = self.solution.largestRectangleArea(heights)
        assert result == 24, f"Uniform heights should give 24, got {result}"
    
    def test_minimum_theoretical_result(self):
        """Test cases that should produce minimum possible results."""
        # All zeros should give 0
        matrix_zeros = [["0"] * 3 for _ in range(3)]
        result = self.solution.maximalRectangle(matrix_zeros)
        assert result == 0, f"All zeros should give 0, got {result}"
        
        # Empty heights should give 0
        result = self.solution.largestRectangleArea([])
        assert result == 0, f"Empty heights should give 0, got {result}"
        
        # All zero heights should give 0
        result = self.solution.largestRectangleArea([0, 0, 0])
        assert result == 0, f"Zero heights should give 0, got {result}"
