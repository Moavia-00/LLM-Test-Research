import pytest
import heapq
from leetcode_problems.find_median_data_stream import MedianFinder, MedianFinderAlternative, MedianFinderSorted


class TestMedianFinder:
    """Test suite for the MedianFinder class with comprehensive coverage."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.median_finder = MedianFinder()
    
    # Basic functionality tests
    def test_single_element(self):
        """Test median with single element."""
        self.median_finder.addNum(1)
        assert self.median_finder.findMedian() == 1.0
        
        # Test with different values
        mf = MedianFinder()
        mf.addNum(5)
        assert mf.findMedian() == 5.0
        
        mf = MedianFinder()
        mf.addNum(-3)
        assert mf.findMedian() == -3.0
    
    def test_two_elements(self):
        """Test median with two elements."""
        self.median_finder.addNum(1)
        self.median_finder.addNum(2)
        assert self.median_finder.findMedian() == 1.5
        
        # Test with different order
        mf = MedianFinder()
        mf.addNum(2)
        mf.addNum(1)
        assert mf.findMedian() == 1.5
        
        # Test with negative numbers
        mf = MedianFinder()
        mf.addNum(-1)
        mf.addNum(-2)
        assert mf.findMedian() == -1.5
    
    def test_three_elements(self):
        """Test median with three elements."""
        self.median_finder.addNum(1)
        self.median_finder.addNum(2)
        self.median_finder.addNum(3)
        assert self.median_finder.findMedian() == 2.0
        
        # Test with different order
        mf = MedianFinder()
        mf.addNum(3)
        mf.addNum(1)
        mf.addNum(2)
        assert mf.findMedian() == 2.0
    
    def test_leetcode_example(self):
        """Test the official LeetCode example."""
        mf = MedianFinder()
        mf.addNum(1)
        mf.addNum(2)
        assert mf.findMedian() == 1.5
        mf.addNum(3)
        assert mf.findMedian() == 2.0
    
    # Edge cases and boundary conditions
    def test_duplicate_numbers(self):
        """Test with duplicate numbers."""
        self.median_finder.addNum(1)
        self.median_finder.addNum(1)
        assert self.median_finder.findMedian() == 1.0
        
        self.median_finder.addNum(1)
        assert self.median_finder.findMedian() == 1.0
        
        self.median_finder.addNum(2)
        assert self.median_finder.findMedian() == 1.0
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        self.median_finder.addNum(-1)
        assert self.median_finder.findMedian() == -1.0
        
        self.median_finder.addNum(-2)
        assert self.median_finder.findMedian() == -1.5
        
        self.median_finder.addNum(-3)
        assert self.median_finder.findMedian() == -2.0
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative numbers."""
        self.median_finder.addNum(-1)
        self.median_finder.addNum(1)
        assert self.median_finder.findMedian() == 0.0
        
        self.median_finder.addNum(0)
        assert self.median_finder.findMedian() == 0.0
        
        self.median_finder.addNum(2)
        assert self.median_finder.findMedian() == 0.5
    
    def test_zero_values(self):
        """Test with zero values."""
        self.median_finder.addNum(0)
        assert self.median_finder.findMedian() == 0.0
        
        self.median_finder.addNum(0)
        assert self.median_finder.findMedian() == 0.0
        
        self.median_finder.addNum(1)
        assert self.median_finder.findMedian() == 0.0
    
    def test_large_numbers(self):
        """Test with large numbers within constraints."""
        self.median_finder.addNum(100000)
        assert self.median_finder.findMedian() == 100000.0
        
        self.median_finder.addNum(-100000)
        assert self.median_finder.findMedian() == 0.0
        
        self.median_finder.addNum(50000)
        assert self.median_finder.findMedian() == 50000.0
    
    # Sequential addition patterns
    def test_ascending_sequence(self):
        """Test with ascending sequence."""
        for i in range(1, 6):
            self.median_finder.addNum(i)
        
        # After adding [1,2,3,4,5], median should be 3
        assert self.median_finder.findMedian() == 3.0
    
    def test_descending_sequence(self):
        """Test with descending sequence."""
        for i in range(5, 0, -1):
            self.median_finder.addNum(i)
        
        # After adding [5,4,3,2,1], median should be 3
        assert self.median_finder.findMedian() == 3.0
    
    def test_alternating_sequence(self):
        """Test with alternating high-low sequence."""
        nums = [1, 10, 2, 9, 3, 8, 4, 7, 5, 6]
        for num in nums:
            self.median_finder.addNum(num)
        
        # Median of [1,2,3,4,5,6,7,8,9,10] should be 5.5
        assert self.median_finder.findMedian() == 5.5
    
    # Heap balance verification tests
    def test_heap_balance_odd_count(self):
        """Test heap balance with odd number of elements."""
        nums = [1, 2, 3, 4, 5]
        for num in nums:
            self.median_finder.addNum(num)
        
        # Verify heap sizes
        assert len(self.median_finder.max_heap) == 3
        assert len(self.median_finder.min_heap) == 2
        assert self.median_finder.findMedian() == 3.0
    
    def test_heap_balance_even_count(self):
        """Test heap balance with even number of elements."""
        nums = [1, 2, 3, 4]
        for num in nums:
            self.median_finder.addNum(num)
        
        # Verify heap sizes
        assert len(self.median_finder.max_heap) == 2
        assert len(self.median_finder.min_heap) == 2
        assert self.median_finder.findMedian() == 2.5
    
    def test_heap_invariant_maintenance(self):
        """Test that heap invariants are maintained."""
        nums = [5, 15, 1, 3, 8, 7, 9, 2, 6, 4]
        for num in nums:
            self.median_finder.addNum(num)
            
            # Check heap size invariant
            max_size = len(self.median_finder.max_heap)
            min_size = len(self.median_finder.min_heap)
            assert abs(max_size - min_size) <= 1
            
            # Check heap property (max_heap top <= min_heap top)
            if self.median_finder.max_heap and self.median_finder.min_heap:
                max_top = -self.median_finder.max_heap[0]
                min_top = self.median_finder.min_heap[0]
                assert max_top <= min_top
    
    # Performance and stress tests
    def test_large_dataset_performance(self):
        """Test performance with large dataset."""
        import time
        
        mf = MedianFinder()
        start_time = time.time()
        
        # Add 1000 numbers
        for i in range(1000):
            mf.addNum(i % 100)  # Create some duplicates
        
        # Find median multiple times
        for _ in range(100):
            median = mf.findMedian()
        
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 1.0
        assert isinstance(median, float)
    
    def test_alternating_extremes(self):
        """Test with alternating extreme values."""
        mf = MedianFinder()
        
        # Add alternating large and small values
        for i in range(10):
            if i % 2 == 0:
                mf.addNum(100000)
            else:
                mf.addNum(-100000)
        
        # Median should be 0 (average of extremes)
        assert mf.findMedian() == 0.0
    
    # Specific algorithm tests
    def test_heap_operations_correctness(self):
        """Test that heap operations maintain correctness."""
        mf = MedianFinder()
        
        # Add numbers and verify heap properties at each step
        test_sequence = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
        expected_medians = [3.0, 2.0, 3.0, 2.0, 3.0, 3.5, 3.0, 3.5, 4.0, 3.5]
        
        for i, num in enumerate(test_sequence):
            mf.addNum(num)
            actual_median = mf.findMedian()
            assert actual_median == expected_medians[i], f"Step {i}: expected {expected_medians[i]}, got {actual_median}"
    
    def test_median_calculation_precision(self):
        """Test median calculation precision."""
        mf = MedianFinder()
        
        # Test with numbers that create precise averages
        mf.addNum(1)
        mf.addNum(3)
        assert mf.findMedian() == 2.0
        
        mf.addNum(5)
        mf.addNum(7)
        assert mf.findMedian() == 4.0  # (3+5)/2
    
    # Error handling and robustness
    def test_repeated_median_calls(self):
        """Test repeated calls to findMedian without adding numbers."""
        self.median_finder.addNum(5)
        
        # Multiple calls should return same result
        for _ in range(10):
            assert self.median_finder.findMedian() == 5.0
    
    def test_interleaved_operations(self):
        """Test interleaved add and find operations."""
        mf = MedianFinder()
        
        mf.addNum(1)
        assert mf.findMedian() == 1.0
        
        mf.addNum(2)
        assert mf.findMedian() == 1.5
        
        mf.addNum(3)
        assert mf.findMedian() == 2.0
        
        mf.addNum(4)
        assert mf.findMedian() == 2.5
        
        mf.addNum(5)
        assert mf.findMedian() == 3.0


