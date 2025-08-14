"""
Comprehensive pytest unit tests for LeetCode Problem 295: Find Median from Data Stream

This test suite provides complete coverage of all code paths, edge cases,
and boundary conditions for all MedianFinder implementations.
"""

import pytest
import time
import random
from typing import List
from leetcode_problems.find_median_data_stream import MedianFinder, MedianFinderAlternative, MedianFinderSorted


# Prevent pytest from running the base class directly
class TestMedianFinderBase:
    """Base test class with common test methods for all implementations."""
    
    # This prevents pytest from discovering this class as a test class
    __test__ = False
    
    def get_finder_class(self):
        """Override in subclasses to specify which implementation to test."""
        raise NotImplementedError
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.finder = self.get_finder_class()()
    
    # ==================== BASIC FUNCTIONALITY TESTS ====================
    
    def test_leetcode_example_1(self):
        """Test the classic LeetCode example."""
        # Input: ["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"]
        # Values: [[], [1], [2], [], [3], []]
        # Expected: [null, null, null, 1.5, null, 2.0]
        
        self.finder.addNum(1)
        self.finder.addNum(2)
        median1 = self.finder.findMedian()
        assert median1 == 1.5, f"Expected 1.5, got {median1}"
        
        self.finder.addNum(3)
        median2 = self.finder.findMedian()
        assert median2 == 2.0, f"Expected 2.0, got {median2}"
    
    def test_single_element(self):
        """Test with single element."""
        self.finder.addNum(5)
        median = self.finder.findMedian()
        assert median == 5.0, f"Expected 5.0, got {median}"
    
    def test_two_elements_ascending(self):
        """Test with two elements in ascending order."""
        self.finder.addNum(1)
        self.finder.addNum(3)
        median = self.finder.findMedian()
        assert median == 2.0, f"Expected 2.0, got {median}"
    
    def test_two_elements_descending(self):
        """Test with two elements in descending order."""
        self.finder.addNum(5)
        self.finder.addNum(2)
        median = self.finder.findMedian()
        assert median == 3.5, f"Expected 3.5, got {median}"
    
    def test_two_identical_elements(self):
        """Test with two identical elements."""
        self.finder.addNum(4)
        self.finder.addNum(4)
        median = self.finder.findMedian()
        assert median == 4.0, f"Expected 4.0, got {median}"
    
    def test_three_elements_sorted(self):
        """Test with three elements in sorted order."""
        self.finder.addNum(1)
        self.finder.addNum(2)
        self.finder.addNum(3)
        median = self.finder.findMedian()
        assert median == 2.0, f"Expected 2.0, got {median}"
    
    def test_three_elements_reverse_sorted(self):
        """Test with three elements in reverse sorted order."""
        self.finder.addNum(3)
        self.finder.addNum(2)
        self.finder.addNum(1)
        median = self.finder.findMedian()
        assert median == 2.0, f"Expected 2.0, got {median}"
    
    def test_four_elements_even_count(self):
        """Test with four elements (even count)."""
        self.finder.addNum(1)
        self.finder.addNum(2)
        self.finder.addNum(3)
        self.finder.addNum(4)
        median = self.finder.findMedian()
        assert median == 2.5, f"Expected 2.5, got {median}"
    
    # ==================== EDGE CASES AND BOUNDARY CONDITIONS ====================
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        self.finder.addNum(-5)
        self.finder.addNum(-3)
        self.finder.addNum(-1)
        median = self.finder.findMedian()
        assert median == -3.0, f"Expected -3.0, got {median}"
    
    def test_mixed_positive_negative(self):
        """Test with mix of positive and negative numbers."""
        self.finder.addNum(-2)
        self.finder.addNum(1)
        self.finder.addNum(-1)
        self.finder.addNum(3)
        median = self.finder.findMedian()
        assert median == 0.0, f"Expected 0.0, got {median}"
    
    def test_zero_values(self):
        """Test with zero values."""
        self.finder.addNum(0)
        self.finder.addNum(0)
        self.finder.addNum(1)
        median = self.finder.findMedian()
        assert median == 0.0, f"Expected 0.0, got {median}"
    
    def test_constraint_boundary_values(self):
        """Test with boundary values from constraints (-10^5 to 10^5)."""
        self.finder.addNum(-100000)
        self.finder.addNum(100000)
        median = self.finder.findMedian()
        assert median == 0.0, f"Expected 0.0, got {median}"
        
        self.finder.addNum(0)
        median = self.finder.findMedian()
        assert median == 0.0, f"Expected 0.0, got {median}"
    
    def test_large_numbers(self):
        """Test with large numbers within constraints."""
        self.finder.addNum(99999)
        self.finder.addNum(99998)
        self.finder.addNum(99997)
        median = self.finder.findMedian()
        assert median == 99998.0, f"Expected 99998.0, got {median}"
    
    def test_duplicate_values_odd_count(self):
        """Test with duplicate values and odd count."""
        self.finder.addNum(5)
        self.finder.addNum(5)
        self.finder.addNum(5)
        median = self.finder.findMedian()
        assert median == 5.0, f"Expected 5.0, got {median}"
    
    def test_duplicate_values_even_count(self):
        """Test with duplicate values and even count."""
        self.finder.addNum(3)
        self.finder.addNum(3)
        self.finder.addNum(3)
        self.finder.addNum(3)
        median = self.finder.findMedian()
        assert median == 3.0, f"Expected 3.0, got {median}"
    
    def test_alternating_small_large(self):
        """Test with alternating small and large values."""
        values = [1, 100, 2, 99, 3, 98, 4, 97]
        for val in values:
            self.finder.addNum(val)
        
        median = self.finder.findMedian()
        # Sorted: [1, 2, 3, 4, 97, 98, 99, 100]
        # Median of 8 elements: (4 + 97) / 2 = 50.5
        assert median == 50.5, f"Expected 50.5, got {median}"
    
    # ==================== SEQUENTIAL PATTERN TESTS ====================
    
    def test_ascending_sequence(self):
        """Test with ascending sequence."""
        for i in range(1, 6):  # 1, 2, 3, 4, 5
            self.finder.addNum(i)
        
        median = self.finder.findMedian()
        assert median == 3.0, f"Expected 3.0, got {median}"
    
    def test_descending_sequence(self):
        """Test with descending sequence."""
        for i in range(5, 0, -1):  # 5, 4, 3, 2, 1
            self.finder.addNum(i)
        
        median = self.finder.findMedian()
        assert median == 3.0, f"Expected 3.0, got {median}"
    
    def test_random_insertion_order(self):
        """Test with random insertion order but known final sequence."""
        values = [3, 1, 4, 1, 5, 9, 2, 6]
        for val in values:
            self.finder.addNum(val)
        
        # Sorted: [1, 1, 2, 3, 4, 5, 6, 9]
        # Median of 8 elements: (3 + 4) / 2 = 3.5
        median = self.finder.findMedian()
        assert median == 3.5, f"Expected 3.5, got {median}"
    
    def test_step_by_step_median_tracking(self):
        """Test median after each addition step by step."""
        expected_medians = [1.0, 1.5, 2.0, 2.5, 3.0]
        values = [1, 2, 3, 4, 5]
        
        for i, val in enumerate(values):
            self.finder.addNum(val)
            median = self.finder.findMedian()
            assert abs(median - expected_medians[i]) < 1e-9, f"Step {i+1}: Expected {expected_medians[i]}, got {median}"
    
    # ==================== PRECISION AND FLOATING POINT TESTS ====================
    
    def test_floating_point_precision(self):
        """Test floating point precision with specific values."""
        self.finder.addNum(1)
        self.finder.addNum(2)
        median = self.finder.findMedian()
        # Should be exactly 1.5, not 1.4999999999999998
        assert median == 1.5, f"Expected exactly 1.5, got {median}"
    
    def test_large_difference_averaging(self):
        """Test averaging of very different numbers."""
        self.finder.addNum(-50000)
        self.finder.addNum(50000)
        median = self.finder.findMedian()
        assert median == 0.0, f"Expected 0.0, got {median}"
    
    def test_odd_sum_division(self):
        """Test division of odd sums."""
        self.finder.addNum(1)
        self.finder.addNum(4)
        median = self.finder.findMedian()
        assert median == 2.5, f"Expected 2.5, got {median}"
    
    # ==================== PERFORMANCE TESTS ====================
    
    def test_performance_many_additions(self):
        """Test performance with many additions."""
        start_time = time.time()
        
        # Add 1000 numbers
        for i in range(1000):
            self.finder.addNum(i)
        
        end_time = time.time()
        duration = end_time - start_time
        
        # Should complete within reasonable time
        assert duration < 1.0, f"Performance test failed: took {duration} seconds"
        
        # Verify final median
        median = self.finder.findMedian()
        assert abs(median - 499.5) < 1e-9, f"Expected 499.5, got {median}"
    
    def test_performance_interleaved_operations(self):
        """Test performance with interleaved additions and median queries."""
        start_time = time.time()
        
        for i in range(500):
            self.finder.addNum(i)
            if i % 10 == 0:  # Query median every 10 additions
                median = self.finder.findMedian()
                assert isinstance(median, float), "Median should be float"
        
        end_time = time.time()
        duration = end_time - start_time
        
        assert duration < 1.0, f"Interleaved operations took too long: {duration} seconds"
    
    def test_performance_worst_case_pattern(self):
        """Test performance with worst-case insertion pattern."""
        start_time = time.time()
        
        # Alternating extremes to stress heap rebalancing
        for i in range(250):
            self.finder.addNum(i)
            self.finder.addNum(1000 - i)
        
        end_time = time.time()
        duration = end_time - start_time
        
        assert duration < 1.0, f"Worst-case pattern took too long: {duration} seconds"
        
        # Verify correctness
        median = self.finder.findMedian()
        assert isinstance(median, float), "Median should be float"
    
    # ==================== CONSISTENCY AND CORRECTNESS TESTS ====================
    
    def test_median_consistency_with_sorted_reference(self):
        """Test that median matches reference implementation using sorted list."""
        test_values = [5, 15, 1, 3, 8, 7, 9, 2, 6, 4]
        reference_list = []
        
        for val in test_values:
            self.finder.addNum(val)
            reference_list.append(val)
            reference_list.sort()
            
            # Calculate reference median
            n = len(reference_list)
            if n % 2 == 1:
                expected_median = float(reference_list[n // 2])
            else:
                expected_median = (reference_list[n // 2 - 1] + reference_list[n // 2]) / 2.0
            
            actual_median = self.finder.findMedian()
            assert abs(actual_median - expected_median) < 1e-9, f"Inconsistency at step {len(reference_list)}: expected {expected_median}, got {actual_median}"
    
    def test_heap_invariant_maintenance(self):
        """Test that heap invariants are maintained (for heap-based implementations)."""
        # Add various numbers and check state
        values = [10, 5, 15, 3, 7, 12, 18, 1, 4, 6, 8, 11, 14, 16, 20]
        
        for val in values:
            self.finder.addNum(val)
            
            # For heap-based implementations, check basic invariants
            if hasattr(self.finder, 'max_heap') and hasattr(self.finder, 'min_heap'):
                max_heap_size = len(self.finder.max_heap)
                min_heap_size = len(self.finder.min_heap)
                
                # Size invariant: sizes should differ by at most 1
                assert abs(max_heap_size - min_heap_size) <= 1, f"Heap size invariant violated: max_heap={max_heap_size}, min_heap={min_heap_size}"
                
                # Median should always be valid
                median = self.finder.findMedian()
                assert isinstance(median, float), "Median should be float"
    
    # ==================== STRESS TESTS ====================
    
    def test_stress_random_values(self):
        """Stress test with random values."""
        random.seed(42)  # For reproducibility
        values = [random.randint(-100000, 100000) for _ in range(100)]
        
        for val in values:
            self.finder.addNum(val)
        
        # Just verify that we can compute median without errors
        median = self.finder.findMedian()
        assert isinstance(median, float), "Median should be float"
        assert -100000 <= median <= 100000, f"Median {median} outside expected range"
    
    def test_stress_all_same_values(self):
        """Stress test with all identical values."""
        value = 42
        for _ in range(100):
            self.finder.addNum(value)
        
        median = self.finder.findMedian()
        assert median == float(value), f"Expected {value}, got {median}"
    
    def test_stress_alternating_two_values(self):
        """Stress test with alternating between two values."""
        for i in range(100):
            if i % 2 == 0:
                self.finder.addNum(1)
            else:
                self.finder.addNum(3)
        
        median = self.finder.findMedian()
        assert median == 2.0, f"Expected 2.0, got {median}"


# ==================== IMPLEMENTATION-SPECIFIC TEST CLASSES ====================

class TestMedianFinder(TestMedianFinderBase):
    """Test the main MedianFinder implementation."""
    
    # Enable pytest discovery for this class
    __test__ = True
    
    def get_finder_class(self):
        return MedianFinder
    
    def test_heap_structure_specific(self):
        """Test specific to heap structure of main implementation."""
        # Add numbers and verify heap properties
        self.finder.addNum(5)
        self.finder.addNum(3)
        self.finder.addNum(7)
        
        # Check that heaps exist and have correct sizes
        assert hasattr(self.finder, 'max_heap'), "Should have max_heap attribute"
        assert hasattr(self.finder, 'min_heap'), "Should have min_heap attribute"
        
        total_size = len(self.finder.max_heap) + len(self.finder.min_heap)
        assert total_size == 3, f"Expected total size 3, got {total_size}"
    
    def test_heap_balancing_logic(self):
        """Test the specific heap balancing logic."""
        # Test the invariant: len(max_heap) == len(min_heap) or len(max_heap) == len(min_heap) + 1
        for i in range(10):
            self.finder.addNum(i)
            max_size = len(self.finder.max_heap)
            min_size = len(self.finder.min_heap)
            assert max_size == min_size or max_size == min_size + 1, f"Heap balance invariant violated at step {i+1}"


class TestMedianFinderAlternative(TestMedianFinderBase):
    """Test the alternative MedianFinder implementation."""
    
    # Enable pytest discovery for this class
    __test__ = True
    
    def get_finder_class(self):
        return MedianFinderAlternative
    
    def test_alternative_heap_structure(self):
        """Test specific to alternative implementation's heap structure."""
        self.finder.addNum(5)
        self.finder.addNum(3)
        self.finder.addNum(7)
        
        assert hasattr(self.finder, 'small'), "Should have small heap attribute"
        assert hasattr(self.finder, 'large'), "Should have large heap attribute"
        
        total_size = len(self.finder.small) + len(self.finder.large)
        assert total_size == 3, f"Expected total size 3, got {total_size}"
    
    def test_alternative_balancing_logic(self):
        """Test the alternative implementation's balancing logic."""
        # This implementation maintains: len(small) >= len(large)
        for i in range(10):
            self.finder.addNum(i)
            small_size = len(self.finder.small)
            large_size = len(self.finder.large)
            assert small_size >= large_size, f"Alternative balance invariant violated at step {i+1}: small={small_size}, large={large_size}"
            assert small_size - large_size <= 1, f"Size difference too large at step {i+1}"


class TestMedianFinderSorted(TestMedianFinderBase):
    """Test the sorted list MedianFinder implementation."""
    
    # Enable pytest discovery for this class
    __test__ = True
    
    def get_finder_class(self):
        return MedianFinderSorted
    
    def test_sorted_list_structure(self):
        """Test specific to sorted list implementation."""
        values = [5, 3, 7, 1, 9]
        for val in values:
            self.finder.addNum(val)
        
        assert hasattr(self.finder, 'nums'), "Should have nums attribute"
        assert len(self.finder.nums) == 5, f"Expected length 5, got {len(self.finder.nums)}"
        
        # Verify list is sorted
        for i in range(1, len(self.finder.nums)):
            assert self.finder.nums[i-1] <= self.finder.nums[i], f"List not sorted at position {i}"
    
    def test_sorted_insertion_correctness(self):
        """Test that insertion maintains sorted order."""
        values = [5, 3, 7, 1, 9, 4, 6, 2, 8]
        for val in values:
            self.finder.addNum(val)
            # Verify sorted property after each insertion
            for i in range(1, len(self.finder.nums)):
                assert self.finder.nums[i-1] <= self.finder.nums[i], f"Sort order violated after adding {val}"
    
    def test_performance_comparison_note(self):
        """Note about performance characteristics of sorted implementation."""
        # This test documents the O(n) insertion time characteristic
        start_time = time.time()
        
        for i in range(100):
            self.finder.addNum(i)
        
        end_time = time.time()
        duration = end_time - start_time
        
        # This implementation is slower but should still complete
        assert duration < 5.0, f"Sorted implementation took too long: {duration} seconds"


# ==================== CROSS-IMPLEMENTATION CONSISTENCY TESTS ====================

class TestCrossImplementationConsistency:
    """Test that all implementations produce the same results."""
    
    def test_consistency_across_implementations(self):
        """Test that all three implementations give the same results."""
        finder1 = MedianFinder()
        finder2 = MedianFinderAlternative()
        finder3 = MedianFinderSorted()
        
        test_values = [5, 15, 1, 3, 8, 7, 9, 2, 6, 4]
        
        for val in test_values:
            finder1.addNum(val)
            finder2.addNum(val)
            finder3.addNum(val)
            
            median1 = finder1.findMedian()
            median2 = finder2.findMedian()
            median3 = finder3.findMedian()
            
            assert abs(median1 - median2) < 1e-9, f"Inconsistency between main and alternative: {median1} vs {median2}"
            assert abs(median1 - median3) < 1e-9, f"Inconsistency between main and sorted: {median1} vs {median3}"
            assert abs(median2 - median3) < 1e-9, f"Inconsistency between alternative and sorted: {median2} vs {median3}"
    
    def test_consistency_with_edge_cases(self):
        """Test consistency across implementations with edge cases."""
        edge_test_cases = [
            [1],
            [1, 2],
            [2, 1],
            [1, 1],
            [-1, 0, 1],
            [100000, -100000],
            [5, 5, 5, 5, 5],
        ]
        
        for test_values in edge_test_cases:
            finder1 = MedianFinder()
            finder2 = MedianFinderAlternative()
            finder3 = MedianFinderSorted()
            
            for val in test_values:
                finder1.addNum(val)
                finder2.addNum(val)
                finder3.addNum(val)
            
            median1 = finder1.findMedian()
            median2 = finder2.findMedian()
            median3 = finder3.findMedian()
            
            assert abs(median1 - median2) < 1e-9, f"Edge case inconsistency between main and alternative for {test_values}: {median1} vs {median2}"
            assert abs(median1 - median3) < 1e-9, f"Edge case inconsistency between main and sorted for {test_values}: {median1} vs {median3}"


# ==================== PARAMETRIZED TESTS ====================

class TestMedianFinderParametrized:
    """Parametrized tests for comprehensive coverage."""
    
    @pytest.mark.parametrize("finder_class", [MedianFinder, MedianFinderAlternative, MedianFinderSorted])
    def test_parametrized_basic_cases(self, finder_class):
        """Test basic cases across all implementations."""
        finder = finder_class()
        
        # Test single element
        finder.addNum(5)
        assert finder.findMedian() == 5.0
        
        # Test two elements
        finder.addNum(3)
        assert finder.findMedian() == 4.0  # (5 + 3) / 2
    
    @pytest.mark.parametrize("finder_class", [MedianFinder, MedianFinderAlternative, MedianFinderSorted])
    @pytest.mark.parametrize("values,expected", [
        ([1], 1.0),
        ([1, 2], 1.5),
        ([1, 2, 3], 2.0),
        ([1, 2, 3, 4], 2.5),
        ([5, 1, 3], 3.0),
        ([-1, 0, 1], 0.0),
        ([10, 10, 10], 10.0),
    ])
    def test_parametrized_sequences(self, finder_class, values, expected):
        """Test various sequences across all implementations."""
        finder = finder_class()
        for val in values:
            finder.addNum(val)
        
        result = finder.findMedian()
        assert abs(result - expected) < 1e-9, f"Expected {expected}, got {result} for {values}"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"])
