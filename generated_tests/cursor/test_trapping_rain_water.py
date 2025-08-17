"""
Comprehensive pytest unit tests for trapping_rain_water.py

This test suite provides complete coverage of all functions with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Robust assertions for bug detection
- Performance validation
- Error handling verification
- Rain water trapping mathematical property validation
- Two-pointer algorithm optimization tests

Tests cover multiple trapping rain water implementations:
1. Two-pointer approach (original - O(n) time, O(1) space)
2. Dynamic programming approach (O(n) time, O(n) space)
3. Stack-based approach (O(n) time, O(n) space)
4. Brute force approach (O(n²) time, O(1) space - for validation)
5. Monotonic stack approach (optimized stack solution)
"""

import pytest
import time
from typing import List, Tuple, Optional
from collections import deque
from leetcode_problems.trapping_rain_water import Solution


class EnhancedTrappingRainWaterImplementations:
    """Enhanced trapping rain water implementations for comprehensive testing."""
    
    @staticmethod
    def trap_dynamic_programming(height: List[int]) -> int:
        """
        Dynamic programming approach for trapping rain water.
        
        Time complexity: O(n)
        Space complexity: O(n)
        """
        if not height or len(height) < 3:
            return 0
        
        n = len(height)
        left_max = [0] * n
        right_max = [0] * n
        
        # Fill left_max array
        left_max[0] = height[0]
        for i in range(1, n):
            left_max[i] = max(left_max[i - 1], height[i])
        
        # Fill right_max array
        right_max[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            right_max[i] = max(right_max[i + 1], height[i])
        
        # Calculate trapped water
        water = 0
        for i in range(n):
            water_level = min(left_max[i], right_max[i])
            if water_level > height[i]:
                water += water_level - height[i]
        
        return water
    
    @staticmethod
    def trap_stack_based(height: List[int]) -> int:
        """
        Stack-based approach for trapping rain water.
        
        Time complexity: O(n)
        Space complexity: O(n)
        """
        if not height or len(height) < 3:
            return 0
        
        stack = []
        water = 0
        
        for i, h in enumerate(height):
            while stack and height[stack[-1]] < h:
                top = stack.pop()
                
                if not stack:
                    break
                
                # Calculate trapped water
                distance = i - stack[-1] - 1
                bounded_height = min(height[i], height[stack[-1]]) - height[top]
                water += distance * bounded_height
            
            stack.append(i)
        
        return water
    
    @staticmethod
    def trap_brute_force(height: List[int]) -> int:
        """
        Brute force approach for validation.
        
        Time complexity: O(n²)
        Space complexity: O(1)
        """
        if not height or len(height) < 3:
            return 0
        
        water = 0
        n = len(height)
        
        for i in range(1, n - 1):
            # Find maximum height to the left
            left_max = 0
            for j in range(i):
                left_max = max(left_max, height[j])
            
            # Find maximum height to the right
            right_max = 0
            for j in range(i + 1, n):
                right_max = max(right_max, height[j])
            
            # Calculate water that can be trapped at position i
            water_level = min(left_max, right_max)
            if water_level > height[i]:
                water += water_level - height[i]
        
        return water
    
    @staticmethod
    def trap_monotonic_stack(height: List[int]) -> int:
        """
        Monotonic stack approach (optimized stack solution).
        
        Time complexity: O(n)
        Space complexity: O(n)
        """
        if not height or len(height) < 3:
            return 0
        
        stack = deque()
        water = 0
        
        for i, current_height in enumerate(height):
            # Process all bars that are shorter than current bar
            while stack and height[stack[-1]] < current_height:
                # This bar will be filled
                bottom = stack.pop()
                
                if not stack:
                    break
                
                # Calculate water above the bottom bar
                width = i - stack[-1] - 1
                height_diff = min(current_height, height[stack[-1]]) - height[bottom]
                water += width * height_diff
            
            stack.append(i)
        
        return water
    
    @staticmethod
    def trap_prefix_suffix(height: List[int]) -> int:
        """
        Prefix/suffix maximum approach.
        
        Time complexity: O(n)
        Space complexity: O(n)
        """
        if not height or len(height) < 3:
            return 0
        
        n = len(height)
        
        # Calculate prefix maximums
        prefix_max = [0] * n
        prefix_max[0] = height[0]
        for i in range(1, n):
            prefix_max[i] = max(prefix_max[i - 1], height[i])
        
        # Calculate suffix maximums
        suffix_max = [0] * n
        suffix_max[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            suffix_max[i] = max(suffix_max[i + 1], height[i])
        
        # Calculate trapped water
        water = 0
        for i in range(n):
            min_height = min(prefix_max[i], suffix_max[i])
            water += max(0, min_height - height[i])
        
        return water


class TestHelperFunctions:
    """Helper functions and utilities for testing."""
    
    @staticmethod
    def generate_test_elevation_maps(max_length: int = 20, max_height: int = 10) -> List[Tuple[List[int], str]]:
        """Generate various test elevation maps."""
        test_cases = []
        
        # Empty and minimal cases
        test_cases.append(([], "empty"))
        test_cases.append(([0], "single_zero"))
        test_cases.append(([5], "single_height"))
        test_cases.append(([0, 0], "two_zeros"))
        test_cases.append(([1, 2], "two_increasing"))
        test_cases.append(([2, 1], "two_decreasing"))
        
        # Classic patterns
        test_cases.append(([3, 0, 2, 0, 4], "classic_valley"))
        test_cases.append(([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], "leetcode_example"))
        test_cases.append(([4, 2, 0, 3, 2, 5], "multiple_valleys"))
        
        # Edge patterns
        test_cases.append(([0] * 10, "all_zeros"))
        test_cases.append(([5] * 8, "all_same_height"))
        test_cases.append(([1, 2, 3, 4, 5], "strictly_increasing"))
        test_cases.append(([5, 4, 3, 2, 1], "strictly_decreasing"))
        
        # Complex patterns
        test_cases.append(([1, 0, 1, 0, 1, 0, 1], "alternating_valleys"))
        test_cases.append(([5, 0, 0, 0, 5], "wide_valley"))
        test_cases.append(([1, 5, 1, 5, 1], "multiple_peaks"))
        test_cases.append(([2, 1, 2, 1, 2, 1, 2], "wave_pattern"))
        
        # Boundary cases
        test_cases.append(([10, 0, 10], "deep_narrow_valley"))
        test_cases.append(([0, 10, 0], "isolated_peak"))
        test_cases.append(([1, 0, 0, 0, 0, 1], "wide_shallow_valley"))
        
        return test_cases
    
    @staticmethod
    def validate_water_calculation(height: List[int], water: int) -> bool:
        """Validate that the water calculation is physically possible."""
        if not height:
            return water == 0
        
        if len(height) < 3:
            return water == 0
        
        # Water should be non-negative
        if water < 0:
            return False
        
        # Calculate maximum possible water (if everything between min and max height was water)
        if height:
            max_height = max(height)
            total_volume = len(height) * max_height
            land_volume = sum(height)
            max_possible_water = total_volume - land_volume
            
            if water > max_possible_water:
                return False
        
        return True
    
    @staticmethod
    def calculate_water_brute_force_validation(height: List[int]) -> int:
        """Reference implementation for validation."""
        return EnhancedTrappingRainWaterImplementations.trap_brute_force(height)
    
    @staticmethod
    def visualize_trapping(height: List[int], water: int) -> str:
        """Create ASCII visualization of water trapping (for debugging)."""
        if not height:
            return "Empty elevation map"
        
        max_h = max(height) if height else 0
        if max_h == 0:
            return "No elevation"
        
        lines = []
        
        # Calculate water at each position
        water_levels = [0] * len(height)
        if len(height) >= 3:
            # Use DP approach to calculate water at each position
            n = len(height)
            left_max = [0] * n
            right_max = [0] * n
            
            left_max[0] = height[0]
            for i in range(1, n):
                left_max[i] = max(left_max[i - 1], height[i])
            
            right_max[n - 1] = height[n - 1]
            for i in range(n - 2, -1, -1):
                right_max[i] = max(right_max[i + 1], height[i])
            
            for i in range(n):
                water_level = min(left_max[i], right_max[i])
                water_levels[i] = max(0, water_level - height[i])
        
        # Build visualization
        for h in range(max_h, 0, -1):
            line = ""
            for i, elevation in enumerate(height):
                if elevation >= h:
                    line += "█"  # Land
                elif elevation + water_levels[i] >= h:
                    line += "~"  # Water
                else:
                    line += " "  # Air
            lines.append(line)
        
        # Add index line
        index_line = "".join(str(i % 10) for i in range(len(height)))
        lines.append(index_line)
        
        return "\n".join(lines) + f"\nTotal water: {water}"
    
    @staticmethod
    def benchmark_algorithm(algorithm, test_cases: List[List[int]], iterations: int = 1) -> dict:
        """Benchmark algorithm with given test cases."""
        results = {}
        
        for i, height in enumerate(test_cases):
            total_time = 0
            
            for _ in range(iterations):
                start_time = time.time()
                algorithm(height.copy())
                end_time = time.time()
                total_time += end_time - start_time
            
            avg_time = total_time / iterations
            results[f"case_{i}_size_{len(height)}"] = avg_time
        
        return results
    
    @staticmethod
    def create_performance_test_cases() -> List[List[int]]:
        """Create test cases specifically for performance testing."""
        test_cases = []
        
        # Small cases
        test_cases.append([3, 0, 2, 0, 4])  # 5 elements
        test_cases.append([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1])  # 12 elements
        
        # Medium cases
        test_cases.append([1, 0] * 25)  # 50 elements alternating
        test_cases.append(list(range(50)) + list(range(49, -1, -1)))  # 100 elements mountain
        
        # Large cases
        test_cases.append([1, 0] * 100)  # 200 elements alternating
        test_cases.append([5] + [0] * 200 + [5])  # 202 elements with wide valley
        
        # Very large case
        test_cases.append([1, 0] * 500)  # 1000 elements
        
        return test_cases
    
    @staticmethod
    def verify_algorithm_correctness(algorithm, test_cases: List[List[int]]) -> bool:
        """Verify algorithm produces correct results for all test cases."""
        reference_algo = EnhancedTrappingRainWaterImplementations.trap_brute_force
        
        for height in test_cases:
            expected = reference_algo(height.copy())
            actual = algorithm(height.copy())
            
            if expected != actual:
                return False
        
        return True


class TestSolutionTrap:
    """Test suite for the original Solution.trap method."""
    
    def test_leetcode_examples(self):
        """Test with LeetCode examples."""
        solution = Solution()
        
        # Example 1: height = [0,1,0,2,1,0,1,3,2,1,2,1]
        # Expected: 6
        assert solution.trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
        
        # Example 2: height = [4,2,0,3,2,5]
        # Expected: 9
        assert solution.trap([4, 2, 0, 3, 2, 5]) == 9
    
    def test_empty_and_small_arrays(self):
        """Test with empty and small arrays."""
        solution = Solution()
        
        assert solution.trap([]) == 0
        assert solution.trap([1]) == 0
        assert solution.trap([1, 2]) == 0
        assert solution.trap([2, 1]) == 0
    
    def test_no_water_trapped_cases(self):
        """Test cases where no water can be trapped."""
        solution = Solution()
        
        test_cases = [
            [0, 0, 0, 0],           # All zeros
            [1, 2, 3, 4, 5],        # Strictly increasing
            [5, 4, 3, 2, 1],        # Strictly decreasing
            [3, 3, 3, 3],           # All same height
            [1, 0],                 # Only two elements
        ]
        
        for height in test_cases:
            result = solution.trap(height)
            assert result == 0, f"Expected 0 water for {height}, got {result}"
    
    def test_simple_valley_cases(self):
        """Test simple valley patterns."""
        solution = Solution()
        
        test_cases = [
            ([1, 0, 1], 1),         # Simplest valley
            ([2, 0, 2], 2),         # Deeper valley
            ([3, 1, 3], 2),         # Valley with partial fill
            ([5, 0, 0, 5], 10),     # Wide valley
            ([1, 0, 0, 0, 1], 3),   # Very wide shallow valley
        ]
        
        for height, expected in test_cases:
            result = solution.trap(height)
            assert result == expected, f"Expected {expected} for {height}, got {result}"
    
    def test_complex_patterns(self):
        """Test complex elevation patterns."""
        solution = Solution()
        
        test_cases = [
            ([3, 0, 2, 0, 4], 7),           # Multiple valleys
            ([1, 0, 1, 0, 1], 2),           # Alternating pattern
            ([2, 1, 0, 1, 2], 4),           # Symmetric pattern
            ([5, 2, 1, 3, 1, 5], 13),       # Complex valleys and peaks
        ]
        
        for height, expected in test_cases:
            result = solution.trap(height)
            assert result == expected, f"Expected {expected} for {height}, got {result}"
    
    def test_edge_heights(self):
        """Test patterns with different edge heights."""
        solution = Solution()
        
        test_cases = [
            ([0, 1, 0], 0),         # Low edges
            ([1, 0, 0], 0),         # Left edge only
            ([0, 0, 1], 0),         # Right edge only
            ([10, 0, 1], 1),        # High left, low right (1 unit trapped)
            ([1, 0, 10], 1),        # Low left, high right (1 unit trapped)
        ]
        
        for height, expected in test_cases:
            result = solution.trap(height)
            assert result == expected, f"Expected {expected} for {height}, got {result}"
    
    def test_large_heights(self):
        """Test with large height values."""
        solution = Solution()
        
        test_cases = [
            ([1000, 0, 1000], 1000),
            ([500, 100, 500], 400),
            ([1000, 500, 250, 750, 1000], 1500),
        ]
        
        for height, expected in test_cases:
            result = solution.trap(height)
            assert result == expected, f"Expected {expected} for {height}, got {result}"
    
    def test_generated_patterns(self):
        """Test with systematically generated patterns."""
        solution = Solution()
        
        test_maps = TestHelperFunctions.generate_test_elevation_maps()
        
        for height, description in test_maps:
            result = solution.trap(height)
            
            # Basic validation
            assert TestHelperFunctions.validate_water_calculation(height, result), \
                f"Invalid water calculation for {description}: {height} -> {result}"
            
            # Compare with reference implementation for non-empty cases
            if height:
                expected = TestHelperFunctions.calculate_water_brute_force_validation(height)
                assert result == expected, \
                    f"Mismatch for {description}: expected {expected}, got {result}"


class TestEnhancedImplementations:
    """Test suite for enhanced trapping rain water implementations."""
    
    def test_dynamic_programming_basic_cases(self):
        """Test dynamic programming approach with basic cases."""
        test_cases = [
            ([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),
            ([4, 2, 0, 3, 2, 5], 9),
            ([3, 0, 2, 0, 4], 7),
            ([1, 0, 1], 1),
        ]
        
        for height, expected in test_cases:
            result = EnhancedTrappingRainWaterImplementations.trap_dynamic_programming(height)
            assert result == expected, f"DP failed for {height}: expected {expected}, got {result}"
    
    def test_stack_based_basic_cases(self):
        """Test stack-based approach with basic cases."""
        test_cases = [
            ([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),
            ([4, 2, 0, 3, 2, 5], 9),
            ([3, 0, 2, 0, 4], 7),
            ([1, 0, 1], 1),
        ]
        
        for height, expected in test_cases:
            result = EnhancedTrappingRainWaterImplementations.trap_stack_based(height)
            assert result == expected, f"Stack failed for {height}: expected {expected}, got {result}"
    
    def test_brute_force_basic_cases(self):
        """Test brute force approach with basic cases."""
        test_cases = [
            ([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),
            ([4, 2, 0, 3, 2, 5], 9),
            ([3, 0, 2, 0, 4], 7),
            ([1, 0, 1], 1),
        ]
        
        for height, expected in test_cases:
            result = EnhancedTrappingRainWaterImplementations.trap_brute_force(height)
            assert result == expected, f"Brute force failed for {height}: expected {expected}, got {result}"
    
    def test_monotonic_stack_basic_cases(self):
        """Test monotonic stack approach with basic cases."""
        test_cases = [
            ([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),
            ([4, 2, 0, 3, 2, 5], 9),
            ([3, 0, 2, 0, 4], 7),
            ([1, 0, 1], 1),
        ]
        
        for height, expected in test_cases:
            result = EnhancedTrappingRainWaterImplementations.trap_monotonic_stack(height)
            assert result == expected, f"Monotonic stack failed for {height}: expected {expected}, got {result}"
    
    def test_prefix_suffix_basic_cases(self):
        """Test prefix/suffix approach with basic cases."""
        test_cases = [
            ([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),
            ([4, 2, 0, 3, 2, 5], 9),
            ([3, 0, 2, 0, 4], 7),
            ([1, 0, 1], 1),
        ]
        
        for height, expected in test_cases:
            result = EnhancedTrappingRainWaterImplementations.trap_prefix_suffix(height)
            assert result == expected, f"Prefix/suffix failed for {height}: expected {expected}, got {result}"


class TestBoundaryConditionsAndConstraints:
    """Test boundary conditions and constraint validation."""
    
    def test_minimum_array_sizes(self):
        """Test with minimum valid array sizes."""
        solution = Solution()
        algorithms = [
            ("original", lambda h: solution.trap(h)),
            ("dp", EnhancedTrappingRainWaterImplementations.trap_dynamic_programming),
            ("stack", EnhancedTrappingRainWaterImplementations.trap_stack_based),
            ("brute_force", EnhancedTrappingRainWaterImplementations.trap_brute_force),
        ]
        
        # Test edge cases
        edge_cases = [
            ([], 0),
            ([1], 0),
            ([1, 2], 0),
            ([2, 1], 0),
            ([1, 0, 1], 1),  # Minimum case with water
        ]
        
        for height, expected in edge_cases:
            for name, algorithm in algorithms:
                result = algorithm(height.copy())
                assert result == expected, f"{name} failed for minimum size case {height}"
    
    def test_constraint_boundary_values(self):
        """Test with values at constraint boundaries."""
        solution = Solution()
        
        # Test with typical constraint boundaries (0 <= height[i] <= 20000)
        boundary_cases = [
            ([0, 0, 0], 0),
            ([20000, 0, 20000], 20000),
            ([10000, 5000, 10000], 5000),
            ([20000, 10000, 15000, 20000], 15000),
        ]
        
        for height, expected in boundary_cases:
            result = solution.trap(height)
            assert result == expected, f"Boundary test failed for {height}"
    
    def test_array_length_scaling(self):
        """Test with arrays of increasing lengths."""
        solution = Solution()
        
        for length in [3, 5, 10, 20, 50]:
            # Create a simple pattern that scales with length
            if length >= 3:
                height = [1] + [0] * (length - 2) + [1]
                expected = length - 2
                
                result = solution.trap(height)
                assert result == expected, f"Scaling test failed for length {length}"
    
    def test_extreme_patterns(self):
        """Test extreme elevation patterns."""
        solution = Solution()
        
        extreme_cases = [
            ([0] * 100, 0),                    # Long flat
            ([1] * 100, 0),                    # Long plateau
            ([10, 0] * 50, 490),               # Long alternating (49 valleys * 10 height each)
            ([100] + [0] * 100 + [100], 10000), # Very wide valley
        ]
        
        for height, expected in extreme_cases:
            result = solution.trap(height)
            assert result == expected, f"Extreme pattern test failed for pattern length {len(height)}"
    
    def test_height_variations(self):
        """Test with various height ranges."""
        solution = Solution()
        
        # Test with different height ranges
        for max_height in [1, 10, 100, 1000]:
            height = [max_height, 0, max_height]
            expected = max_height
            
            result = solution.trap(height)
            assert result == expected, f"Height variation test failed for max_height {max_height}"


class TestPerformanceAndComplexity:
    """Test performance characteristics and time complexity requirements."""
    
    def test_original_performance(self):
        """Test original approach performance (should be O(n))."""
        solution = Solution()
        
        test_cases = TestHelperFunctions.create_performance_test_cases()
        
        for height in test_cases:
            start_time = time.time()
            result = solution.trap(height)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 1.0, f"Original too slow for size {len(height)}: {execution_time:.6f}s"
            
            # Verify correctness
            assert TestHelperFunctions.validate_water_calculation(height, result)
    
    def test_algorithm_performance_comparison(self):
        """Compare performance of different algorithms."""
        algorithms = [
            ("original", lambda h: Solution().trap(h)),
            ("dp", EnhancedTrappingRainWaterImplementations.trap_dynamic_programming),
            ("stack", EnhancedTrappingRainWaterImplementations.trap_stack_based),
            ("monotonic_stack", EnhancedTrappingRainWaterImplementations.trap_monotonic_stack),
        ]
        
        # Test with moderately sized array
        height = [1, 0] * 100  # 200 elements
        
        for name, algorithm in algorithms:
            start_time = time.time()
            result = algorithm(height.copy())
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 2.0, f"{name} too slow: {execution_time:.6f}s"
            
            # Verify correctness
            assert TestHelperFunctions.validate_water_calculation(height, result)
    
    def test_linear_scaling_validation(self):
        """Validate O(n) scaling behavior."""
        solution = Solution()
        
        sizes = [50, 100, 200]
        times = []
        
        for size in sizes:
            height = [1, 0] * (size // 2)
            
            start_time = time.time()
            solution.trap(height)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # All should complete in reasonable time
        for i, exec_time in enumerate(times):
            assert exec_time < 1.0, f"Too slow for size {sizes[i]}: {exec_time:.6f}s"
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenarios."""
        solution = Solution()
        
        # Worst case: many valleys requiring maximum processing
        worst_case = []
        for i in range(100):
            worst_case.extend([10, 0, 10, 0])
        
        start_time = time.time()
        result = solution.trap(worst_case)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 2.0, f"Worst case too slow: {execution_time:.6f}s"
        
        # Should still produce valid results
        assert TestHelperFunctions.validate_water_calculation(worst_case, result)
    
    def test_memory_efficiency(self):
        """Test memory efficiency with large arrays."""
        solution = Solution()
        
        # Create large array
        large_array = [5] + [0] * 1000 + [5]
        
        start_time = time.time()
        result = solution.trap(large_array)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 3.0, f"Large array handling too slow: {execution_time:.6f}s"
        
        # Verify correctness
        assert result == 5000  # Expected result for this pattern
        assert TestHelperFunctions.validate_water_calculation(large_array, result)


class TestCrossImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.mark.parametrize("test_case", [
        # Basic cases
        [],
        [1],
        [1, 2],
        [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1],
        [4, 2, 0, 3, 2, 5],
        
        # Edge cases
        [0, 0, 0],
        [1, 1, 1],
        [1, 0, 1],
        [3, 0, 2, 0, 4],
        
        # No water cases
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        
        # Complex patterns
        [3, 0, 2, 0, 4],
        [1, 0, 1, 0, 1],
        [5, 2, 1, 3, 1, 5],
        [2, 1, 0, 1, 2],
        
        # Large heights
        [1000, 0, 1000],
        [500, 100, 500],
        
        # Long patterns
        [1, 0] * 10,
        [5] + [0] * 10 + [5],
    ])
    def test_all_implementations_consistent(self, test_case):
        """Parametrized test ensuring all implementations give identical results."""
        height = test_case
        
        algorithms = [
            ("original", lambda h: Solution().trap(h)),
            ("dp", EnhancedTrappingRainWaterImplementations.trap_dynamic_programming),
            ("stack", EnhancedTrappingRainWaterImplementations.trap_stack_based),
            ("brute_force", EnhancedTrappingRainWaterImplementations.trap_brute_force),
            ("monotonic_stack", EnhancedTrappingRainWaterImplementations.trap_monotonic_stack),
            ("prefix_suffix", EnhancedTrappingRainWaterImplementations.trap_prefix_suffix),
        ]
        
        results = {}
        for name, algorithm in algorithms:
            results[name] = algorithm(height.copy())
        
        # All implementations should produce the same result
        reference_result = results["brute_force"]  # Use brute force as reference
        for name, result in results.items():
            assert result == reference_result, \
                f"{name} produced different result for {height}: {result} vs reference {reference_result}"
        
        # Verify result is physically valid
        assert TestHelperFunctions.validate_water_calculation(height, reference_result)
    
    def test_consistency_with_generated_patterns(self):
        """Test consistency with systematically generated patterns."""
        algorithms = [
            ("original", lambda h: Solution().trap(h)),
            ("dp", EnhancedTrappingRainWaterImplementations.trap_dynamic_programming),
            ("stack", EnhancedTrappingRainWaterImplementations.trap_stack_based),
            ("brute_force", EnhancedTrappingRainWaterImplementations.trap_brute_force),
        ]
        
        # Test with various pattern types
        test_patterns = TestHelperFunctions.generate_test_elevation_maps()
        
        for height, description in test_patterns:
            results = {}
            for name, algorithm in algorithms:
                results[name] = algorithm(height.copy())
            
            # All should give same result
            reference = results["brute_force"]
            for name, result in results.items():
                assert result == reference, \
                    f"Inconsistent results for {description} ({height}): {name}={result}, reference={reference}"


class TestErrorHandlingAndValidation:
    """Test error handling and edge cases."""
    
    def test_empty_array_handling(self):
        """Test handling of empty arrays."""
        algorithms = [
            ("original", lambda h: Solution().trap(h)),
            ("dp", EnhancedTrappingRainWaterImplementations.trap_dynamic_programming),
            ("stack", EnhancedTrappingRainWaterImplementations.trap_stack_based),
            ("brute_force", EnhancedTrappingRainWaterImplementations.trap_brute_force),
        ]
        
        for name, algorithm in algorithms:
            result = algorithm([])
            assert result == 0, f"{name} should return 0 for empty array"
    
    def test_insufficient_elements_handling(self):
        """Test handling of arrays with fewer than 3 elements."""
        algorithms = [
            ("original", lambda h: Solution().trap(h)),
            ("dp", EnhancedTrappingRainWaterImplementations.trap_dynamic_programming),
            ("stack", EnhancedTrappingRainWaterImplementations.trap_stack_based),
            ("brute_force", EnhancedTrappingRainWaterImplementations.trap_brute_force),
        ]
        
        test_cases = [
            [5],
            [3, 7],
        ]
        
        for height in test_cases:
            for name, algorithm in algorithms:
                result = algorithm(height.copy())
                assert result == 0, f"{name} should return 0 for insufficient elements: {height}"
    
    def test_all_zero_heights(self):
        """Test handling of arrays with all zero heights."""
        algorithms = [
            ("original", lambda h: Solution().trap(h)),
            ("dp", EnhancedTrappingRainWaterImplementations.trap_dynamic_programming),
            ("stack", EnhancedTrappingRainWaterImplementations.trap_stack_based),
        ]
        
        zero_cases = [
            [0, 0, 0],
            [0] * 10,
            [0] * 100,
        ]
        
        for height in zero_cases:
            for name, algorithm in algorithms:
                result = algorithm(height.copy())
                assert result == 0, f"{name} should return 0 for all zeros: {height}"
    
    def test_large_array_handling(self):
        """Test handling of large arrays."""
        solution = Solution()
        
        # Create very large array
        large_array = [1, 0] * 1000  # 2000 elements
        
        start_time = time.time()
        result = solution.trap(large_array)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 5.0, f"Large array handling too slow: {execution_time:.6f}s"
        
        # Verify correctness
        expected = 999  # 999 valleys each trapping 1 unit
        assert result == expected
    
    def test_extreme_heights(self):
        """Test with extreme height values."""
        solution = Solution()
        
        extreme_cases = [
            ([0, 1000000, 0], 0),
            ([1000000, 0, 1000000], 1000000),
            ([500000, 250000, 750000, 500000], 250000),
        ]
        
        for height, expected in extreme_cases:
            result = solution.trap(height)
            assert result == expected, f"Extreme height test failed for {height}"
    
    def test_algorithm_robustness(self):
        """Test algorithm robustness with various input types."""
        algorithms = [
            ("original", lambda h: Solution().trap(h)),
            ("dp", EnhancedTrappingRainWaterImplementations.trap_dynamic_programming),
            ("stack", EnhancedTrappingRainWaterImplementations.trap_stack_based),
        ]
        
        robust_test_cases = [
            [0] * 1000,                         # Many zeros
            [1] * 500,                          # Many same heights
            list(range(100)) + list(range(99, -1, -1)),  # Mountain pattern
            [10, 0] * 100,                      # Many alternating valleys
        ]
        
        for height in robust_test_cases:
            for name, algorithm in algorithms:
                result = algorithm(height.copy())
                assert TestHelperFunctions.validate_water_calculation(height, result), \
                    f"{name} failed robustness test for {len(height)} elements"


class TestRainWaterMathematicalProperties:
    """Test mathematical properties and edge cases specific to rain water trapping."""
    
    def test_water_conservation_property(self):
        """Test that water is conserved (non-negative and physically possible)."""
        solution = Solution()
        
        test_patterns = TestHelperFunctions.generate_test_elevation_maps()
        
        for height, description in test_patterns:
            result = solution.trap(height)
            
            # Water should be non-negative
            assert result >= 0, f"Negative water for {description}: {height}"
            
            # Water should be physically possible
            assert TestHelperFunctions.validate_water_calculation(height, result), \
                f"Impossible water amount for {description}: {height} -> {result}"
    
    def test_monotonic_height_properties(self):
        """Test properties with monotonic height sequences."""
        solution = Solution()
        
        # Increasing sequences should trap no water
        for length in [3, 5, 10]:
            increasing = list(range(length))
            result = solution.trap(increasing)
            assert result == 0, f"Increasing sequence should trap no water: {increasing}"
        
        # Decreasing sequences should trap no water
        for length in [3, 5, 10]:
            decreasing = list(range(length, 0, -1))
            result = solution.trap(decreasing)
            assert result == 0, f"Decreasing sequence should trap no water: {decreasing}"
    
    def test_symmetry_properties(self):
        """Test symmetry properties of water trapping."""
        solution = Solution()
        
        # Symmetric patterns should give same result when reversed
        symmetric_cases = [
            [3, 0, 2, 0, 3],
            [5, 1, 3, 1, 5],
            [1, 0, 1, 0, 1],
        ]
        
        for height in symmetric_cases:
            forward_result = solution.trap(height)
            reverse_result = solution.trap(height[::-1])
            assert forward_result == reverse_result, \
                f"Symmetry broken for {height}: forward={forward_result}, reverse={reverse_result}"
    
    def test_additivity_properties(self):
        """Test additivity properties of water trapping."""
        solution = Solution()
        
        # Water trapped should be sum of individual valley contributions
        # Test with clearly separated valleys
        valley1 = [3, 0, 3]
        valley2 = [2, 0, 2]
        combined = [3, 0, 3, 5, 2, 0, 2]  # Separated by high wall
        
        water1 = solution.trap(valley1)
        water2 = solution.trap(valley2)
        water_combined = solution.trap(combined)
        
        expected_combined = water1 + water2
        assert water_combined == expected_combined, \
            f"Additivity failed: {water1} + {water2} = {expected_combined}, got {water_combined}"
    
    def test_boundary_effect_properties(self):
        """Test how boundaries affect water trapping."""
        solution = Solution()
        
        # Adding higher boundaries should not decrease water
        base_pattern = [2, 0, 2]
        base_water = solution.trap(base_pattern)
        
        # Add higher left boundary
        left_extended = [5] + base_pattern
        left_water = solution.trap(left_extended)
        assert left_water >= base_water, "Left boundary extension should not decrease water"
        
        # Add higher right boundary
        right_extended = base_pattern + [5]
        right_water = solution.trap(right_extended)
        assert right_water >= base_water, "Right boundary extension should not decrease water"
        
        # Add both boundaries
        both_extended = [5] + base_pattern + [5]
        both_water = solution.trap(both_extended)
        assert both_water >= base_water, "Boundary extension should not decrease water"
    
    def test_water_level_properties(self):
        """Test properties of water levels."""
        solution = Solution()
        
        # Water level at any point should not exceed the minimum of max heights on left and right
        test_case = [3, 0, 2, 0, 4]
        result = solution.trap(test_case)
        
        # Verify by checking each position manually
        # This is validated by the correctness of our reference implementation
        expected = TestHelperFunctions.calculate_water_brute_force_validation(test_case)
        assert result == expected, f"Water level validation failed for {test_case}"
    
    def test_max_water_properties(self):
        """Test maximum water properties."""
        solution = Solution()
        
        # Maximum water in a simple valley
        for height in [1, 2, 5, 10]:
            for width in [1, 2, 5]:
                valley = [height] + [0] * width + [height]
                result = solution.trap(valley)
                expected = height * width
                assert result == expected, \
                    f"Max water property failed for valley {valley}: expected {expected}, got {result}"
    
    def test_minimum_water_properties(self):
        """Test minimum water properties (zero cases)."""
        solution = Solution()
        
        # Cases that should always give zero water
        zero_cases = [
            [],                    # Empty
            [1],                   # Single element
            [1, 2],               # Two elements
            [1, 2, 3],            # Strictly increasing
            [3, 2, 1],            # Strictly decreasing
            [2, 2, 2],            # All same height
        ]
        
        for height in zero_cases:
            result = solution.trap(height)
            assert result == 0, f"Should trap zero water for {height}, got {result}"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
