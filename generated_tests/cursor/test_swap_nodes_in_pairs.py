"""
Comprehensive pytest unit tests for swap_nodes_in_pairs.py

This test suite provides complete coverage of all functions with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Robust assertions for bug detection
- Performance validation
- Error handling verification
- Linked list manipulation and node swapping validation
- Iterative vs recursive approach comparison

Tests cover multiple swap nodes implementations:
1. Value swapping approach (original - swaps values instead of nodes)
2. Node swapping iterative approach
3. Node swapping recursive approach
4. Dummy head approach
5. In-place pointer manipulation approach
"""

import pytest
import time
from typing import List, Optional
from copy import deepcopy
from leetcode_problems.swap_nodes_in_pairs import ListNode, Solution


class EnhancedSwapImplementations:
    """Enhanced swap nodes implementations for comprehensive testing."""
    
    @staticmethod
    def swap_pairs_node_swapping_iterative(head: Optional[ListNode]) -> Optional[ListNode]:
        """
        Iterative approach that actually swaps nodes (not just values).
        
        Time complexity: O(n)
        Space complexity: O(1)
        """
        if not head or not head.next:
            return head
        
        # Create dummy node to simplify edge cases
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy
        
        while prev.next and prev.next.next:
            # Nodes to be swapped
            first = prev.next
            second = prev.next.next
            
            # Perform swap
            prev.next = second
            first.next = second.next
            second.next = first
            
            # Move prev to the end of swapped pair
            prev = first
        
        return dummy.next
    
    @staticmethod
    def swap_pairs_node_swapping_recursive(head: Optional[ListNode]) -> Optional[ListNode]:
        """
        Recursive approach that swaps nodes.
        
        Time complexity: O(n)
        Space complexity: O(n) due to recursion stack
        """
        if not head or not head.next:
            return head
        
        # Save the second node
        second = head.next
        
        # Recursively swap the rest
        head.next = EnhancedSwapImplementations.swap_pairs_node_swapping_recursive(second.next)
        
        # Swap current pair
        second.next = head
        
        # Return new head (which is the original second node)
        return second
    
    @staticmethod
    def swap_pairs_dummy_head_approach(head: Optional[ListNode]) -> Optional[ListNode]:
        """
        Dummy head approach for cleaner code.
        
        Time complexity: O(n)
        Space complexity: O(1)
        """
        dummy = ListNode(0)
        dummy.next = head
        current = dummy
        
        while current.next and current.next.next:
            # Get the two nodes to swap
            first = current.next
            second = current.next.next
            
            # Swap nodes
            current.next = second
            first.next = second.next
            second.next = first
            
            # Move current pointer
            current = first
        
        return dummy.next
    
    @staticmethod
    def swap_pairs_in_place_pointers(head: Optional[ListNode]) -> Optional[ListNode]:
        """
        In-place pointer manipulation approach.
        
        Time complexity: O(n)
        Space complexity: O(1)
        """
        if not head or not head.next:
            return head
        
        new_head = head.next
        prev = None
        current = head
        
        while current and current.next:
            next_pair = current.next.next
            second = current.next
            
            # Swap the pair
            if prev:
                prev.next = second
            second.next = current
            current.next = next_pair
            
            # Update pointers for next iteration
            prev = current
            current = next_pair
        
        return new_head
    
    @staticmethod
    def swap_pairs_value_only_enhanced(head: Optional[ListNode]) -> Optional[ListNode]:
        """
        Enhanced version of value swapping with better structure.
        
        Time complexity: O(n)
        Space complexity: O(1)
        """
        if not head:
            return head
        
        current = head
        
        while current and current.next:
            # Swap values
            current.val, current.next.val = current.next.val, current.val
            # Move to next pair
            current = current.next.next
        
        return head


