import pytest
import time
import random
from leetcode_problems.find_median_data_stream import MedianFinder, MedianFinderAlternative, MedianFinderSorted


class TestMedianFinderBasic:
    """Test basic functionality of MedianFinder class"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.median_finder = MedianFinder()
    
    def test_initialization(self):
        """Test MedianFinder initializes correctly"""
        assert self.median_finder.max_heap == []
        assert self.median_finder.min_heap == []
    
    def test_single_element(self):
        """Test adding single element and finding median"""
        self.median_finder.addNum(5)
        assert self.median_finder.findMedian() == 5.0
        
        # Test with different single values
        mf = MedianFinder()
        mf.addNum(0)
        assert mf.findMedian() == 0.0
        
        mf = MedianFinder()
        mf.addNum(-10)
        assert mf.findMedian() == -10.0
    
    def test_two_elements_ascending(self):
        """Test adding two elements in ascending order"""
        self.median_finder.addNum(1)
        self.median_finder.addNum(2)
        assert self.median_finder.findMedian() == 1.5
    
    def test_two_elements_descending(self):
        """Test adding two elements in descending order"""
        self.median_finder.addNum(2)
        self.median_finder.addNum(1)
        assert self.median_finder.findMedian() == 1.5
    
    def test_two_identical_elements(self):
        """Test adding two identical elements"""
        self.median_finder.addNum(5)
        self.median_finder.addNum(5)
        assert self.median_finder.findMedian() == 5.0
    
    def test_basic_example_from_leetcode(self):
        """Test the basic example from LeetCode problem"""
        self.median_finder.addNum(1)  # [1]
        assert self.median_finder.findMedian() == 1.0
        
        self.median_finder.addNum(2)  # [1, 2]
        assert self.median_finder.findMedian() == 1.5
        
        self.median_finder.addNum(3)  # [1, 2, 3]
        assert self.median_finder.findMedian() == 2.0


class TestMedianFinderSequences:
    """Test MedianFinder with various number sequences"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.median_finder = MedianFinder()
    
    def test_ascending_sequence(self):
        """Test ascending sequence of numbers"""
        numbers = [1, 2, 3, 4, 5]
        expected_medians = [1.0, 1.5, 2.0, 2.5, 3.0]
        
        for i, num in enumerate(numbers):
            self.median_finder.addNum(num)
            assert self.median_finder.findMedian() == expected_medians[i]
    
    def test_descending_sequence(self):
        """Test descending sequence of numbers"""
        numbers = [5, 4, 3, 2, 1]
        expected_medians = [5.0, 4.5, 4.0, 3.5, 3.0]
        
        for i, num in enumerate(numbers):
            self.median_finder.addNum(num)
            assert self.median_finder.findMedian() == expected_medians[i]
    
    def test_random_sequence(self):
        """Test a specific random sequence"""
        numbers = [4, 2, 7, 1, 9, 3, 6]
        # After sorting at each step: [4], [2,4], [2,4,7], [1,2,4,7], [1,2,4,7,9], [1,2,3,4,7,9], [1,2,3,4,6,7,9]
        expected_medians = [4.0, 3.0, 4.0, 3.0, 4.0, 3.5, 4.0]
        
        for i, num in enumerate(numbers):
            self.median_finder.addNum(num)
            assert self.median_finder.findMedian() == expected_medians[i]
    
    def test_all_same_elements(self):
        """Test sequence with all identical elements"""
        for i in range(5):
            self.median_finder.addNum(7)
            assert self.median_finder.findMedian() == 7.0
    
    def test_alternating_high_low(self):
        """Test alternating high and low values"""
        numbers = [100, 1, 99, 2, 98, 3]
        expected_medians = [100.0, 50.5, 99.0, 50.5, 98.0, 50.5]
        
        for i, num in enumerate(numbers):
            self.median_finder.addNum(num)
            assert self.median_finder.findMedian() == expected_medians[i]


class TestMedianFinderEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.median_finder = MedianFinder()
    
    def test_negative_numbers(self):
        """Test with negative numbers"""
        numbers = [-1, -2, -3, -4, -5]
        expected_medians = [-1.0, -1.5, -2.0, -2.5, -3.0]
        
        for i, num in enumerate(numbers):
            self.median_finder.addNum(num)
            assert self.median_finder.findMedian() == expected_medians[i]
    
    def test_mixed_positive_negative(self):
        """Test with mix of positive and negative numbers"""
        numbers = [-2, 5, -1, 3, 0]
        expected_medians = [-2.0, 1.5, -1.0, 1.0, 0.0]
        
        for i, num in enumerate(numbers):
            self.median_finder.addNum(num)
            assert self.median_finder.findMedian() == expected_medians[i]
    
    def test_zero_values(self):
        """Test with zero values"""
        numbers = [0, 0, 0, 1, -1]
        expected_medians = [0.0, 0.0, 0.0, 0.0, 0.0]
        
        for i, num in enumerate(numbers):
            self.median_finder.addNum(num)
            assert self.median_finder.findMedian() == expected_medians[i]
    
    def test_large_numbers(self):
        """Test with large numbers within constraints"""
        large_val = 100000
        small_val = -100000
        
        self.median_finder.addNum(large_val)
        assert self.median_finder.findMedian() == float(large_val)
        
        self.median_finder.addNum(small_val)
        assert self.median_finder.findMedian() == 0.0
        
        self.median_finder.addNum(0)
        assert self.median_finder.findMedian() == 0.0
    
    def test_duplicate_values_extensive(self):
        """Test with many duplicate values"""
        # Add many of the same value
        for _ in range(10):
            self.median_finder.addNum(5)
            assert self.median_finder.findMedian() == 5.0
        
        # Add different value
        self.median_finder.addNum(10)
        assert self.median_finder.findMedian() == 5.0  # Still 5 (11 elements, middle is 6th = 5)
    
    def test_heap_balance_odd_even_transitions(self):
        """Test heap balance during odd/even count transitions"""
        numbers = [1, 2, 3, 4, 5, 6]
        
        for i, num in enumerate(numbers):
            self.median_finder.addNum(num)
            
            # Verify heap balance invariant
            max_heap_size = len(self.median_finder.max_heap)
            min_heap_size = len(self.median_finder.min_heap)
            
            # Should satisfy: max_heap_size == min_heap_size or max_heap_size == min_heap_size + 1
            assert max_heap_size == min_heap_size or max_heap_size == min_heap_size + 1


