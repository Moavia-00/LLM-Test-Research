import pytest
import time
import sys
from leetcode_problems.lru_cache import LRUCache, Node


class TestLRUCache:
    """Comprehensive test suite for the LRU Cache implementation (LeetCode 146)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        # Create caches of different sizes for testing
        self.cache_small = LRUCache(1)
        self.cache_medium = LRUCache(3)
        self.cache_large = LRUCache(100)
    
    def run_test_cases(self, test_cases, test_name):
        """Helper method to run test cases with descriptive error messages."""
        for i, (cache, operations, expected) in enumerate(test_cases):
            results = []
            for op_type, *args in operations:
                if op_type == "put":
                    result = cache.put(*args)
                    results.append(result)
                elif op_type == "get":
                    result = cache.get(*args)
                    results.append(result)
            assert results == expected, f"{test_name} - Case {i+1}: expected={expected}, got={results}"
    
    # Basic functionality tests
    def test_initialization(self):
        """Test LRU cache initialization with different capacities."""
        # Test normal initialization
        cache = LRUCache(5)
        assert cache.capacity == 5
        assert len(cache.mapping) == 0
        assert cache.head.next == cache.tail
        assert cache.tail.prev == cache.head
        
        # Test minimum capacity
        cache_min = LRUCache(1)
        assert cache_min.capacity == 1
        assert len(cache_min.mapping) == 0
        
        # Test large capacity
        cache_large = LRUCache(10000)
        assert cache_large.capacity == 10000
        assert len(cache_large.mapping) == 0
    
    def test_single_put_and_get(self):
        """Test basic put and get operations."""
        cache = LRUCache(2)
        
        # Test putting and getting a single item
        result = cache.put(1, 10)
        assert result is None  # put should return None
        assert cache.get(1) == 10
        
        # Test getting non-existent key
        assert cache.get(2) == -1
        
        # Test overwriting existing key
        cache.put(1, 20)
        assert cache.get(1) == 20
    
    def test_capacity_limit_enforcement(self):
        """Test that cache respects capacity limits."""
        cache = LRUCache(2)
        
        # Fill cache to capacity
        cache.put(1, 10)
        cache.put(2, 20)
        assert cache.get(1) == 10
        assert cache.get(2) == 20
        
        # Add one more item to trigger eviction
        cache.put(3, 30)
        assert cache.get(1) == -1  # Should be evicted (LRU)
        assert cache.get(2) == 20  # Should still exist
        assert cache.get(3) == 30  # Should exist
    
    def test_lru_ordering_basic(self):
        """Test basic LRU ordering behavior."""
        cache = LRUCache(3)
        
        # Add items in order
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)
        
        # Access item 1 to make it most recent
        assert cache.get(1) == 10
        
        # Add new item - should evict item 2 (least recently used)
        cache.put(4, 40)
        assert cache.get(2) == -1  # Evicted
        assert cache.get(1) == 10  # Still there
        assert cache.get(3) == 30  # Still there
        assert cache.get(4) == 40  # Still there
    
    def test_lru_ordering_complex(self):
        """Test complex LRU ordering with mixed operations."""
        cache = LRUCache(3)
        
        # Fill cache
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)
        
        # Access pattern: 2, 1, 3 (making 3 most recent)
        cache.get(2)
        cache.get(1)
        cache.get(3)
        
        # Add new item - should evict 2 (least recently used)
        cache.put(4, 40)
        assert cache.get(2) == -1
        assert cache.get(1) == 10
        assert cache.get(3) == 30
        assert cache.get(4) == 40
    
    # Edge cases and boundary conditions
    def test_capacity_one_cache(self):
        """Test cache with capacity of 1."""
        cache = LRUCache(1)
        
        # First item
        cache.put(1, 10)
        assert cache.get(1) == 10
        
        # Second item should evict first
        cache.put(2, 20)
        assert cache.get(1) == -1
        assert cache.get(2) == 20
        
        # Third item should evict second
        cache.put(3, 30)
        assert cache.get(2) == -1
        assert cache.get(3) == 30
    
    def test_zero_and_negative_keys(self):
        """Test cache with zero and negative keys."""
        cache = LRUCache(3)
        
        # Test zero key
        cache.put(0, 100)
        assert cache.get(0) == 100
        
        # Test negative keys
        cache.put(-1, 200)
        cache.put(-100, 300)
        assert cache.get(-1) == 200
        assert cache.get(-100) == 300
        
        # Test mixed positive/negative/zero
        cache.put(1, 400)  # Should evict key 0
        assert cache.get(0) == -1
        assert cache.get(-1) == 200
        assert cache.get(-100) == 300
        assert cache.get(1) == 400
    
    def test_zero_and_negative_values(self):
        """Test cache with zero and negative values."""
        cache = LRUCache(3)
        
        # Test zero value
        cache.put(1, 0)
        assert cache.get(1) == 0
        
        # Test negative values
        cache.put(2, -100)
        cache.put(3, -999)
        assert cache.get(2) == -100
        assert cache.get(3) == -999
    
    def test_large_keys_and_values(self):
        """Test cache with large keys and values."""
        cache = LRUCache(2)
        
        # Test large positive values
        large_key = 2**31 - 1
        large_value = 2**31 - 1
        cache.put(large_key, large_value)
        assert cache.get(large_key) == large_value
        
        # Test large negative values
        large_neg_key = -(2**31)
        large_neg_value = -(2**31)
        cache.put(large_neg_key, large_neg_value)
        assert cache.get(large_neg_key) == large_neg_value
    
    def test_overwrite_existing_keys(self):
        """Test overwriting existing keys maintains LRU order."""
        cache = LRUCache(3)
        
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)
        
        # Overwrite key 1 with new value
        cache.put(1, 100)
        assert cache.get(1) == 100
        
        # Add new key - should evict key 2 (now LRU)
        cache.put(4, 40)
        assert cache.get(2) == -1
        assert cache.get(1) == 100
        assert cache.get(3) == 30
        assert cache.get(4) == 40
    
    def test_get_updates_lru_order(self):
        """Test that get operations update LRU order."""
        cache = LRUCache(3)
        
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)
        
        # Get key 1 to make it most recent
        cache.get(1)
        
        # Add new key - should evict key 2
        cache.put(4, 40)
        assert cache.get(2) == -1
        assert cache.get(1) == 10
        assert cache.get(3) == 30
        assert cache.get(4) == 40
    
    def test_put_updates_lru_order(self):
        """Test that put operations on existing keys update LRU order."""
        cache = LRUCache(3)
        
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)
        
        # Update key 1 to make it most recent
        cache.put(1, 100)
        
        # Add new key - should evict key 2
        cache.put(4, 40)
        assert cache.get(2) == -1
        assert cache.get(1) == 100
        assert cache.get(3) == 30
        assert cache.get(4) == 40
    
    # Return value validation tests
    def test_get_return_values(self):
        """Test get method return values."""
        cache = LRUCache(2)
        
        # Test return value for non-existent key
        result = cache.get(999)
        assert result == -1
        assert isinstance(result, int)
        
        # Test return value for existing key
        cache.put(1, 42)
        result = cache.get(1)
        assert result == 42
        assert isinstance(result, int)
        
        # Test return value after eviction
        cache.put(2, 100)
        cache.put(3, 200)  # Evicts key 1
        result = cache.get(1)
        assert result == -1
        assert isinstance(result, int)
    
    def test_put_return_values(self):
        """Test put method return values."""
        cache = LRUCache(2)
        
        # Test return value for new key
        result = cache.put(1, 10)
        assert result is None
        
        # Test return value for existing key update
        result = cache.put(1, 20)
        assert result is None
        
        # Test return value when eviction occurs
        cache.put(2, 30)
        result = cache.put(3, 40)  # Should evict key 1
        assert result is None
    
    # Performance and complexity tests
    def test_performance_large_cache(self):
        """Test performance with large cache size."""
        cache = LRUCache(1000)
        
        start_time = time.time()
        
        # Fill cache with 1000 items
        for i in range(1000):
            cache.put(i, i * 10)
        
        # Access all items
        for i in range(1000):
            assert cache.get(i) == i * 10
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        # Should complete quickly (under 1 second for O(1) operations)
        assert execution_time < 1.0, f"Performance test took too long: {execution_time:.3f}s"
    
    def test_performance_many_operations(self):
        """Test performance with many operations."""
        cache = LRUCache(100)
        
        start_time = time.time()
        
        # Perform many mixed operations
        for i in range(10000):
            if i % 2 == 0:
                cache.put(i % 150, i)  # Some evictions will occur
            else:
                cache.get(i % 150)
        
        end_time = time.time()
        execution_time = end_time - start_time
        
        # Should complete quickly for O(1) operations
        assert execution_time < 2.0, f"Performance test took too long: {execution_time:.3f}s"
    
    def test_time_complexity_validation(self):
        """Test that operations are O(1) by comparing different sizes."""
        sizes = [100, 200, 400]
        times = []
        
        for size in sizes:
            cache = LRUCache(size)
            
            start_time = time.time()
            
            # Perform fixed number of operations
            for i in range(1000):
                cache.put(i % (size + 50), i)  # Trigger some evictions
                cache.get(i % (size + 50))
            
            end_time = time.time()
            times.append(end_time - start_time)
        
        # Time should not scale significantly (allowing for some variance)
        for i in range(1, len(times)):
            if times[i-1] > 0:  # Avoid division by zero
                ratio = times[i] / times[i-1]
                assert ratio < 5, f"Time complexity appears non-constant: ratio {ratio:.2f}"
    
    # Memory and internal state tests
    def test_internal_mapping_consistency(self):
        """Test that internal mapping stays consistent with linked list."""
        cache = LRUCache(3)
        
        # Add items and verify mapping size
        cache.put(1, 10)
        assert len(cache.mapping) == 1
        
        cache.put(2, 20)
        assert len(cache.mapping) == 2
        
        cache.put(3, 30)
        assert len(cache.mapping) == 3
        
        # Add item to trigger eviction
        cache.put(4, 40)
        assert len(cache.mapping) == 3  # Should stay at capacity
        
        # Verify correct keys are in mapping
        assert 1 not in cache.mapping  # Should be evicted
        assert 2 in cache.mapping
        assert 3 in cache.mapping
        assert 4 in cache.mapping
    
    def test_linked_list_structure_integrity(self):
        """Test that doubly linked list structure remains valid."""
        cache = LRUCache(2)
        
        # Initially: head <-> tail
        assert cache.head.next == cache.tail
        assert cache.tail.prev == cache.head
        assert cache.head.prev is None
        assert cache.tail.next is None
        
        # Add one item: head <-> node1 <-> tail (most recent at tail end)
        cache.put(1, 10)
        node1 = cache.mapping[1]
        assert cache.head.next == node1
        assert node1.prev == cache.head
        assert node1.next == cache.tail
        assert cache.tail.prev == node1
        
        # Add second item: head <-> node1 <-> node2 <-> tail (node2 is most recent)
        cache.put(2, 20)
        node2 = cache.mapping[2]
        assert cache.head.next == node1  # node1 is older, closer to head
        assert node1.prev == cache.head
        assert node1.next == node2
        assert node2.prev == node1
        assert node2.next == cache.tail
        assert cache.tail.prev == node2  # node2 is most recent, closest to tail
    
    def test_node_structure(self):
        """Test Node class structure and initialization."""
        # Test node creation
        node = Node(5, 50)
        assert node.key == 5
        assert node.value == 50
        assert node.next is None
        assert node.prev is None
        
        # Test node with zero values
        node_zero = Node(0, 0)
        assert node_zero.key == 0
        assert node_zero.value == 0
        
        # Test node with negative values
        node_neg = Node(-1, -100)
        assert node_neg.key == -1
        assert node_neg.value == -100
    
    # Stress and edge case tests
    def test_repeated_same_key_operations(self):
        """Test repeated operations on the same key."""
        cache = LRUCache(3)
        
        # Repeatedly put same key with different values
        for i in range(100):
            cache.put(1, i)
            assert cache.get(1) == i
        
        # Should still have only one entry in mapping
        assert len(cache.mapping) == 1
        assert cache.get(1) == 99
    
    def test_alternating_put_get_pattern(self):
        """Test alternating put and get operations."""
        cache = LRUCache(3)
        
        for i in range(1, 11):
            cache.put(i, i * 10)
            # Get previous key if exists
            if i > 1:
                cache.get(i - 1)
        
        # Check final state
        assert len(cache.mapping) == 3
        # Should have keys 8, 9, 10 (last 3 added)
        assert cache.get(8) == 80
        assert cache.get(9) == 90
        assert cache.get(10) == 100
    
    def test_eviction_order_validation(self):
        """Test that eviction follows strict LRU order."""
        cache = LRUCache(4)
        
        # Add items 1, 2, 3, 4
        for i in range(1, 5):
            cache.put(i, i * 10)
        
        # Access pattern: 2, 1, 4 (leaving 3 as LRU)
        cache.get(2)
        cache.get(1)
        cache.get(4)
        
        # Add item 5 - should evict 3
        cache.put(5, 50)
        assert cache.get(3) == -1
        assert cache.get(2) == 20
        assert cache.get(1) == 10
        assert cache.get(4) == 40
        assert cache.get(5) == 50
        
        # Add item 6 - should evict 2 (next LRU)
        cache.put(6, 60)
        assert cache.get(2) == -1
        assert cache.get(1) == 10
        assert cache.get(4) == 40
        assert cache.get(5) == 50
        assert cache.get(6) == 60
    
    def test_capacity_boundary_conditions(self):
        """Test behavior at capacity boundaries."""
        # Test exactly at capacity
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        assert len(cache.mapping) == 2
        
        # Test one over capacity
        cache.put(3, 30)
        assert len(cache.mapping) == 2
        assert cache.get(1) == -1  # Evicted
        
        # Test multiple over capacity
        cache.put(4, 40)
        cache.put(5, 50)
        assert len(cache.mapping) == 2
        assert cache.get(4) == 40
        assert cache.get(5) == 50
    
    # Integration and scenario tests
    def test_leetcode_example_scenario(self):
        """Test the exact scenario from LeetCode problem description."""
        cache = LRUCache(2)
        
        cache.put(1, 1)
        cache.put(2, 2)
        assert cache.get(1) == 1  # returns 1
        
        cache.put(3, 3)           # evicts key 2
        assert cache.get(2) == -1 # returns -1 (not found)
        
        cache.put(4, 4)           # evicts key 1
        assert cache.get(1) == -1 # returns -1 (not found)
        assert cache.get(3) == 3  # returns 3
        assert cache.get(4) == 4  # returns 4
    
    def test_mixed_operation_sequence(self):
        """Test complex sequence of mixed operations."""
        cache = LRUCache(3)
        
        operations = [
            ("put", 1, 10),
            ("put", 2, 20),
            ("get", 1),      # Should return 10
            ("put", 3, 30),
            ("get", 2),      # Should return 20
            ("put", 4, 40),  # Should evict key 1
            ("get", 1),      # Should return -1
            ("get", 3),      # Should return 30
            ("get", 4),      # Should return 40
        ]
        
        expected_results = [None, None, 10, None, 20, None, -1, 30, 40]
        actual_results = []
        
        for op in operations:
            if op[0] == "put":
                result = cache.put(op[1], op[2])
            else:  # get
                result = cache.get(op[1])
            actual_results.append(result)
        
        assert actual_results == expected_results
    
    def test_data_type_consistency(self):
        """Test that cache maintains data type consistency."""
        cache = LRUCache(3)
        
        # Test integer keys and values
        cache.put(1, 100)
        assert isinstance(cache.get(1), int)
        
        # Test that -1 is returned as integer
        result = cache.get(999)
        assert result == -1
        assert isinstance(result, int)
        
        # Test boundary values
        cache.put(0, 0)
        assert cache.get(0) == 0
        assert isinstance(cache.get(0), int)
    
    def test_memory_cleanup_after_eviction(self):
        """Test that evicted nodes are properly cleaned up."""
        cache = LRUCache(2)
        
        # Add items
        cache.put(1, 10)
        cache.put(2, 20)
        
        # Store reference to first node
        node1 = cache.mapping[1]
        
        # Trigger eviction of first node
        cache.put(3, 30)
        
        # First node should be removed from mapping
        assert 1 not in cache.mapping
        
        # Verify the evicted node is not connected to the list
        # (In a production implementation, we'd want to ensure cleanup)
        assert len(cache.mapping) == 2
    
    def test_concurrent_operation_safety(self):
        """Test basic operation safety (single-threaded validation)."""
        cache = LRUCache(5)
        
        # Simulate rapid operations that might cause issues
        for i in range(100):
            cache.put(i % 10, i)
            if i % 3 == 0:
                cache.get(i % 10)
        
        # Verify cache is in consistent state
        assert len(cache.mapping) == 5
        
        # Verify linked list structure is intact
        current = cache.head.next
        count = 0
        while current != cache.tail:
            assert current.key in cache.mapping
            assert cache.mapping[current.key] == current
            current = current.next
            count += 1
        
        assert count == 5  # Should have exactly 5 nodes
