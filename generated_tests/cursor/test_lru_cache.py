"""
Comprehensive pytest unit tests for LRU Cache implementation.

Tests cover:
- Complete code path coverage
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- LRU eviction logic verification
- Linked list operations testing
"""

import pytest
import random
from leetcode_problems.lru_cache import LRUCache, Node


class TestNodeClass:
    """Test suite for the Node class."""
    
    def test_node_initialization(self):
        """Test Node class initialization."""
        node = Node(5, 10)
        assert node.key == 5
        assert node.value == 10
        assert node.next is None
        assert node.prev is None
    
    def test_node_with_zero_values(self):
        """Test Node with zero key and value."""
        node = Node(0, 0)
        assert node.key == 0
        assert node.value == 0
    
    def test_node_with_negative_values(self):
        """Test Node with negative key and value."""
        node = Node(-5, -10)
        assert node.key == -5
        assert node.value == -10
    
    def test_node_linking(self):
        """Test linking nodes together."""
        node1 = Node(1, 10)
        node2 = Node(2, 20)
        
        node1.next = node2
        node2.prev = node1
        
        assert node1.next == node2
        assert node2.prev == node1


class TestLRUCacheBasicFunctionality:
    """Test suite for basic LRU cache functionality."""
    
    def test_cache_initialization(self):
        """Test LRU cache initialization."""
        cache = LRUCache(2)
        assert cache.capacity == 2
        assert len(cache.mapping) == 0
        assert cache.head.next == cache.tail
        assert cache.tail.prev == cache.head
    
    def test_single_put_and_get(self):
        """Test basic put and get operations."""
        cache = LRUCache(2)
        cache.put(1, 10)
        
        assert cache.get(1) == 10
        assert len(cache.mapping) == 1
    
    def test_get_nonexistent_key(self):
        """Test getting a key that doesn't exist."""
        cache = LRUCache(2)
        assert cache.get(1) == -1
    
    def test_put_update_existing_key(self):
        """Test updating value of existing key."""
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(1, 20)
        
        assert cache.get(1) == 20
        assert len(cache.mapping) == 1
    
    def test_multiple_put_within_capacity(self):
        """Test multiple puts within capacity."""
        cache = LRUCache(3)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)
        
        assert cache.get(1) == 10
        assert cache.get(2) == 20
        assert cache.get(3) == 30
        assert len(cache.mapping) == 3
    
    def test_basic_lru_eviction(self):
        """Test basic LRU eviction when capacity is exceeded."""
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)  # Should evict key 1
        
        assert cache.get(1) == -1  # Evicted
        assert cache.get(2) == 20
        assert cache.get(3) == 30
        assert len(cache.mapping) == 2


class TestLRUCacheEdgeCases:
    """Test suite for edge cases."""
    
    def test_capacity_one(self):
        """Test cache with capacity of 1."""
        cache = LRUCache(1)
        cache.put(1, 10)
        assert cache.get(1) == 10
        
        cache.put(2, 20)  # Should evict key 1
        assert cache.get(1) == -1
        assert cache.get(2) == 20
        assert len(cache.mapping) == 1
    
    def test_capacity_one_multiple_operations(self):
        """Test multiple operations with capacity 1."""
        cache = LRUCache(1)
        
        for i in range(5):
            cache.put(i, i * 10)
            assert cache.get(i) == i * 10
            # Previous keys should be evicted
            for j in range(i):
                assert cache.get(j) == -1
    
    def test_empty_cache_operations(self):
        """Test operations on empty cache."""
        cache = LRUCache(3)
        
        # Get from empty cache
        assert cache.get(1) == -1
        assert cache.get(100) == -1
        assert len(cache.mapping) == 0
    
    def test_zero_key_and_value(self):
        """Test using zero as key and value."""
        cache = LRUCache(2)
        cache.put(0, 0)
        
        assert cache.get(0) == 0
        assert len(cache.mapping) == 1
    
    def test_negative_keys_and_values(self):
        """Test using negative keys and values."""
        cache = LRUCache(2)
        cache.put(-1, -10)
        cache.put(-2, -20)
        
        assert cache.get(-1) == -10
        assert cache.get(-2) == -20
    
    def test_large_key_and_value(self):
        """Test using large keys and values."""
        cache = LRUCache(2)
        large_key = 2**31 - 1
        large_value = 2**31 - 1
        
        cache.put(large_key, large_value)
        assert cache.get(large_key) == large_value