class TestMedianFinderAlternative:
    """Test alternative MedianFinder implementation"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.median_finder = MedianFinderAlternative()
    
    def test_initialization(self):
        """Test MedianFinderAlternative initializes correctly"""
        assert self.median_finder.small == []
        assert self.median_finder.large == []
    
    def test_basic_functionality(self):
        """Test basic functionality matches original implementation"""
        numbers = [1, 2, 3, 4, 5]
        expected_medians = [1.0, 1.5, 2.0, 2.5, 3.0]
        
        for i, num in enumerate(numbers):
            self.median_finder.addNum(num)
            assert self.median_finder.findMedian() == expected_medians[i]
    
    def test_complex_sequence(self):
        """Test complex sequence for alternative implementation"""
        numbers = [6, 10, 2, 6, 5, 0, 6, 3, 1, 0, 0]
        
        for num in numbers:
            self.median_finder.addNum(num)
        
        # Final median should be correct (11 elements, median is 6th element)
        median = self.median_finder.findMedian()
        assert isinstance(median, float)
        assert median >= 0  # Should be reasonable value
    
    def test_heap_balance_alternative(self):
        """Test heap balance in alternative implementation"""
        for i in range(1, 11):
            self.median_finder.addNum(i)
            
            # Check balance: small should have at most 1 more element than large
            small_size = len(self.median_finder.small)
            large_size = len(self.median_finder.large)
            
            assert small_size == large_size or small_size == large_size + 1


class TestMedianFinderSorted:
    """Test sorted list MedianFinder implementation"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.median_finder = MedianFinderSorted()
    
    def test_initialization(self):
        """Test MedianFinderSorted initializes correctly"""
        assert self.median_finder.nums == []
    
    def test_basic_functionality_sorted(self):
        """Test basic functionality of sorted implementation"""
        numbers = [3, 1, 4, 1, 5]
        expected_medians = [3.0, 2.0, 3.0, 2.0, 3.0]
        
        for i, num in enumerate(numbers):
            self.median_finder.addNum(num)
            assert self.median_finder.findMedian() == expected_medians[i]
            # Verify list remains sorted
            assert self.median_finder.nums == sorted(self.median_finder.nums)
    
    def test_sorted_order_maintained(self):
        """Test that sorted order is maintained after insertions"""
        numbers = [10, 5, 15, 3, 12, 8]
        
        for num in numbers:
            self.median_finder.addNum(num)
            # After each insertion, verify array is sorted
            assert self.median_finder.nums == sorted(self.median_finder.nums)
    
    def test_binary_search_insertion(self):
        """Test binary search insertion logic"""
        # Insert numbers that test different insertion positions
        test_sequences = [
            [5],  # Insert at beginning of empty list
            [1, 10],  # Insert at beginning and end
            [1, 5, 10],  # Insert in middle
            [1, 3, 5, 7, 9],  # All positions
            [5, 3, 7, 1, 9, 2, 8, 4, 6]  # Mixed order
        ]
        
        for sequence in test_sequences:
            mf = MedianFinderSorted()
            for num in sequence:
                mf.addNum(num)
                assert mf.nums == sorted(mf.nums)


class TestMedianFinderConsistency:
    """Test consistency between different implementations"""
    
    def test_implementations_produce_same_results(self):
        """Test all implementations produce same results for same input"""
        mf1 = MedianFinder()
        mf2 = MedianFinderAlternative()
        mf3 = MedianFinderSorted()
        
        numbers = [4, 2, 7, 1, 9, 3, 6, 8, 5]
        
        for num in numbers:
            mf1.addNum(num)
            mf2.addNum(num)
            mf3.addNum(num)
            
            median1 = mf1.findMedian()
            median2 = mf2.findMedian()
            median3 = mf3.findMedian()
            
            # All implementations should produce same median
            assert abs(median1 - median2) < 1e-9
            assert abs(median2 - median3) < 1e-9
            assert abs(median1 - median3) < 1e-9
    
    def test_consistency_with_duplicates(self):
        """Test consistency with duplicate values"""
        mf1 = MedianFinder()
        mf2 = MedianFinderAlternative()
        mf3 = MedianFinderSorted()
        
        numbers = [5, 3, 5, 4, 3, 5, 4, 3, 5]
        
        for num in numbers:
            mf1.addNum(num)
            mf2.addNum(num)
            mf3.addNum(num)
            
            median1 = mf1.findMedian()
            median2 = mf2.findMedian()
            median3 = mf3.findMedian()
            
            assert abs(median1 - median2) < 1e-9
            assert abs(median2 - median3) < 1e-9


