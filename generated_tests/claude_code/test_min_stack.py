"""
Comprehensive pytest unit tests for min_stack.py

Tests cover:
- Complete coverage of all code paths
- Edge cases and boundary conditions
- Clear, descriptive test names
- Appropriate assertions that catch bugs
- Performance considerations
- Error handling validation
"""

import pytest
import time
from typing import List, Type
from leetcode_problems.min_stack import MinStack, MinStackOptimized, MinStackTuples


class TestMinStackBasic:
    """Test cases for basic MinStack functionality"""
    
    def test_initialization_empty_stack(self):
        """Test MinStack initializes with empty stacks"""
        stack = MinStack()
        assert stack.stack == []
        assert stack.min_stack == []
    
    def test_single_element_push_and_operations(self):
        """Test operations on stack with single element"""
        stack = MinStack()
        stack.push(5)
        
        assert stack.top() == 5
        assert stack.getMin() == 5
        assert len(stack.stack) == 1
        assert len(stack.min_stack) == 1
    
    def test_multiple_element_operations_ascending(self):
        """Test operations with ascending values"""
        stack = MinStack()
        values = [1, 2, 3, 4, 5]
        
        for val in values:
            stack.push(val)
        
        # Minimum should be first element (smallest)
        assert stack.getMin() == 1
        assert stack.top() == 5
    
    def test_multiple_element_operations_descending(self):
        """Test operations with descending values"""
        stack = MinStack()
        values = [5, 4, 3, 2, 1]
        
        for val in values:
            stack.push(val)
        
        # Minimum should be last element pushed
        assert stack.getMin() == 1
        assert stack.top() == 1
    
    def test_pop_operations_maintain_minimum(self):
        """Test that pop operations correctly maintain minimum"""
        stack = MinStack()
        stack.push(3)
        stack.push(1)
        stack.push(4)
        stack.push(2)
        
        # Initial state: [3, 1, 4, 2], min = 1
        assert stack.getMin() == 1
        assert stack.top() == 2
        
        stack.pop()  # Remove 2
        assert stack.getMin() == 1
        assert stack.top() == 4
        
        stack.pop()  # Remove 4
        assert stack.getMin() == 1
        assert stack.top() == 1
        
        stack.pop()  # Remove 1 (current minimum)
        assert stack.getMin() == 3
        assert stack.top() == 3
    
    def test_leetcode_example_sequence(self):
        """Test the exact sequence from LeetCode example"""
        stack = MinStack()
        
        stack.push(-2)
        assert stack.getMin() == -2
        
        stack.push(0)
        assert stack.getMin() == -2
        
        stack.push(-3)
        assert stack.getMin() == -3
        
        stack.pop()  # Remove -3
        assert stack.top() == 0
        assert stack.getMin() == -2


class TestMinStackOptimizedBasic:
    """Test cases for MinStackOptimized functionality"""
    
    def test_initialization_empty_stack(self):
        """Test MinStackOptimized initializes correctly"""
        stack = MinStackOptimized()
        assert stack.stack == []
        assert stack.min_val is None
    
    def test_single_element_operations(self):
        """Test operations on stack with single element"""
        stack = MinStackOptimized()
        stack.push(10)
        
        assert stack.top() == 10
        assert stack.getMin() == 10
        assert stack.min_val == 10
    
    def test_encoding_when_new_minimum(self):
        """Test encoding behavior when pushing new minimum"""
        stack = MinStackOptimized()
        stack.push(5)
        stack.push(3)  # New minimum, should be encoded
        
        assert stack.getMin() == 3
        assert stack.top() == 3
        # Stack should contain [5, encoded_value] where encoded < 3
        assert len(stack.stack) == 2
        assert stack.stack[1] < 3  # Encoded value
    
    def test_decoding_on_pop_minimum(self):
        """Test decoding behavior when popping minimum"""
        stack = MinStackOptimized()
        stack.push(10)
        stack.push(5)
        stack.push(3)
        
        # Pop the minimum
        stack.pop()
        assert stack.getMin() == 5
        assert stack.top() == 5
    
    def test_leetcode_example_sequence_optimized(self):
        """Test LeetCode example with optimized implementation"""
        stack = MinStackOptimized()
        
        stack.push(-2)
        assert stack.getMin() == -2
        
        stack.push(0)
        assert stack.getMin() == -2
        
        stack.push(-3)
        assert stack.getMin() == -3
        
        stack.pop()
        assert stack.top() == 0
        assert stack.getMin() == -2