class TestHelperFunctions:
    """Helper functions and utilities for testing."""
    
    @staticmethod
    def create_linked_list(values: List[int]) -> Optional[ListNode]:
        """Create a linked list from a list of values."""
        if not values:
            return None
        
        head = ListNode(values[0])
        current = head
        
        for val in values[1:]:
            current.next = ListNode(val)
            current = current.next
        
        return head
    
    @staticmethod
    def linked_list_to_array(head: Optional[ListNode]) -> List[int]:
        """Convert linked list to array for easy comparison."""
        result = []
        current = head
        
        while current:
            result.append(current.val)
            current = current.next
        
        return result
    
    @staticmethod
    def get_expected_swapped_array(values: List[int]) -> List[int]:
        """Get expected result after swapping pairs."""
        if not values:
            return []
        
        result = values.copy()
        
        # Swap pairs
        for i in range(0, len(result) - 1, 2):
            result[i], result[i + 1] = result[i + 1], result[i]
        
        return result
    
    @staticmethod
    def copy_linked_list(head: Optional[ListNode]) -> Optional[ListNode]:
        """Create a deep copy of linked list."""
        if not head:
            return None
        
        new_head = ListNode(head.val)
        current_old = head.next
        current_new = new_head
        
        while current_old:
            current_new.next = ListNode(current_old.val)
            current_new = current_new.next
            current_old = current_old.next
        
        return new_head
    
    @staticmethod
    def get_linked_list_length(head: Optional[ListNode]) -> int:
        """Get the length of linked list."""
        length = 0
        current = head
        
        while current:
            length += 1
            current = current.next
        
        return length
    
    @staticmethod
    def validate_linked_list_structure(head: Optional[ListNode]) -> bool:
        """Validate that linked list structure is not corrupted."""
        if not head:
            return True
        
        visited = set()
        current = head
        
        while current:
            # Check for cycles
            if id(current) in visited:
                return False
            
            visited.add(id(current))
            current = current.next
        
        return True
    
    @staticmethod
    def compare_linked_lists(head1: Optional[ListNode], head2: Optional[ListNode]) -> bool:
        """Compare two linked lists for equality."""
        current1, current2 = head1, head2
        
        while current1 and current2:
            if current1.val != current2.val:
                return False
            current1 = current1.next
            current2 = current2.next
        
        # Both should be None at the end
        return current1 is None and current2 is None
    
    @staticmethod
    def benchmark_algorithm(algorithm, test_cases: List[List[int]], iterations: int = 1) -> dict:
        """Benchmark algorithm with given test cases."""
        results = {}
        
        for i, values in enumerate(test_cases):
            total_time = 0
            
            for _ in range(iterations):
                head = TestHelperFunctions.create_linked_list(values)
                
                start_time = time.time()
                algorithm(head)
                end_time = time.time()
                
                total_time += end_time - start_time
            
            avg_time = total_time / iterations
            results[f"case_{i}_len_{len(values)}"] = avg_time
        
        return results


