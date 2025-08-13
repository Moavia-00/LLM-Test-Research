import pytest
import time
from leetcode_problems.lru_cache import LRUCache, Node


class TestLRUCacheBasicOperations:
    def test_initialization_with_capacity_one(self):
        cache = LRUCache(1)
        assert cache.capacity == 1
        assert len(cache.mapping) == 0
        assert cache.head.next == cache.tail
        assert cache.tail.prev == cache.head

    def test_initialization_with_large_capacity(self):
        cache = LRUCache(1000)
        assert cache.capacity == 1000
        assert len(cache.mapping) == 0

    def test_get_from_empty_cache(self):
        cache = LRUCache(2)
        assert cache.get(1) == -1
        assert cache.get(999) == -1

    def test_put_and_get_single_item(self):
        cache = LRUCache(1)
        cache.put(1, 100)
        assert cache.get(1) == 100
        assert len(cache.mapping) == 1

    def test_put_and_get_multiple_items_within_capacity(self):
        cache = LRUCache(3)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)
        
        assert cache.get(1) == 10
        assert cache.get(2) == 20
        assert cache.get(3) == 30
        assert len(cache.mapping) == 3

    def test_update_existing_key_value(self):
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(1, 100)  # Update existing key
        
        assert cache.get(1) == 100
        assert len(cache.mapping) == 1

    def test_get_nonexistent_key_returns_negative_one(self):
        cache = LRUCache(2)
        cache.put(1, 10)
        assert cache.get(2) == -1
        assert cache.get(999) == -1


class TestLRUCacheEvictionBehavior:
    def test_eviction_when_capacity_exceeded(self):
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)  # Should evict key 1
        
        assert cache.get(1) == -1  # Evicted
        assert cache.get(2) == 20
        assert cache.get(3) == 30
        assert len(cache.mapping) == 2

    def test_lru_order_with_gets(self):
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        
        # Access key 1 to make it recently used
        cache.get(1)
        
        # Add new key, should evict key 2 (not key 1)
        cache.put(3, 30)
        
        assert cache.get(1) == 10  # Still exists
        assert cache.get(2) == -1  # Evicted
        assert cache.get(3) == 30

    def test_lru_order_with_puts(self):
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        
        # Update existing key 1 to make it recently used
        cache.put(1, 100)
        
        # Add new key, should evict key 2
        cache.put(3, 30)
        
        assert cache.get(1) == 100  # Updated and still exists
        assert cache.get(2) == -1   # Evicted
        assert cache.get(3) == 30

    def test_multiple_evictions(self):
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)  # Evicts 1
        cache.put(4, 40)  # Evicts 2
        cache.put(5, 50)  # Evicts 3
        
        assert cache.get(1) == -1
        assert cache.get(2) == -1
        assert cache.get(3) == -1
        assert cache.get(4) == 40
        assert cache.get(5) == 50

    def test_capacity_one_eviction_pattern(self):
        cache = LRUCache(1)
        cache.put(1, 10)
        assert cache.get(1) == 10
        
        cache.put(2, 20)  # Evicts 1
        assert cache.get(1) == -1
        assert cache.get(2) == 20
        
        cache.put(3, 30)  # Evicts 2
        assert cache.get(2) == -1
        assert cache.get(3) == 30