class TestMinStackTuplesBasic:
    """Test cases for MinStackTuples functionality"""
    
    def test_initialization_empty_stack(self):
        """Test MinStackTuples initializes correctly"""
        stack = MinStackTuples()
        assert stack.stack == []
    
    def test_single_element_operations(self):
        """Test operations with single element"""
        stack = MinStackTuples()
        stack.push(7)
        
        assert stack.top() == 7
        assert stack.getMin() == 7
        assert stack.stack[0] == (7, 7)
    
    def test_tuple_structure_maintains_minimums(self):
        """Test that tuple structure correctly maintains minimums"""
        stack = MinStackTuples()
        stack.push(5)
        stack.push(2)
        stack.push(8)
        stack.push(1)
        
        # Each tuple should be (value, min_at_that_level)
        expected = [(5, 5), (2, 2), (8, 2), (1, 1)]
        assert stack.stack == expected
    
    def test_leetcode_example_sequence_tuples(self):
        """Test LeetCode example with tuple implementation"""
        stack = MinStackTuples()
        
        stack.push(-2)
        assert stack.getMin() == -2
        
        stack.push(0)
        assert stack.getMin() == -2
        
        stack.push(-3)
        assert stack.getMin() == -3
        
        stack.pop()
        assert stack.top() == 0
        assert stack.getMin() == -2


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions for all implementations"""
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_constraint_boundary_values(self, stack_class):
        """Test with values at constraint boundaries"""
        stack = stack_class()
        
        # Test with minimum 32-bit signed integer
        min_val = -2**31
        stack.push(min_val)
        assert stack.getMin() == min_val
        assert stack.top() == min_val
        
        # Test with maximum 32-bit signed integer
        max_val = 2**31 - 1
        stack.push(max_val)
        assert stack.getMin() == min_val  # Still minimum
        assert stack.top() == max_val
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_all_identical_values(self, stack_class):
        """Test with all identical values"""
        stack = stack_class()
        value = 42
        
        for _ in range(5):
            stack.push(value)
            assert stack.getMin() == value
            assert stack.top() == value
        
        # Pop all and ensure minimum remains consistent
        for _ in range(5):
            assert stack.getMin() == value
            stack.pop()
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_duplicate_minimums(self, stack_class):
        """Test behavior with duplicate minimum values"""
        stack = stack_class()
        
        stack.push(3)
        stack.push(1)
        stack.push(1)  # Duplicate minimum
        stack.push(2)
        stack.push(1)  # Another duplicate minimum
        
        assert stack.getMin() == 1
        
        # Pop the last minimum
        stack.pop()
        assert stack.getMin() == 1  # Still 1 due to duplicates
        
        stack.pop()  # Pop 2
        assert stack.getMin() == 1
        
        stack.pop()  # Pop one of the 1's
        assert stack.getMin() == 1
        
        stack.pop()  # Pop the last 1
        assert stack.getMin() == 3
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_alternating_min_max_pattern(self, stack_class):
        """Test with alternating minimum and maximum values"""
        stack = stack_class()
        
        values = [1, 100, 0, 200, -1, 300]
        expected_mins = [1, 1, 0, 0, -1, -1]
        
        for val, expected_min in zip(values, expected_mins):
            stack.push(val)
            assert stack.getMin() == expected_min
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_large_number_of_operations(self, stack_class):
        """Test with large number of operations for scalability"""
        stack = stack_class()
        
        # Push many elements
        for i in range(100):
            stack.push(i)
            assert stack.getMin() == 0  # First element is always minimum
        
        # Pop half of them
        for i in range(50):
            stack.pop()
            assert stack.getMin() == 0  # Minimum should still be 0
        
        assert stack.top() == 49  # Should be at index 49 now
    
    def test_min_stack_specific_edge_cases(self):
        """Test edge cases specific to auxiliary stack implementation"""
        stack = MinStack()
        
        # Test min_stack synchronization
        stack.push(5)
        assert len(stack.min_stack) == 1
        
        stack.push(10)  # Larger value
        assert len(stack.min_stack) == 1  # min_stack shouldn't grow
        
        stack.push(3)   # New minimum
        assert len(stack.min_stack) == 2  # min_stack should grow
        
        stack.pop()     # Remove minimum
        assert len(stack.min_stack) == 1  # min_stack should shrink
    
    def test_optimized_stack_encoding_edge_cases(self):
        """Test edge cases specific to optimized encoding implementation"""
        stack = MinStackOptimized()
        
        # Test with zero
        stack.push(0)
        assert stack.getMin() == 0
        assert stack.top() == 0
        
        stack.push(-1)  # New minimum
        assert stack.getMin() == -1
        assert stack.top() == -1
        
        # The encoded value should be 2*(-1) - 0 = -2
        assert stack.stack[1] == -2
    
    def test_tuple_stack_memory_pattern(self):
        """Test memory usage pattern of tuple implementation"""
        stack = MinStackTuples()
        
        # Each push should create a tuple
        stack.push(10)
        assert isinstance(stack.stack[0], tuple)
        assert len(stack.stack[0]) == 2
        
        stack.push(5)
        assert stack.stack[1] == (5, 5)  # Value and new minimum


class TestErrorHandling:
    """Test error handling for all implementations"""
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_top_on_empty_stack_raises_error(self, stack_class):
        """Test that top() raises error on empty stack"""
        stack = stack_class()
        
        with pytest.raises(ValueError, match="Stack is empty"):
            stack.top()
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_get_min_on_empty_stack_raises_error(self, stack_class):
        """Test that getMin() raises error on empty stack"""
        stack = stack_class()
        
        with pytest.raises(ValueError, match="Stack is empty"):
            stack.getMin()
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_pop_on_empty_stack_handles_gracefully(self, stack_class):
        """Test that pop() handles empty stack gracefully"""
        stack = stack_class()
        
        # Should not raise exception
        stack.pop()
        
        # Stack should remain empty
        if hasattr(stack, 'stack'):
            assert len(stack.stack) == 0
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_operations_after_emptying_stack(self, stack_class):
        """Test operations after completely emptying the stack"""
        stack = stack_class()
        
        # Fill and empty the stack
        for i in range(5):
            stack.push(i)
        
        for i in range(5):
            stack.pop()
        
        # Should behave like new empty stack
        with pytest.raises(ValueError, match="Stack is empty"):
            stack.top()
        
        with pytest.raises(ValueError, match="Stack is empty"):
            stack.getMin()
        
        # Should be able to use normally again
        stack.push(100)
        assert stack.top() == 100
        assert stack.getMin() == 100


class TestAlgorithmConsistency:
    """Test that all three implementations produce consistent results"""
    
    def test_consistency_basic_operations(self):
        """Test all implementations produce same results for basic operations"""
        stacks = [MinStack(), MinStackOptimized(), MinStackTuples()]
        
        operations = [5, 2, 8, 1, 9, 3]
        
        # Perform same operations on all stacks
        for val in operations:
            for stack in stacks:
                stack.push(val)
        
        # All should have same top and min
        tops = [stack.top() for stack in stacks]
        mins = [stack.getMin() for stack in stacks]
        
        assert all(top == tops[0] for top in tops)
        assert all(min_val == mins[0] for min_val in mins)
    
    def test_consistency_complex_sequence(self):
        """Test consistency with complex push/pop sequence"""
        stacks = [MinStack(), MinStackOptimized(), MinStackTuples()]
        
        # Complex sequence of operations
        operations = [
            ("push", 10), ("push", 5), ("push", 15), ("push", 3),
            ("pop", None), ("push", 7), ("pop", None), ("pop", None),
            ("push", 1), ("push", 12)
        ]
        
        for op, val in operations:
            for stack in stacks:
                if op == "push":
                    stack.push(val)
                else:
                    stack.pop()
        
        # Check consistency of final state
        tops = [stack.top() for stack in stacks]
        mins = [stack.getMin() for stack in stacks]
        
        assert all(top == tops[0] for top in tops)
        assert all(min_val == mins[0] for min_val in mins)
    
    def test_consistency_with_duplicates_and_negatives(self):
        """Test consistency with duplicate values and negative numbers"""
        stacks = [MinStack(), MinStackOptimized(), MinStackTuples()]
        
        values = [-5, 3, -5, 0, -10, 3, -10, 7]
        
        for val in values:
            for stack in stacks:
                stack.push(val)
        
        # Pop half the values
        for _ in range(4):
            for stack in stacks:
                stack.pop()
        
        tops = [stack.top() for stack in stacks]
        mins = [stack.getMin() for stack in stacks]
        
        assert all(top == tops[0] for top in tops)
        assert all(min_val == mins[0] for min_val in mins)


class TestPerformanceAndScalability:
    """Test performance characteristics and scalability"""
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_push_operation_time_complexity(self, stack_class):
        """Test that push operations complete in reasonable time"""
        stack = stack_class()
        
        start_time = time.time()
        
        # Push many elements
        for i in range(1000):
            stack.push(i)
        
        end_time = time.time()
        
        # Should complete very quickly (well under 1 second)
        assert end_time - start_time < 0.1
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_mixed_operations_performance(self, stack_class):
        """Test performance of mixed operations"""
        stack = stack_class()
        
        start_time = time.time()
        
        # Perform many mixed operations
        for i in range(500):
            stack.push(i)
            if i % 10 == 0:
                _ = stack.getMin()
                _ = stack.top()
            if i % 5 == 0 and i > 0:
                stack.pop()
        
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 0.1
    
    def test_memory_efficiency_comparison(self):
        """Test memory usage patterns of different implementations"""
        # This test is more observational than assertive
        basic_stack = MinStack()
        optimized_stack = MinStackOptimized()
        tuple_stack = MinStackTuples()
        
        # Push same elements to all
        for i in range(100):
            basic_stack.push(i)
            optimized_stack.push(i)
            tuple_stack.push(i)
        
        # Basic stack uses two lists
        assert len(basic_stack.stack) == 100
        assert len(basic_stack.min_stack) <= 100  # May be smaller due to optimization
        
        # Optimized stack uses one list and one variable
        assert len(optimized_stack.stack) == 100
        assert optimized_stack.min_val is not None
        
        # Tuple stack uses one list of tuples
        assert len(tuple_stack.stack) == 100
        assert all(isinstance(item, tuple) for item in tuple_stack.stack)
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_constant_time_operations(self, stack_class):
        """Test that all operations maintain O(1) time complexity"""
        stack = stack_class()
        
        # Build a large stack
        for i in range(1000):
            stack.push(i)
        
        # Time individual operations
        operations_to_test = [
            lambda: stack.push(9999),
            lambda: stack.top(),
            lambda: stack.getMin(),
            lambda: stack.pop(),
        ]
        
        for operation in operations_to_test:
            start_time = time.time()
            operation()
            end_time = time.time()
            
            # Each operation should be very fast
            assert end_time - start_time < 0.001  # Less than 1ms


class TestRobustnessAndDataIntegrity:
    """Test robustness and data integrity"""
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_stack_state_integrity_after_operations(self, stack_class):
        """Test that internal state remains consistent after operations"""
        stack = stack_class()
        
        # Perform various operations
        values = [5, 2, 8, 1, 6, 3, 9, 4, 7]
        for val in values:
            stack.push(val)
        
        # Pop some elements
        for _ in range(4):
            stack.pop()
        
        # Add more elements
        for val in [0, 10, -1]:
            stack.push(val)
        
        # Verify stack behaves correctly
        assert stack.getMin() == -1
        assert stack.top() == -1
        
        # Should be able to continue operating normally
        stack.push(15)
        assert stack.top() == 15
        assert stack.getMin() == -1
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_type_consistency(self, stack_class):
        """Test that operations return consistent types"""
        stack = stack_class()
        
        stack.push(42)
        
        top_result = stack.top()
        min_result = stack.getMin()
        
        assert isinstance(top_result, int)
        assert isinstance(min_result, int)
        assert top_result == 42
        assert min_result == 42
    
    def test_min_stack_internal_consistency(self):
        """Test internal consistency of auxiliary stack implementation"""
        stack = MinStack()
        
        # Build stack with known pattern
        values = [10, 5, 15, 3, 20, 1, 25]
        for val in values:
            stack.push(val)
        
        # Verify min_stack contains expected values
        expected_mins = [10, 5, 3, 1]  # Only decreasing minimums
        assert stack.min_stack == expected_mins
        
        # Pop elements and verify min_stack updates correctly
        stack.pop()  # Remove 25
        assert stack.min_stack == expected_mins
        
        stack.pop()  # Remove 1 (minimum)
        assert stack.min_stack == [10, 5, 3]
    
    def test_optimized_stack_encoding_integrity(self):
        """Test encoding/decoding integrity in optimized implementation"""
        stack = MinStackOptimized()
        
        # Test sequence that triggers encoding
        stack.push(10)
        stack.push(5)
        stack.push(3)  # This should encode
        
        # Verify we can retrieve correct values
        assert stack.top() == 3
        assert stack.getMin() == 3
        
        stack.pop()  # Should decode correctly
        assert stack.top() == 5
        assert stack.getMin() == 5
        
        stack.pop()
        assert stack.top() == 10
        assert stack.getMin() == 10


if __name__ == "__main__":
    pytest.main([__file__, "-v"])