class TestMedianFinderAlternative:
    """Test suite for the alternative MedianFinder implementation."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.median_finder = MedianFinderAlternative()
    
    def test_basic_functionality(self):
        """Test basic functionality of alternative implementation."""
        self.median_finder.addNum(1)
        assert self.median_finder.findMedian() == 1.0
        
        self.median_finder.addNum(2)
        assert self.median_finder.findMedian() == 1.5
        
        self.median_finder.addNum(3)
        assert self.median_finder.findMedian() == 2.0
    
    def test_comparison_with_main_implementation(self):
        """Test that alternative gives same results as main implementation."""
        main_mf = MedianFinder()
        alt_mf = MedianFinderAlternative()
        
        test_nums = [5, 15, 1, 3, 8, 7, 9, 2, 6, 4]
        
        for num in test_nums:
            main_mf.addNum(num)
            alt_mf.addNum(num)
            
            main_median = main_mf.findMedian()
            alt_median = alt_mf.findMedian()
            
            assert main_median == alt_median, f"Medians differ for sequence up to {num}"
    
    def test_edge_cases_alternative(self):
        """Test edge cases for alternative implementation."""
        # Single element
        self.median_finder.addNum(42)
        assert self.median_finder.findMedian() == 42.0
        
        # Negative numbers
        alt_mf = MedianFinderAlternative()
        alt_mf.addNum(-5)
        alt_mf.addNum(-10)
        assert alt_mf.findMedian() == -7.5


class TestMedianFinderSorted:
    """Test suite for the sorted list implementation (for comparison)."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.median_finder = MedianFinderSorted()
    
    def test_basic_functionality_sorted(self):
        """Test basic functionality of sorted implementation."""
        self.median_finder.addNum(1)
        assert self.median_finder.findMedian() == 1.0
        
        self.median_finder.addNum(2)
        assert self.median_finder.findMedian() == 1.5
        
        self.median_finder.addNum(3)
        assert self.median_finder.findMedian() == 2.0
    
    def test_comparison_all_implementations(self):
        """Test that all implementations give same results."""
        heap_mf = MedianFinder()
        alt_mf = MedianFinderAlternative()
        sorted_mf = MedianFinderSorted()
        
        test_nums = [3, 1, 4, 1, 5, 9, 2, 6]
        
        for num in test_nums:
            heap_mf.addNum(num)
            alt_mf.addNum(num)
            sorted_mf.addNum(num)
            
            heap_median = heap_mf.findMedian()
            alt_median = alt_mf.findMedian()
            sorted_median = sorted_mf.findMedian()
            
            assert heap_median == alt_median == sorted_median, \
                f"Implementations differ for sequence up to {num}"