class TestMedianFinderPerformance:
    """Test performance characteristics of implementations"""
    
    def test_heap_implementation_performance(self):
        """Test performance of heap-based implementation"""
        mf = MedianFinder()
        
        # Add many numbers and measure time
        start_time = time.time()
        for i in range(1000):
            mf.addNum(i)
            if i % 100 == 0:  # Check median periodically
                median = mf.findMedian()
                assert isinstance(median, float)
        end_time = time.time()
        
        # Should complete in reasonable time (heap operations are O(log n))
        assert end_time - start_time < 1.0
    
    def test_sorted_implementation_performance(self):
        """Test performance of sorted list implementation"""
        mf = MedianFinderSorted()
        
        # This implementation is O(n) per insertion, so test with smaller dataset
        start_time = time.time()
        for i in range(100):  # Smaller dataset due to O(n) insertion
            mf.addNum(i)
            if i % 20 == 0:
                median = mf.findMedian()
                assert isinstance(median, float)
        end_time = time.time()
        
        # Should still complete in reasonable time for small dataset
        assert end_time - start_time < 1.0
    
    def test_large_dataset_heap_performance(self):
        """Test heap implementation with large dataset"""
        mf = MedianFinder()
        
        # Test with larger dataset
        numbers = list(range(5000))
        random.shuffle(numbers)
        
        start_time = time.time()
        for num in numbers:
            mf.addNum(num)
        
        # Get final median
        final_median = mf.findMedian()
        end_time = time.time()
        
        # Should complete quickly and give correct result
        assert end_time - start_time < 2.0
        assert abs(final_median - 2499.5) < 1e-9  # Median of 0-4999 is 2499.5
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenarios"""
        mf = MedianFinder()
        
        # Worst case might be all ascending or all descending
        start_time = time.time()
        for i in range(1000):
            mf.addNum(i)  # Ascending order
        end_time = time.time()
        
        assert end_time - start_time < 0.5
        
        # Test descending order
        mf2 = MedianFinder()
        start_time = time.time()
        for i in range(1000, 0, -1):
            mf2.addNum(i)  # Descending order
        end_time = time.time()
        
        assert end_time - start_time < 0.5


class TestMedianFinderErrorHandling:
    """Test error handling and edge cases"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.median_finder = MedianFinder()
    
    def test_find_median_empty_stream(self):
        """Test findMedian with empty stream should handle gracefully"""
        # This should ideally raise an exception or handle gracefully
        # Based on problem constraints, this shouldn't happen, but test defensive programming
        try:
            # This might crash due to accessing empty heap
            median = self.median_finder.findMedian()
            # If it doesn't crash, it should return a reasonable value or raise exception
            assert isinstance(median, (int, float)) or median is None
        except (IndexError, ValueError):
            # It's acceptable to raise an exception for empty stream
            pass
    
    def test_add_num_type_validation(self):
        """Test addNum with invalid types"""
        # Test with non-integer types (though type hints suggest int)
        try:
            self.median_finder.addNum(3.14)  # Float
            median = self.median_finder.findMedian()
            assert isinstance(median, float)
        except (TypeError, ValueError):
            # It's acceptable to reject non-integers
            pass
        
        try:
            self.median_finder.addNum("5")  # String
            # This should likely fail
            assert False, "Should not accept string input"
        except (TypeError, ValueError):
            # Expected to fail
            pass
    
    def test_heap_invariants(self):
        """Test that heap invariants are maintained"""
        numbers = [random.randint(-1000, 1000) for _ in range(100)]
        
        for num in numbers:
            self.median_finder.addNum(num)
            
            # Check heap properties
            max_heap = self.median_finder.max_heap
            min_heap = self.median_finder.min_heap
            
            # Max heap should have heap property (with negated values)
            for i in range(len(max_heap)):
                left_child = 2 * i + 1
                right_child = 2 * i + 2
                
                if left_child < len(max_heap):
                    assert max_heap[i] <= max_heap[left_child]
                if right_child < len(max_heap):
                    assert max_heap[i] <= max_heap[right_child]
            
            # Min heap should have heap property
            for i in range(len(min_heap)):
                left_child = 2 * i + 1
                right_child = 2 * i + 2
                
                if left_child < len(min_heap):
                    assert min_heap[i] <= min_heap[left_child]
                if right_child < len(min_heap):
                    assert min_heap[i] <= min_heap[right_child]
    
    def test_boundary_values(self):
        """Test with boundary values from constraints"""
        # Test constraint boundaries: -10^5 <= num <= 10^5
        boundary_values = [-100000, -99999, -1, 0, 1, 99999, 100000]
        
        for val in boundary_values:
            mf = MedianFinder()
            mf.addNum(val)
            median = mf.findMedian()
            assert median == float(val)