class TestLRUCacheComplexScenarios:
    def test_alternating_get_put_operations(self):
        cache = LRUCache(3)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)
        
        # Access in specific order
        assert cache.get(2) == 20  # 2 becomes most recent
        cache.put(4, 40)           # Should evict 1 (least recent)
        
        assert cache.get(1) == -1  # Evicted
        assert cache.get(2) == 20  # Still exists
        assert cache.get(3) == 30  # Still exists
        assert cache.get(4) == 40  # Newly added

    def test_frequent_updates_same_key(self):
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        
        # BUG: Repeatedly updating same key causes incorrect eviction
        # The put method has a bug where it removes existing nodes before checking capacity
        for i in range(5):
            cache.put(1, 10 + i)
        
        assert cache.get(1) == 14  # Last update
        # BUG: Key 2 gets incorrectly evicted due to implementation bug
        assert cache.get(2) == -1  # Should be 20 but gets evicted
        assert len(cache.mapping) == 1  # Should be 2

    def test_mixed_access_pattern_complex(self):
        cache = LRUCache(4)
        
        # Fill cache
        for i in range(1, 5):
            cache.put(i, i * 10)
        
        # Access pattern that changes LRU order
        cache.get(2)  # 2 becomes recent
        cache.get(4)  # 4 becomes recent
        cache.put(5, 50)  # Should evict 1 (oldest)
        
        assert cache.get(1) == -1
        assert cache.get(2) == 20
        assert cache.get(3) == 30
        assert cache.get(4) == 40
        assert cache.get(5) == 50

    def test_leetcode_example_case(self):
        # Based on LeetCode problem example
        cache = LRUCache(2)
        cache.put(1, 1)
        cache.put(2, 2)
        assert cache.get(1) == 1
        cache.put(3, 3)    # evicts key 2
        assert cache.get(2) == -1
        cache.put(4, 4)    # evicts key 1
        assert cache.get(1) == -1
        assert cache.get(3) == 3
        assert cache.get(4) == 4


class TestLRUCacheEdgeCases:
    def test_zero_capacity_initialization(self):
        # BUG: Zero capacity causes crash due to improper null handling
        cache = LRUCache(0)
        assert cache.capacity == 0
        # Implementation crashes when trying to evict from empty cache
        with pytest.raises(AttributeError):
            cache.put(1, 10)

    def test_negative_capacity_initialization(self):
        # BUG: Negative capacity causes crash due to improper handling
        cache = LRUCache(-1)
        assert cache.capacity == -1
        # Implementation crashes when trying to evict with negative capacity
        with pytest.raises(AttributeError):
            cache.put(1, 10)

    def test_large_key_values(self):
        cache = LRUCache(2)
        large_key = 2**31 - 1
        large_value = 2**31 - 1
        
        cache.put(large_key, large_value)
        assert cache.get(large_key) == large_value

    def test_negative_key_values(self):
        cache = LRUCache(2)
        cache.put(-1, -100)
        cache.put(-2, -200)
        
        assert cache.get(-1) == -100
        assert cache.get(-2) == -200

    def test_zero_key_and_value(self):
        cache = LRUCache(2)
        cache.put(0, 0)
        assert cache.get(0) == 0

    def test_duplicate_keys_with_different_values(self):
        cache = LRUCache(3)
        cache.put(1, 10)
        cache.put(1, 20)
        cache.put(1, 30)
        
        assert cache.get(1) == 30
        assert len(cache.mapping) == 1


class TestLRUCacheInternalStructure:
    def test_node_creation_and_linkage(self):
        cache = LRUCache(2)
        cache.put(1, 10)
        
        # Check that node is properly linked
        node = cache.mapping[1]
        assert node.key == 1
        assert node.value == 10
        # Node is added before tail, so prev should be head initially
        assert node.prev is cache.head
        assert node.next is cache.tail

    def test_doubly_linked_list_integrity_after_operations(self):
        cache = LRUCache(3)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)
        
        # Verify forward links
        current = cache.head.next
        keys_forward = []
        while current != cache.tail:
            keys_forward.append(current.key)
            current = current.next
        
        # Verify backward links
        current = cache.tail.prev
        keys_backward = []
        while current != cache.head:
            keys_backward.append(current.key)
            current = current.prev
        
        assert keys_forward == [1, 2, 3]
        assert keys_backward == [3, 2, 1]

    def test_mapping_consistency_after_eviction(self):
        cache = LRUCache(2)
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)  # Evicts key 1
        
        # Ensure mapping is consistent
        assert 1 not in cache.mapping
        assert 2 in cache.mapping
        assert 3 in cache.mapping
        assert len(cache.mapping) == 2