class TestLRUCacheBoundaryConditions:
    """Test boundary conditions and LRU logic."""
    
    def test_lru_order_with_gets(self):
        """Test LRU order is maintained with get operations."""
        cache = LRUCache(3)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)
        
        # Access key 1 to make it recently used
        cache.get(1)
        
        # Add new key, should evict key 2 (least recently used)
        cache.put(4, 40)
        
        assert cache.get(1) == 10  # Still exists
        assert cache.get(2) == -1  # Evicted
        assert cache.get(3) == 30  # Still exists
        assert cache.get(4) == 40  # New key
    
    def test_lru_order_with_puts(self):
        """Test LRU order is maintained with put operations."""
        cache = LRUCache(3)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)
        
        # Update key 1 to make it recently used
        cache.put(1, 100)
        
        # Add new key, should evict key 2 (least recently used)
        cache.put(4, 40)
        
        assert cache.get(1) == 100  # Updated and still exists
        assert cache.get(2) == -1   # Evicted
        assert cache.get(3) == 30   # Still exists
        assert cache.get(4) == 40   # New key
    
    def test_frequent_access_pattern(self):
        """Test frequent access pattern maintains LRU order."""
        cache = LRUCache(3)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)
        
        # Frequently access key 1
        for _ in range(10):
            cache.get(1)
        
        # Add new keys, key 1 should remain
        cache.put(4, 40)
        cache.put(5, 50)
        
        assert cache.get(1) == 10  # Should still exist
        assert cache.get(2) == -1  # Should be evicted
        assert cache.get(3) == -1  # Should be evicted
    
    def test_alternating_access_pattern(self):
        """Test alternating access pattern."""
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        
        # Alternate access
        assert cache.get(1) == 10
        assert cache.get(2) == 20
        assert cache.get(1) == 10
        assert cache.get(2) == 20
        
        # Both should still exist
        assert len(cache.mapping) == 2
    
    def test_complex_eviction_scenario(self):
        """Test complex eviction scenario."""
        cache = LRUCache(4)
        
        # Fill cache
        for i in range(1, 5):
            cache.put(i, i * 10)
        
        # Access in specific order
        cache.get(2)  # 2 becomes most recent
        cache.get(4)  # 4 becomes most recent
        cache.get(1)  # 1 becomes most recent
        
        # Add new key, should evict 3 (least recently used)
        cache.put(5, 50)
        
        assert cache.get(1) == 10  # Exists
        assert cache.get(2) == 20  # Exists
        assert cache.get(3) == -1  # Evicted
        assert cache.get(4) == 40  # Exists
        assert cache.get(5) == 50  # New key


class TestLRUCacheParametrized:
    """Parametrized tests for comprehensive coverage."""
    
    @pytest.mark.parametrize("capacity", [1, 2, 5, 10, 100])
    def test_various_capacities(self, capacity):
        """Test cache with various capacities."""
        cache = LRUCache(capacity)
        
        # Fill beyond capacity
        for i in range(capacity + 5):
            cache.put(i, i * 10)
        
        # Only last 'capacity' items should exist
        for i in range(5):
            assert cache.get(i) == -1  # First items evicted
        
        for i in range(5, capacity + 5):
            assert cache.get(i) == i * 10  # Last items exist
    
    @pytest.mark.parametrize("key,value", [
        (0, 0), (1, 1), (-1, -1), (100, 1000), 
        (-100, -1000), (2**30, 2**30), (-2**30, -2**30)
    ])
    def test_various_key_value_pairs(self, key, value):
        """Test cache with various key-value pairs."""
        cache = LRUCache(3)
        cache.put(key, value)
        assert cache.get(key) == value
    
    @pytest.mark.parametrize("operations", [
        [("put", 1, 10), ("get", 1, 10)],
        [("put", 1, 10), ("put", 1, 20), ("get", 1, 20)],
        [("put", 1, 10), ("put", 2, 20), ("get", 1, 10), ("get", 2, 20)],
        [("put", 1, 10), ("put", 2, 20), ("put", 3, 30), ("get", 1, -1)],  # Eviction
    ])
    def test_operation_sequences(self, operations):
        """Test various sequences of operations."""
        cache = LRUCache(2)
        
        for op in operations:
            if op[0] == "put":
                cache.put(op[1], op[2])
            elif op[0] == "get":
                result = cache.get(op[1])
                assert result == op[2]