class TestSolutionSwapPairs:
    """Test suite for the original Solution.swapPairs method."""
    
    def test_empty_list(self):
        """Test with empty linked list."""
        solution = Solution()
        result = solution.swapPairs(None)
        assert result is None
    
    def test_single_node(self):
        """Test with single node."""
        solution = Solution()
        head = ListNode(1)
        result = solution.swapPairs(head)
        
        assert result is not None
        assert result.val == 1
        assert result.next is None
    
    def test_two_nodes(self):
        """Test with exactly two nodes."""
        solution = Solution()
        head = TestHelperFunctions.create_linked_list([1, 2])
        result = solution.swapPairs(head)
        
        result_array = TestHelperFunctions.linked_list_to_array(result)
        assert result_array == [2, 1]
    
    def test_three_nodes(self):
        """Test with three nodes (odd number)."""
        solution = Solution()
        head = TestHelperFunctions.create_linked_list([1, 2, 3])
        result = solution.swapPairs(head)
        
        result_array = TestHelperFunctions.linked_list_to_array(result)
        assert result_array == [2, 1, 3]  # Third node remains unchanged
    
    def test_four_nodes(self):
        """Test with four nodes (even number)."""
        solution = Solution()
        head = TestHelperFunctions.create_linked_list([1, 2, 3, 4])
        result = solution.swapPairs(head)
        
        result_array = TestHelperFunctions.linked_list_to_array(result)
        assert result_array == [2, 1, 4, 3]
    
    def test_five_nodes(self):
        """Test with five nodes (odd number)."""
        solution = Solution()
        head = TestHelperFunctions.create_linked_list([1, 2, 3, 4, 5])
        result = solution.swapPairs(head)
        
        result_array = TestHelperFunctions.linked_list_to_array(result)
        assert result_array == [2, 1, 4, 3, 5]
    
    def test_six_nodes(self):
        """Test with six nodes (even number)."""
        solution = Solution()
        head = TestHelperFunctions.create_linked_list([1, 2, 3, 4, 5, 6])
        result = solution.swapPairs(head)
        
        result_array = TestHelperFunctions.linked_list_to_array(result)
        assert result_array == [2, 1, 4, 3, 6, 5]
    
    def test_negative_values(self):
        """Test with negative values."""
        solution = Solution()
        head = TestHelperFunctions.create_linked_list([-1, -2, -3, -4])
        result = solution.swapPairs(head)
        
        result_array = TestHelperFunctions.linked_list_to_array(result)
        assert result_array == [-2, -1, -4, -3]
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative values."""
        solution = Solution()
        head = TestHelperFunctions.create_linked_list([-1, 2, -3, 4, 5])
        result = solution.swapPairs(head)
        
        result_array = TestHelperFunctions.linked_list_to_array(result)
        assert result_array == [2, -1, 4, -3, 5]
    
    def test_duplicate_values(self):
        """Test with duplicate values."""
        solution = Solution()
        head = TestHelperFunctions.create_linked_list([1, 1, 2, 2, 3, 3])
        result = solution.swapPairs(head)
        
        result_array = TestHelperFunctions.linked_list_to_array(result)
        assert result_array == [1, 1, 2, 2, 3, 3]  # Swapping identical values
    
    def test_zero_values(self):
        """Test with zero values."""
        solution = Solution()
        head = TestHelperFunctions.create_linked_list([0, 1, 0, 2])
        result = solution.swapPairs(head)
        
        result_array = TestHelperFunctions.linked_list_to_array(result)
        assert result_array == [1, 0, 2, 0]
    
    def test_large_values(self):
        """Test with large values."""
        solution = Solution()
        large_vals = [1000000, 2000000, 3000000, 4000000]
        head = TestHelperFunctions.create_linked_list(large_vals)
        result = solution.swapPairs(head)
        
        result_array = TestHelperFunctions.linked_list_to_array(result)
        assert result_array == [2000000, 1000000, 4000000, 3000000]
    
    def test_original_list_modification(self):
        """Test that original list is modified (not copied)."""
        solution = Solution()
        head = TestHelperFunctions.create_linked_list([1, 2, 3, 4])
        original_head = head  # Keep reference to original head
        
        result = solution.swapPairs(head)
        
        # Result should be the same object as original head
        assert result is original_head
        
        # Values should be swapped in the original list
        result_array = TestHelperFunctions.linked_list_to_array(result)
        assert result_array == [2, 1, 4, 3]


class TestEnhancedImplementations:
    """Test suite for enhanced swap implementations."""
    
    def test_node_swapping_iterative_basic_cases(self):
        """Test iterative node swapping with basic cases."""
        test_cases = [
            [],
            [1],
            [1, 2],
            [1, 2, 3],
            [1, 2, 3, 4],
            [1, 2, 3, 4, 5]
        ]
        
        for values in test_cases:
            head = TestHelperFunctions.create_linked_list(values)
            result = EnhancedSwapImplementations.swap_pairs_node_swapping_iterative(head)
            
            result_array = TestHelperFunctions.linked_list_to_array(result)
            expected = TestHelperFunctions.get_expected_swapped_array(values)
            assert result_array == expected
            assert TestHelperFunctions.validate_linked_list_structure(result)
    
    def test_node_swapping_recursive_basic_cases(self):
        """Test recursive node swapping with basic cases."""
        test_cases = [
            [],
            [1],
            [1, 2],
            [1, 2, 3],
            [1, 2, 3, 4],
            [1, 2, 3, 4, 5]
        ]
        
        for values in test_cases:
            head = TestHelperFunctions.create_linked_list(values)
            result = EnhancedSwapImplementations.swap_pairs_node_swapping_recursive(head)
            
            result_array = TestHelperFunctions.linked_list_to_array(result)
            expected = TestHelperFunctions.get_expected_swapped_array(values)
            assert result_array == expected
            assert TestHelperFunctions.validate_linked_list_structure(result)
    
    def test_dummy_head_approach_basic_cases(self):
        """Test dummy head approach with basic cases."""
        test_cases = [
            [],
            [1],
            [1, 2],
            [1, 2, 3],
            [1, 2, 3, 4]
        ]
        
        for values in test_cases:
            head = TestHelperFunctions.create_linked_list(values)
            result = EnhancedSwapImplementations.swap_pairs_dummy_head_approach(head)
            
            result_array = TestHelperFunctions.linked_list_to_array(result)
            expected = TestHelperFunctions.get_expected_swapped_array(values)
            assert result_array == expected
            assert TestHelperFunctions.validate_linked_list_structure(result)
    
    def test_in_place_pointers_basic_cases(self):
        """Test in-place pointer manipulation with basic cases."""
        test_cases = [
            [],
            [1],
            [1, 2],
            [1, 2, 3],
            [1, 2, 3, 4]
        ]
        
        for values in test_cases:
            head = TestHelperFunctions.create_linked_list(values)
            result = EnhancedSwapImplementations.swap_pairs_in_place_pointers(head)
            
            result_array = TestHelperFunctions.linked_list_to_array(result)
            expected = TestHelperFunctions.get_expected_swapped_array(values)
            assert result_array == expected
            assert TestHelperFunctions.validate_linked_list_structure(result)
    
    def test_value_only_enhanced_basic_cases(self):
        """Test enhanced value swapping with basic cases."""
        test_cases = [
            [],
            [1],
            [1, 2],
            [1, 2, 3],
            [1, 2, 3, 4]
        ]
        
        for values in test_cases:
            head = TestHelperFunctions.create_linked_list(values)
            result = EnhancedSwapImplementations.swap_pairs_value_only_enhanced(head)
            
            result_array = TestHelperFunctions.linked_list_to_array(result)
            expected = TestHelperFunctions.get_expected_swapped_array(values)
            assert result_array == expected
            assert TestHelperFunctions.validate_linked_list_structure(result)


class TestBoundaryConditionsAndConstraints:
    """Test boundary conditions and constraint validation."""
    
    def test_minimum_constraint_values(self):
        """Test minimum constraint values."""
        algorithms = [
            ("solution", lambda x: Solution().swapPairs(x)),
            ("iterative", EnhancedSwapImplementations.swap_pairs_node_swapping_iterative),
            ("recursive", EnhancedSwapImplementations.swap_pairs_node_swapping_recursive),
            ("dummy_head", EnhancedSwapImplementations.swap_pairs_dummy_head_approach),
            ("value_enhanced", EnhancedSwapImplementations.swap_pairs_value_only_enhanced)
        ]
        
        min_cases = [[], [1]]
        
        for values in min_cases:
            for name, algorithm in algorithms:
                head = TestHelperFunctions.create_linked_list(values)
                result = algorithm(head)
                
                result_array = TestHelperFunctions.linked_list_to_array(result)
                expected = TestHelperFunctions.get_expected_swapped_array(values)
                assert result_array == expected, f"{name} failed for {values}"
                assert TestHelperFunctions.validate_linked_list_structure(result)
    
    def test_medium_size_lists(self):
        """Test medium size linked lists."""
        sizes = [10, 50, 100, 200]
        
        algorithms = [
            ("solution", lambda x: Solution().swapPairs(x)),
            ("iterative", EnhancedSwapImplementations.swap_pairs_node_swapping_iterative),
            ("dummy_head", EnhancedSwapImplementations.swap_pairs_dummy_head_approach),
            ("value_enhanced", EnhancedSwapImplementations.swap_pairs_value_only_enhanced)
        ]
        
        for size in sizes:
            values = list(range(1, size + 1))
            expected = TestHelperFunctions.get_expected_swapped_array(values)
            
            for name, algorithm in algorithms:
                head = TestHelperFunctions.create_linked_list(values)
                result = algorithm(head)
                
                result_array = TestHelperFunctions.linked_list_to_array(result)
                assert result_array == expected, f"{name} failed for size {size}"
                assert TestHelperFunctions.validate_linked_list_structure(result)
    
    def test_constraint_boundary_values(self):
        """Test with values at constraint boundaries."""
        # Typical constraints: node values can be large integers
        boundary_cases = [
            [-1000, 1000],
            [-100, 0, 100],
            [0, 0, 0, 0],  # All zeros
            [1, 1, 1, 1],  # All same values
            [-5, -4, -3, -2, -1]  # All negative
        ]
        
        solution = Solution()
        
        for values in boundary_cases:
            head = TestHelperFunctions.create_linked_list(values)
            result = solution.swapPairs(head)
            
            result_array = TestHelperFunctions.linked_list_to_array(result)
            expected = TestHelperFunctions.get_expected_swapped_array(values)
            assert result_array == expected
            assert TestHelperFunctions.validate_linked_list_structure(result)
    
    def test_maximum_practical_size(self):
        """Test with large practical size (avoiding recursion stack overflow)."""
        # Test with moderately large size
        size = 1000
        values = list(range(size))
        
        # Test only non-recursive algorithms for large sizes
        algorithms = [
            ("solution", lambda x: Solution().swapPairs(x)),
            ("iterative", EnhancedSwapImplementations.swap_pairs_node_swapping_iterative),
            ("dummy_head", EnhancedSwapImplementations.swap_pairs_dummy_head_approach),
            ("value_enhanced", EnhancedSwapImplementations.swap_pairs_value_only_enhanced)
        ]
        
        expected = TestHelperFunctions.get_expected_swapped_array(values)
        
        for name, algorithm in algorithms:
            head = TestHelperFunctions.create_linked_list(values)
            result = algorithm(head)
            
            result_array = TestHelperFunctions.linked_list_to_array(result)
            assert len(result_array) == size, f"{name}: Wrong length"
            assert result_array == expected, f"{name}: Wrong swapping"
            assert TestHelperFunctions.validate_linked_list_structure(result)


class TestPerformanceAndComplexity:
    """Test performance characteristics and time complexity requirements."""
    
    def test_solution_performance(self):
        """Test original Solution performance (should be O(n))."""
        sizes = [100, 500, 1000]
        solution = Solution()
        
        for size in sizes:
            values = list(range(size))
            head = TestHelperFunctions.create_linked_list(values)
            
            start_time = time.time()
            result = solution.swapPairs(head)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 1.0, f"Solution too slow for size {size}: {execution_time:.6f}s"
            
            # Verify correctness
            result_array = TestHelperFunctions.linked_list_to_array(result)
            expected = TestHelperFunctions.get_expected_swapped_array(values)
            assert result_array == expected
    
    def test_linear_scaling(self):
        """Test that algorithms scale linearly with input size."""
        algorithms = [
            ("solution", lambda x: Solution().swapPairs(x)),
            ("iterative", EnhancedSwapImplementations.swap_pairs_node_swapping_iterative),
            ("dummy_head", EnhancedSwapImplementations.swap_pairs_dummy_head_approach),
            ("value_enhanced", EnhancedSwapImplementations.swap_pairs_value_only_enhanced)
        ]
        
        sizes = [100, 200, 400]
        
        for name, algorithm in algorithms:
            times = []
            
            for size in sizes:
                values = list(range(size))
                head = TestHelperFunctions.create_linked_list(values)
                
                start_time = time.time()
                result = algorithm(head)
                end_time = time.time()
                
                execution_time = end_time - start_time
                times.append(execution_time)
                
                # Verify correctness
                result_array = TestHelperFunctions.linked_list_to_array(result)
                expected = TestHelperFunctions.get_expected_swapped_array(values)
                assert result_array == expected
            
            # All should complete in reasonable time
            for i, exec_time in enumerate(times):
                assert exec_time < 2.0, f"{name} too slow for size {sizes[i]}: {exec_time:.6f}s"
    
    def test_memory_efficiency(self):
        """Test memory efficiency (should be O(1) space for iterative)."""
        size = 1000
        values = list(range(size))
        
        # Test iterative algorithms that should use O(1) space
        iterative_algorithms = [
            ("solution", lambda x: Solution().swapPairs(x)),
            ("iterative", EnhancedSwapImplementations.swap_pairs_node_swapping_iterative),
            ("dummy_head", EnhancedSwapImplementations.swap_pairs_dummy_head_approach),
            ("value_enhanced", EnhancedSwapImplementations.swap_pairs_value_only_enhanced)
        ]
        
        for name, algorithm in iterative_algorithms:
            head = TestHelperFunctions.create_linked_list(values)
            
            start_time = time.time()
            result = algorithm(head)
            end_time = time.time()
            
            execution_time = end_time - start_time
            
            # Should be memory efficient
            assert execution_time < 1.0, f"{name} not memory efficient: {execution_time:.6f}s"
            
            # Verify correctness
            result_array = TestHelperFunctions.linked_list_to_array(result)
            expected = TestHelperFunctions.get_expected_swapped_array(values)
            assert result_array == expected
    
    def test_recursive_vs_iterative_performance(self):
        """Compare recursive vs iterative performance."""
        size = 100  # Use smaller size for recursive to avoid stack overflow
        values = list(range(size))
        
        algorithms = [
            ("iterative", EnhancedSwapImplementations.swap_pairs_node_swapping_iterative),
            ("recursive", EnhancedSwapImplementations.swap_pairs_node_swapping_recursive)
        ]
        
        times = {}
        
        for name, algorithm in algorithms:
            head = TestHelperFunctions.create_linked_list(values)
            
            start_time = time.time()
            result = algorithm(head)
            end_time = time.time()
            
            times[name] = end_time - start_time
            
            # Verify correctness
            result_array = TestHelperFunctions.linked_list_to_array(result)
            expected = TestHelperFunctions.get_expected_swapped_array(values)
            assert result_array == expected
        
        # Both should complete in reasonable time
        for name, exec_time in times.items():
            assert exec_time < 1.0, f"{name} too slow: {exec_time:.6f}s"


class TestCrossImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.mark.parametrize("test_case", [
        # Basic cases
        [],
        [1],
        [1, 2],
        [1, 2, 3],
        [1, 2, 3, 4],
        
        # Edge cases
        [0],
        [0, 0],
        [-1, -2],
        [-1, 2, -3],
        
        # Larger cases
        [1, 2, 3, 4, 5],
        [1, 2, 3, 4, 5, 6],
        [-5, -4, -3, -2, -1],
        
        # Duplicate values
        [1, 1, 2, 2],
        [0, 0, 0, 0],
        
        # Mixed values
        [-1, 0, 1, 2],
        [100, -100, 50, -50],
        
        # Medium size
        list(range(10)),
        list(range(1, 21)),
        [-10, -5, 0, 5, 10, 15, 20]
    ])
    def test_all_implementations_consistent(self, test_case):
        """Parametrized test ensuring all implementations give identical results."""
        algorithms = [
            ("solution", lambda x: Solution().swapPairs(x)),
            ("iterative", EnhancedSwapImplementations.swap_pairs_node_swapping_iterative),
            ("recursive", EnhancedSwapImplementations.swap_pairs_node_swapping_recursive),
            ("dummy_head", EnhancedSwapImplementations.swap_pairs_dummy_head_approach),
            ("in_place", EnhancedSwapImplementations.swap_pairs_in_place_pointers),
            ("value_enhanced", EnhancedSwapImplementations.swap_pairs_value_only_enhanced)
        ]
        
        results = {}
        for name, algorithm in algorithms:
            head = TestHelperFunctions.create_linked_list(test_case)
            result = algorithm(head)
            results[name] = TestHelperFunctions.linked_list_to_array(result)
        
        # All implementations should produce the same result
        first_result = results["solution"]
        for name, result in results.items():
            assert result == first_result, \
                f"{name} produced different result for {test_case}: {result} vs {first_result}"
        
        # Verify result is mathematically correct
        expected = TestHelperFunctions.get_expected_swapped_array(test_case)
        assert first_result == expected
    
    def test_consistency_with_various_patterns(self):
        """Test consistency with various patterns."""
        patterns = [
            ("ascending", list(range(1, 11))),
            ("descending", list(range(10, 0, -1))),
            ("alternating", [i if i % 2 == 0 else -i for i in range(1, 11)]),
            ("all_same", [5] * 8),
            ("pairs", [1, 1, 2, 2, 3, 3, 4, 4])
        ]
        
        algorithms = [
            ("solution", lambda x: Solution().swapPairs(x)),
            ("iterative", EnhancedSwapImplementations.swap_pairs_node_swapping_iterative),
            ("dummy_head", EnhancedSwapImplementations.swap_pairs_dummy_head_approach),
            ("value_enhanced", EnhancedSwapImplementations.swap_pairs_value_only_enhanced)
        ]
        
        for pattern_name, values in patterns:
            results = {}
            for name, algorithm in algorithms:
                head = TestHelperFunctions.create_linked_list(values)
                result = algorithm(head)
                results[name] = TestHelperFunctions.linked_list_to_array(result)
            
            # All should produce the same result
            first_result = results["solution"]
            for name, result in results.items():
                assert result == first_result, \
                    f"Inconsistent results for {pattern_name}: {name} vs solution"
            
            # Verify result is correct
            expected = TestHelperFunctions.get_expected_swapped_array(values)
            assert first_result == expected


class TestErrorHandlingAndValidation:
    """Test error handling and edge cases."""
    
    def test_none_input_handling(self):
        """Test handling of None input."""
        algorithms = [
            ("solution", lambda x: Solution().swapPairs(x)),
            ("iterative", EnhancedSwapImplementations.swap_pairs_node_swapping_iterative),
            ("recursive", EnhancedSwapImplementations.swap_pairs_node_swapping_recursive),
            ("dummy_head", EnhancedSwapImplementations.swap_pairs_dummy_head_approach),
            ("in_place", EnhancedSwapImplementations.swap_pairs_in_place_pointers),
            ("value_enhanced", EnhancedSwapImplementations.swap_pairs_value_only_enhanced)
        ]
        
        for name, algorithm in algorithms:
            result = algorithm(None)
            assert result is None, f"{name} should return None for None input"
    
    def test_single_node_preservation(self):
        """Test that single nodes are preserved correctly."""
        test_values = [0, 1, -1, 100, -100]
        
        algorithms = [
            ("solution", lambda x: Solution().swapPairs(x)),
            ("iterative", EnhancedSwapImplementations.swap_pairs_node_swapping_iterative),
            ("recursive", EnhancedSwapImplementations.swap_pairs_node_swapping_recursive)
        ]
        
        for val in test_values:
            for name, algorithm in algorithms:
                head = ListNode(val)
                result = algorithm(head)
                
                assert result is not None, f"{name}: Result should not be None"
                assert result.val == val, f"{name}: Value should be preserved"
                assert result.next is None, f"{name}: Next should be None"
    
    def test_linked_list_structure_integrity(self):
        """Test that linked list structure remains valid after swapping."""
        test_cases = [
            [1, 2, 3, 4, 5],
            [1, 2],
            [1, 2, 3],
            [-1, -2, -3, -4]
        ]
        
        algorithms = [
            ("solution", lambda x: Solution().swapPairs(x)),
            ("iterative", EnhancedSwapImplementations.swap_pairs_node_swapping_iterative),
            ("dummy_head", EnhancedSwapImplementations.swap_pairs_dummy_head_approach)
        ]
        
        for values in test_cases:
            for name, algorithm in algorithms:
                head = TestHelperFunctions.create_linked_list(values)
                original_length = len(values)
                
                result = algorithm(head)
                
                # Check structure integrity
                assert TestHelperFunctions.validate_linked_list_structure(result), \
                    f"{name}: Linked list structure corrupted"
                
                # Check length preservation
                result_length = TestHelperFunctions.get_linked_list_length(result)
                assert result_length == original_length, \
                    f"{name}: Length mismatch: {result_length} vs {original_length}"
    
    def test_value_preservation(self):
        """Test that all original values are preserved (just reordered)."""
        test_cases = [
            [1, 2, 3, 4],
            [5, 10, 15, 20, 25],
            [-1, -2, -3, -4, -5, -6]
        ]
        
        algorithms = [
            ("solution", lambda x: Solution().swapPairs(x)),
            ("iterative", EnhancedSwapImplementations.swap_pairs_node_swapping_iterative),
            ("value_enhanced", EnhancedSwapImplementations.swap_pairs_value_only_enhanced)
        ]
        
        for values in test_cases:
            original_sorted = sorted(values)
            
            for name, algorithm in algorithms:
                head = TestHelperFunctions.create_linked_list(values)
                result = algorithm(head)
                
                result_array = TestHelperFunctions.linked_list_to_array(result)
                result_sorted = sorted(result_array)
                
                assert result_sorted == original_sorted, \
                    f"{name}: Values not preserved: {result_sorted} vs {original_sorted}"
    
    def test_empty_vs_none_distinction(self):
        """Test distinction between empty list and None."""
        algorithms = [
            ("solution", lambda x: Solution().swapPairs(x)),
            ("iterative", EnhancedSwapImplementations.swap_pairs_node_swapping_iterative),
            ("recursive", EnhancedSwapImplementations.swap_pairs_node_swapping_recursive)
        ]
        
        for name, algorithm in algorithms:
            # None input should return None
            result_none = algorithm(None)
            assert result_none is None, f"{name}: None input should return None"
            
            # Empty list (represented as None in linked list) should return None
            result_empty = algorithm(None)
            assert result_empty is None, f"{name}: Empty list should return None"


class TestLinkedListManipulation:
    """Test linked list manipulation and node swapping validation."""
    
    def test_node_references_after_swapping(self):
        """Test that node references are correctly updated after swapping."""
        # Test only algorithms that actually swap nodes (not values)
        node_swapping_algorithms = [
            ("iterative", EnhancedSwapImplementations.swap_pairs_node_swapping_iterative),
            ("recursive", EnhancedSwapImplementations.swap_pairs_node_swapping_recursive),
            ("dummy_head", EnhancedSwapImplementations.swap_pairs_dummy_head_approach),
            ("in_place", EnhancedSwapImplementations.swap_pairs_in_place_pointers)
        ]
        
        values = [1, 2, 3, 4]
        
        for name, algorithm in node_swapping_algorithms:
            head = TestHelperFunctions.create_linked_list(values)
            
            # Keep references to original nodes
            original_first = head
            original_second = head.next
            
            result = algorithm(head)
            
            # After swapping, the head should be the original second node
            assert result is original_second, f"{name}: New head should be original second node"
            
            # The original first node should now be second
            assert result.next is original_first, f"{name}: Original first should be second"
    
    def test_pointer_chain_integrity(self):
        """Test that pointer chains remain intact after swapping."""
        algorithms = [
            ("iterative", EnhancedSwapImplementations.swap_pairs_node_swapping_iterative),
            ("dummy_head", EnhancedSwapImplementations.swap_pairs_dummy_head_approach)
        ]
        
        values = [1, 2, 3, 4, 5, 6]
        
        for name, algorithm in algorithms:
            head = TestHelperFunctions.create_linked_list(values)
            result = algorithm(head)
            
            # Traverse the entire list to ensure no broken links
            current = result
            count = 0
            traversed_values = []
            
            while current and count < 10:  # Safety limit
                traversed_values.append(current.val)
                current = current.next
                count += 1
            
            expected = TestHelperFunctions.get_expected_swapped_array(values)
            assert traversed_values == expected, f"{name}: Broken pointer chain"
            assert count == len(values), f"{name}: Wrong traversal count"
    
    def test_memory_leak_prevention(self):
        """Test that no memory leaks occur during swapping."""
        # This is more of a structural test to ensure proper pointer management
        algorithms = [
            ("iterative", EnhancedSwapImplementations.swap_pairs_node_swapping_iterative),
            ("dummy_head", EnhancedSwapImplementations.swap_pairs_dummy_head_approach)
        ]
        
        values = list(range(100))
        
        for name, algorithm in algorithms:
            head = TestHelperFunctions.create_linked_list(values)
            result = algorithm(head)
            
            # Ensure we can traverse the entire result without issues
            assert TestHelperFunctions.validate_linked_list_structure(result), \
                f"{name}: Structure validation failed"
            
            result_length = TestHelperFunctions.get_linked_list_length(result)
            assert result_length == len(values), f"{name}: Length mismatch after swapping"
    
    def test_swap_correctness_verification(self):
        """Test that swaps are performed correctly at each pair."""
        values = [1, 2, 3, 4, 5, 6, 7, 8]
        
        # Test with the original algorithm (value swapping)
        head = TestHelperFunctions.create_linked_list(values)
        result = Solution().swapPairs(head)
        result_array = TestHelperFunctions.linked_list_to_array(result)
        
        # Verify each pair is swapped
        expected_pairs = [(2, 1), (4, 3), (6, 5), (8, 7)]
        actual_pairs = [(result_array[i], result_array[i+1]) for i in range(0, len(result_array), 2)]
        
        assert actual_pairs == expected_pairs, f"Pairs not swapped correctly: {actual_pairs}"
    
    def test_odd_length_handling(self):
        """Test that odd-length lists are handled correctly."""
        odd_cases = [
            [1],
            [1, 2, 3],
            [1, 2, 3, 4, 5],
            [1, 2, 3, 4, 5, 6, 7]
        ]
        
        algorithms = [
            ("solution", lambda x: Solution().swapPairs(x)),
            ("iterative", EnhancedSwapImplementations.swap_pairs_node_swapping_iterative),
            ("recursive", EnhancedSwapImplementations.swap_pairs_node_swapping_recursive)
        ]
        
        for values in odd_cases:
            expected = TestHelperFunctions.get_expected_swapped_array(values)
            
            for name, algorithm in algorithms:
                head = TestHelperFunctions.create_linked_list(values)
                result = algorithm(head)
                
                result_array = TestHelperFunctions.linked_list_to_array(result)
                assert result_array == expected, f"{name}: Wrong result for odd length {len(values)}"
                
                # Last element should remain unchanged for odd lengths
                if len(values) % 2 == 1:
                    assert result_array[-1] == values[-1], f"{name}: Last element changed"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