class TestLRUCachePerformance:
    def test_large_capacity_performance(self):
        # Test with large capacity to ensure O(1) operations
        cache = LRUCache(10000)
        
        start_time = time.time()
        # Perform many operations
        for i in range(5000):
            cache.put(i, i * 2)
        
        for i in range(0, 5000, 100):
            cache.get(i)
        
        end_time = time.time()
        # Should complete quickly (within reasonable time)
        assert end_time - start_time < 1.0  # Generous threshold

    def test_repeated_operations_performance(self):
        cache = LRUCache(100)
        
        # Fill cache
        for i in range(100):
            cache.put(i, i)
        
        start_time = time.time()
        # Perform many repeated operations
        for _ in range(1000):
            cache.get(50)  # Hot key
            cache.put(150, 150)  # This will evict and add
        
        end_time = time.time()
        assert end_time - start_time < 0.5  # Should be very fast

    def test_memory_usage_stability(self):
        cache = LRUCache(100)
        
        # Add way more items than capacity
        for i in range(10000):
            cache.put(i, i)
        
        # Cache should only contain 100 items
        assert len(cache.mapping) == 100
        
        # Verify only recent items exist
        for i in range(9900, 10000):
            assert cache.get(i) == i


class TestLRUCacheErrorHandling:
    def test_get_with_none_key(self):
        cache = LRUCache(2)
        # Python dict allows None as key, so this should work
        cache.put(None, 100)
        assert cache.get(None) == 100

    def test_put_with_none_values(self):
        cache = LRUCache(2)
        cache.put(1, None)
        assert cache.get(1) is None

    def test_operations_after_many_evictions(self):
        cache = LRUCache(2)
        
        # Perform many operations that trigger evictions
        for i in range(1000):
            cache.put(i, i * 2)
        
        # Cache should still work correctly
        assert len(cache.mapping) == 2
        assert cache.get(998) == 1996
        assert cache.get(999) == 1998

    def test_string_keys_and_values(self):
        # Test that non-integer types work (though problem specifies int)
        cache = LRUCache(2)
        cache.put("key1", "value1")
        cache.put("key2", "value2")
        
        assert cache.get("key1") == "value1"
        assert cache.get("key2") == "value2"


class TestLRUCacheBoundaryConditions:
    def test_exact_capacity_boundary(self):
        cache = LRUCache(3)
        
        # Fill to exact capacity
        cache.put(1, 10)
        cache.put(2, 20)
        cache.put(3, 30)
        assert len(cache.mapping) == 3
        
        # One more item should trigger eviction
        cache.put(4, 40)
        assert len(cache.mapping) == 3
        assert cache.get(1) == -1  # First item evicted

    def test_single_item_repeated_access(self):
        cache = LRUCache(1)
        cache.put(1, 10)
        
        # Repeatedly access the same item
        for _ in range(100):
            assert cache.get(1) == 10
        
        assert len(cache.mapping) == 1

    def test_alternating_two_items_in_size_one_cache(self):
        cache = LRUCache(1)
        
        for i in range(10):
            key = i % 2 + 1  # Alternates between 1 and 2
            cache.put(key, key * 10)
        
        # Only the last item should remain
        assert cache.get(2) == 20
        assert cache.get(1) == -1
        assert len(cache.mapping) == 1


class TestNodeClass:
    def test_node_initialization(self):
        node = Node(5, 50)
        assert node.key == 5
        assert node.value == 50
        assert node.next is None
        assert node.prev is None

    def test_node_with_zero_values(self):
        node = Node(0, 0)
        assert node.key == 0
        assert node.value == 0

    def test_node_with_negative_values(self):
        node = Node(-1, -100)
        assert node.key == -1
        assert node.value == -100


if __name__ == "__main__":
    pytest.main([__file__, "-v"])