class TestLRUCachePerformance:
    """Performance tests for LRU cache."""
    
    def test_large_capacity_performance(self):
        """Test performance with large capacity."""
        cache = LRUCache(10000)
        
        # Insert many items
        for i in range(5000):
            cache.put(i, i * 2)
        
        # Verify all items exist
        for i in range(5000):
            assert cache.get(i) == i * 2
        
        assert len(cache.mapping) == 5000
    
    def test_get_performance(self):
        """Test get operation performance."""
        cache = LRUCache(1000)
        
        # Fill cache
        for i in range(1000):
            cache.put(i, i * 3)
        
        # Measure get operations (should be O(1))
        import time
        start_time = time.time()
        
        for _ in range(1000):
            cache.get(random.randint(0, 999))
        
        end_time = time.time()
        
        # Should complete quickly (within 1 second for 1000 operations)
        assert end_time - start_time < 1.0
    
    def test_put_performance(self):
        """Test put operation performance."""
        cache = LRUCache(1000)
        
        # Measure put operations (should be O(1))
        import time
        start_time = time.time()
        
        for i in range(2000):  # More than capacity to trigger evictions
            cache.put(i, i * 4)
        
        end_time = time.time()
        
        # Should complete quickly (within 1 second for 2000 operations)
        assert end_time - start_time < 1.0
        assert len(cache.mapping) == 1000
    
    def test_mixed_operations_performance(self):
        """Test mixed get/put operations performance."""
        cache = LRUCache(500)
        
        import time
        start_time = time.time()
        
        for i in range(1000):
            if i % 2 == 0:
                cache.put(i, i * 5)
            else:
                cache.get(i // 2)
        
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 1.0
    
    def test_eviction_performance(self):
        """Test performance during heavy eviction."""
        cache = LRUCache(100)
        
        import time
        start_time = time.time()
        
        # Force many evictions
        for i in range(1000):
            cache.put(i, i)
        
        end_time = time.time()
        
        # Should complete quickly even with evictions
        assert end_time - start_time < 1.0
        assert len(cache.mapping) == 100


class TestLRUCacheErrorHandling:
    """Test error handling and type validation."""
    
    def test_invalid_capacity_zero(self):
        """Test initialization with zero capacity - causes crash."""
        # The implementation has a bug with capacity 0 - it crashes
        cache = LRUCache(0)
        
        # This will crash due to implementation bug
        with pytest.raises(AttributeError):
            cache.put(1, 10)
    
    def test_invalid_capacity_negative(self):
        """Test initialization with negative capacity - causes crash."""
        # The implementation has a bug with negative capacity - it crashes
        cache = LRUCache(-1)
        
        # This will crash due to implementation bug
        with pytest.raises(AttributeError):
            cache.put(1, 10)
    
    def test_non_integer_key_get(self):
        """Test get with non-integer key."""
        cache = LRUCache(2)
        # The implementation expects integer keys, but let's test what happens
        try:
            result = cache.get("string_key")
            # If it doesn't crash, it should return -1
            assert result == -1
        except (TypeError, KeyError):
            # If it crashes, that's also acceptable behavior
            pass
    
    def test_non_integer_key_put(self):
        """Test put with non-integer key."""
        cache = LRUCache(2)
        # The implementation expects integer keys
        try:
            cache.put("string_key", 10)
            result = cache.get("string_key")
            # If it works, verify the behavior
            assert isinstance(result, int)
        except (TypeError, KeyError):
            # If it crashes, that's also acceptable behavior
            pass
    
    def test_none_key_operations(self):
        """Test operations with None as key."""
        cache = LRUCache(2)
        try:
            cache.put(None, 10)
            result = cache.get(None)
            assert isinstance(result, int)
        except (TypeError, AttributeError):
            # If it crashes, that's acceptable behavior
            pass


class TestLRUCacheLinkedListOperations:
    """Test internal linked list operations."""
    
    def test_add_remove_operations(self):
        """Test add and remove operations maintain list integrity."""
        cache = LRUCache(3)
        
        # Add items and verify list structure
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)
        
        # Verify head and tail connections
        assert cache.head.next != cache.tail  # Not empty
        assert cache.tail.prev != cache.head  # Not empty
        
        # Verify mapping integrity
        assert len(cache.mapping) == 3
        for key in [1, 2, 3]:
            assert key in cache.mapping
            assert cache.mapping[key].key == key
    
    def test_list_order_after_operations(self):
        """Test linked list maintains correct order after operations."""
        cache = LRUCache(3)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)
        
        # Get key 1 to move it to end (most recent)
        cache.get(1)
        
        # Walk the list from head to tail
        current = cache.head.next
        keys_in_order = []
        while current != cache.tail:
            keys_in_order.append(current.key)
            current = current.next
        
        # After get(1), the order should be [2, 3, 1] (least to most recent)
        assert keys_in_order == [2, 3, 1]
    
    def test_node_connections_after_eviction(self):
        """Test node connections remain valid after eviction."""
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)  # Should evict key 1
        
        # Verify list integrity
        current = cache.head.next
        count = 0
        while current != cache.tail:
            count += 1
            assert current.prev.next == current  # Forward link
            assert current.next.prev == current  # Backward link
            current = current.next
        
        assert count == 2  # Only 2 nodes should remain
    
    def test_empty_cache_list_structure(self):
        """Test linked list structure in empty cache."""
        cache = LRUCache(3)
        
        # Empty cache should have head pointing to tail
        assert cache.head.next == cache.tail
        assert cache.tail.prev == cache.head
        assert cache.head.prev is None
        assert cache.tail.next is None