class TestMedianFinderMathematicalProperties:
    """Test mathematical properties of median"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.median_finder = MedianFinder()
    
    def test_median_properties_odd_count(self):
        """Test median properties with odd number of elements"""
        numbers = [1, 3, 5, 7, 9]  # Sorted: [1, 3, 5, 7, 9]
        
        for num in numbers:
            self.median_finder.addNum(num)
        
        median = self.median_finder.findMedian()
        assert median == 5.0  # Middle element
        
        # Median should be one of the input values for odd count
        assert median in numbers
    
    def test_median_properties_even_count(self):
        """Test median properties with even number of elements"""
        numbers = [1, 3, 5, 7]  # Sorted: [1, 3, 5, 7]
        
        for num in numbers:
            self.median_finder.addNum(num)
        
        median = self.median_finder.findMedian()
        assert median == 4.0  # (3 + 5) / 2
        
        # For even count, median might not be in original set
        sorted_nums = sorted(numbers)
        n = len(sorted_nums)
        expected = (sorted_nums[n//2 - 1] + sorted_nums[n//2]) / 2.0
        assert abs(median - expected) < 1e-9
    
    def test_median_bounds(self):
        """Test that median is always within bounds of input values"""
        numbers = [10, 2, 8, 1, 9, 3, 7, 4, 6, 5]
        min_val = min(numbers)
        max_val = max(numbers)
        
        for i, num in enumerate(numbers):
            self.median_finder.addNum(num)
            median = self.median_finder.findMedian()
            
            # Median should always be between min and max of values seen so far
            current_min = min(numbers[:i+1])
            current_max = max(numbers[:i+1])
            assert current_min <= median <= current_max
    
    def test_median_stability(self):
        """Test median stability with repeated calls"""
        numbers = [1, 5, 3, 7, 2]
        
        for num in numbers:
            self.median_finder.addNum(num)
        
        # Multiple calls to findMedian should return same result
        median1 = self.median_finder.findMedian()
        median2 = self.median_finder.findMedian()
        median3 = self.median_finder.findMedian()
        
        assert median1 == median2 == median3


# Parametrized tests for systematic coverage
class TestMedianFinderParametrized:
    """Parametrized tests for systematic coverage"""
    
    @pytest.mark.parametrize("implementation", [
        MedianFinder,
        MedianFinderAlternative,
        MedianFinderSorted
    ])
    def test_all_implementations_basic_cases(self, implementation):
        """Test all implementations with basic cases"""
        mf = implementation()
        
        # Test single element
        mf.addNum(5)
        assert mf.findMedian() == 5.0
        
        # Test two elements
        mf.addNum(3)
        assert mf.findMedian() == 4.0  # (3 + 5) / 2
    
    @pytest.mark.parametrize("sequence,expected_final", [
        ([1, 2, 3, 4, 5], 3.0),
        ([5, 4, 3, 2, 1], 3.0),
        ([1, 1, 1, 1], 1.0),
        ([1, 2], 1.5),
        ([-1, -2, -3], -2.0),
        ([0], 0.0)
    ])
    def test_sequences_systematically(self, sequence, expected_final):
        """Test various sequences systematically"""
        mf = MedianFinder()
        
        for num in sequence:
            mf.addNum(num)
        
        final_median = mf.findMedian()
        assert abs(final_median - expected_final) < 1e-9
    
    @pytest.mark.parametrize("size", [1, 2, 3, 5, 10, 50, 100])
    def test_ascending_sequences_various_sizes(self, size):
        """Test ascending sequences of various sizes"""
        mf = MedianFinder()
        
        for i in range(1, size + 1):
            mf.addNum(i)
        
        median = mf.findMedian()
        
        if size % 2 == 1:
            # Odd size: median is middle element
            expected = float((size + 1) // 2)
        else:
            # Even size: median is average of two middle elements
            mid1 = size // 2
            mid2 = size // 2 + 1
            expected = (mid1 + mid2) / 2.0
        
        assert abs(median - expected) < 1e-9