class TestPerformanceComparison:
    """Performance comparison tests between implementations."""
    
    @pytest.mark.performance
    def test_performance_comparison(self):
        """Compare performance of different implementations."""
        import time
        
        test_data = list(range(1000))
        
        # Test heap implementation
        heap_mf = MedianFinder()
        start_time = time.time()
        for num in test_data:
            heap_mf.addNum(num)
            if num % 100 == 0:  # Check median periodically
                heap_mf.findMedian()
        heap_time = time.time() - start_time
        
        # Test sorted implementation
        sorted_mf = MedianFinderSorted()
        start_time = time.time()
        for num in test_data:
            sorted_mf.addNum(num)
            if num % 100 == 0:  # Check median periodically
                sorted_mf.findMedian()
        sorted_time = time.time() - start_time
        
        # Heap implementation should be significantly faster
        assert heap_time < sorted_time
        print(f"Heap time: {heap_time:.4f}s, Sorted time: {sorted_time:.4f}s")
    
    @pytest.mark.performance
    def test_large_scale_performance(self):
        """Test performance with large scale data."""
        import time
        
        mf = MedianFinder()
        start_time = time.time()
        
        # Add 10000 numbers
        for i in range(10000):
            mf.addNum(i % 1000)
        
        # Find median 1000 times
        for _ in range(1000):
            median = mf.findMedian()
        
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 5.0
        assert isinstance(median, float)


class TestEdgeCasesAndRobustness:
    """Test edge cases and robustness across all implementations."""
    
    def test_boundary_values(self):
        """Test with boundary values from constraints."""
        implementations = [MedianFinder(), MedianFinderAlternative(), MedianFinderSorted()]
        
        for mf in implementations:
            # Test constraint boundaries
            mf.addNum(-100000)
            mf.addNum(100000)
            assert mf.findMedian() == 0.0
            
            mf.addNum(0)
            assert mf.findMedian() == 0.0
    
    def test_precision_edge_cases(self):
        """Test precision in median calculations."""
        mf = MedianFinder()
        
        # Test odd/even precision
        mf.addNum(1)
        mf.addNum(2)
        mf.addNum(3)
        mf.addNum(4)
        
        # Should be exactly 2.5
        median = mf.findMedian()
        assert median == 2.5
        assert isinstance(median, float)
    
    def test_heap_property_maintenance(self):
        """Test that heap properties are maintained throughout operations."""
        mf = MedianFinder()
        
        # Add random-ish sequence
        nums = [50, 25, 75, 10, 30, 60, 80, 5, 15, 35]
        
        for num in nums:
            mf.addNum(num)
            
            # Verify heap properties
            if mf.max_heap:
                # Max heap property (parent <= children for negated values in min heap)
                for i in range(len(mf.max_heap)):
                    left_child = 2 * i + 1
                    right_child = 2 * i + 2
                    if left_child < len(mf.max_heap):
                        assert mf.max_heap[i] <= mf.max_heap[left_child]  # Min heap property for negated values
                    if right_child < len(mf.max_heap):
                        assert mf.max_heap[i] <= mf.max_heap[right_child]  # Min heap property for negated values
            
            if mf.min_heap:
                # Min heap property (parent <= children)
                for i in range(len(mf.min_heap)):
                    left_child = 2 * i + 1
                    right_child = 2 * i + 2
                    if left_child < len(mf.min_heap):
                        assert mf.min_heap[i] <= mf.min_heap[left_child]
                    if right_child < len(mf.min_heap):
                        assert mf.min_heap[i] <= mf.min_heap[right_child]


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])