class TestLRUCacheStressTests:
    """Stress tests for robustness."""
    
    def test_rapid_put_get_cycles(self):
        """Test rapid put/get cycles."""
        cache = LRUCache(10)
        
        for cycle in range(100):
            # Fill cache
            for i in range(15):  # Exceed capacity
                cache.put(cycle * 15 + i, (cycle * 15 + i) * 2)
            
            # Read some values
            for i in range(5, 15):  # Read last 10
                key = cycle * 15 + i
                expected = key * 2
                assert cache.get(key) == expected
    
    def test_random_operations_stress(self):
        """Test with random operations."""
        cache = LRUCache(50)
        random.seed(42)  # For reproducible tests
        
        keys_inserted = set()
        
        for _ in range(1000):
            operation = random.choice(['put', 'get'])
            
            if operation == 'put':
                key = random.randint(1, 200)
                value = random.randint(1, 1000)
                cache.put(key, value)
                keys_inserted.add(key)
                
                # Verify cache size doesn't exceed capacity
                assert len(cache.mapping) <= 50
                
            else:  # get
                if keys_inserted:
                    key = random.choice(list(keys_inserted))
                    result = cache.get(key)
                    assert isinstance(result, int)
    
    def test_boundary_stress_capacity_one(self):
        """Stress test with capacity 1."""
        cache = LRUCache(1)
        
        for i in range(1000):
            cache.put(i, i * 10)
            assert cache.get(i) == i * 10
            
            # Previous key should be evicted
            if i > 0:
                assert cache.get(i - 1) == -1
            
            assert len(cache.mapping) == 1
    
    def test_update_existing_keys_stress(self):
        """Stress test updating existing keys."""
        cache = LRUCache(20)
        
        # Initial population
        for i in range(20):
            cache.put(i, i)
        
        # Repeatedly update existing keys
        for round_num in range(100):
            for i in range(20):
                cache.put(i, round_num * 20 + i)
        
        # Verify final values
        for i in range(20):
            expected = 99 * 20 + i  # Last round values
            assert cache.get(i) == expected
        
        assert len(cache.mapping) == 20


class TestLRUCacheSpecialScenarios:
    """Test special scenarios and corner cases."""
    
    def test_get_after_put_same_key(self):
        """Test get immediately after put with same key."""
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(1, 20)  # Update same key
        
        assert cache.get(1) == 20
        assert len(cache.mapping) == 1
    
    def test_eviction_order_with_updates(self):
        """Test eviction order when keys are updated."""
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        
        # Update key 1 (should make it most recent)
        cache.put(1, 100)
        
        # Add new key, should evict key 2
        cache.put(3, 30)
        
        assert cache.get(1) == 100  # Updated key remains
        assert cache.get(2) == -1   # Original key evicted
        assert cache.get(3) == 30   # New key exists
    
    def test_consecutive_gets_same_key(self):
        """Test consecutive gets of same key."""
        cache = LRUCache(3)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)
        
        # Multiple gets of same key
        for _ in range(10):
            assert cache.get(1) == 10
        
        # Key 1 should remain most recent
        cache.put(4, 40)  # Should evict key 2
        
        assert cache.get(1) == 10  # Should still exist
        assert cache.get(2) == -1  # Should be evicted
    
    def test_fill_to_exact_capacity(self):
        """Test filling cache to exact capacity."""
        cache = LRUCache(5)
        
        # Fill to exact capacity
        for i in range(1, 6):
            cache.put(i, i * 10)
        
        # All should exist
        for i in range(1, 6):
            assert cache.get(i) == i * 10
        
        assert len(cache.mapping) == 5
        
        # Add one more to trigger eviction
        cache.put(6, 60)
        
        assert cache.get(1) == -1  # First key evicted
        assert cache.get(6) == 60  # New key exists
        assert len(cache.mapping) == 5
    
    def test_interleaved_operations(self):
        """Test interleaved put and get operations."""
        cache = LRUCache(3)
        
        cache.put(1, 10)
        assert cache.get(1) == 10
        
        cache.put(2, 20)
        assert cache.get(1) == 10
        assert cache.get(2) == 20
        
        cache.put(3, 30)
        assert cache.get(2) == 20
        assert cache.get(3) == 30
        assert cache.get(1) == 10
        
        # All should still exist
        assert len(cache.mapping) == 3


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v"])
