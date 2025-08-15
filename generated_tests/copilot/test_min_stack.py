"""
Comprehensive pytest unit tests for min_stack.py

Tests cover:
- All three MinStack implementations: MinStack, MinStackOptimized, MinStackTuples
- Complete method coverage: push, pop, top, getMin
- Edge cases: empty stack, single element, duplicate values
- Boundary conditions: constraint limits, large sequences
- Performance considerations for O(1) operations
- Error handling validation for invalid operations
- Correctness verification across all implementations
"""

import pytest
import time
from typing import List, Type
from leetcode_problems.min_stack import MinStack, MinStackOptimized, MinStackTuples


class TestMinStackBasic:
    """Test basic functionality of the standard MinStack implementation."""
    
    def test_initialization(self):
        """Test MinStack initialization."""
        stack = MinStack()
        assert len(stack.stack) == 0
        assert len(stack.min_stack) == 0
    
    def test_push_single_element(self):
        """Test pushing a single element."""
        stack = MinStack()
        stack.push(5)
        assert len(stack.stack) == 1
        assert stack.stack[0] == 5
        assert len(stack.min_stack) == 1
        assert stack.min_stack[0] == 5
    
    def test_push_multiple_elements_increasing(self):
        """Test pushing multiple elements in increasing order."""
        stack = MinStack()
        values = [1, 2, 3, 4, 5]
        
        for val in values:
            stack.push(val)
        
        assert stack.stack == values
        assert stack.min_stack == [1]  # Only minimum is tracked
    
    def test_push_multiple_elements_decreasing(self):
        """Test pushing multiple elements in decreasing order."""
        stack = MinStack()
        values = [5, 4, 3, 2, 1]
        
        for val in values:
            stack.push(val)
        
        assert stack.stack == values
        assert stack.min_stack == values  # All are minimums
    
    def test_push_with_duplicates(self):
        """Test pushing duplicate values."""
        stack = MinStack()
        stack.push(3)
        stack.push(1)
        stack.push(1)  # Duplicate minimum
        stack.push(2)
        stack.push(1)  # Another duplicate minimum
        
        assert stack.stack == [3, 1, 1, 2, 1]
        assert stack.min_stack == [3, 1, 1, 1]  # All minimums including duplicates
    
    def test_pop_single_element(self):
        """Test popping from single element stack."""
        stack = MinStack()
        stack.push(42)
        stack.pop()
        
        assert len(stack.stack) == 0
        assert len(stack.min_stack) == 0
    
    def test_pop_multiple_elements(self):
        """Test popping multiple elements."""
        stack = MinStack()
        values = [3, 1, 4, 1, 5]
        for val in values:
            stack.push(val)
        
        # Pop last two elements
        stack.pop()  # Remove 5
        stack.pop()  # Remove 1
        
        assert stack.stack == [3, 1, 4]
        assert stack.min_stack == [3, 1]
    
    def test_pop_empty_stack(self):
        """Test popping from empty stack."""
        stack = MinStack()
        stack.pop()  # Should not raise exception
        assert len(stack.stack) == 0
        assert len(stack.min_stack) == 0
    
    def test_top_single_element(self):
        """Test getting top of single element stack."""
        stack = MinStack()
        stack.push(42)
        assert stack.top() == 42
    
    def test_top_multiple_elements(self):
        """Test getting top with multiple elements."""
        stack = MinStack()
        values = [1, 2, 3, 4, 5]
        for val in values:
            stack.push(val)
        
        assert stack.top() == 5
    
    def test_top_empty_stack(self):
        """Test getting top from empty stack."""
        stack = MinStack()
        with pytest.raises(ValueError, match="Stack is empty"):
            stack.top()
    
    def test_getMin_single_element(self):
        """Test getting minimum from single element stack."""
        stack = MinStack()
        stack.push(42)
        assert stack.getMin() == 42
    
    def test_getMin_multiple_elements(self):
        """Test getting minimum with multiple elements."""
        stack = MinStack()
        values = [3, 1, 4, 1, 5, 9, 2, 6]
        for val in values:
            stack.push(val)
        
        assert stack.getMin() == 1
    
    def test_getMin_empty_stack(self):
        """Test getting minimum from empty stack."""
        stack = MinStack()
        with pytest.raises(ValueError, match="Stack is empty"):
            stack.getMin()
    
    def test_example_from_problem_statement(self):
        """Test the exact example from the problem statement."""
        stack = MinStack()
        stack.push(-2)
        stack.push(0)
        stack.push(-3)
        assert stack.getMin() == -3
        
        stack.pop()
        assert stack.top() == 0
        assert stack.getMin() == -2


class TestMinStackOptimized:
    """Test the space-optimized MinStack implementation."""
    
    def test_initialization(self):
        """Test MinStackOptimized initialization."""
        stack = MinStackOptimized()
        assert len(stack.stack) == 0
        assert stack.min_val is None
    
    def test_push_single_element(self):
        """Test pushing single element in optimized version."""
        stack = MinStackOptimized()
        stack.push(5)
        assert len(stack.stack) == 1
        assert stack.stack[0] == 5
        assert stack.min_val == 5
    
    def test_push_new_minimum(self):
        """Test pushing a new minimum value."""
        stack = MinStackOptimized()
        stack.push(5)
        stack.push(3)  # New minimum
        stack.push(7)
        stack.push(1)  # New minimum
        
        assert stack.min_val == 1
        assert len(stack.stack) == 4
    
    def test_push_larger_values(self):
        """Test pushing values larger than current minimum."""
        stack = MinStackOptimized()
        stack.push(2)
        stack.push(5)
        stack.push(8)
        stack.push(3)
        
        assert stack.min_val == 2
        assert stack.stack == [2, 5, 8, 3]
    
    def test_pop_regular_value(self):
        """Test popping non-minimum value."""
        stack = MinStackOptimized()
        stack.push(3)
        stack.push(1)
        stack.push(4)
        
        original_min = stack.min_val
        stack.pop()  # Pop 4
        
        assert stack.min_val == original_min
    
    def test_pop_minimum_value(self):
        """Test popping minimum value to restore previous minimum."""
        stack = MinStackOptimized()
        stack.push(5)
        stack.push(3)
        stack.push(1)  # This becomes minimum
        
        assert stack.min_val == 1
        
        stack.pop()  # Pop the minimum
        assert stack.min_val == 3  # Previous minimum restored
    
    def test_pop_to_empty(self):
        """Test popping until stack is empty."""
        stack = MinStackOptimized()
        stack.push(42)
        stack.pop()
        
        assert len(stack.stack) == 0
        assert stack.min_val is None
    
    def test_top_with_encoded_value(self):
        """Test getting top when value is encoded."""
        stack = MinStackOptimized()
        stack.push(5)
        stack.push(3)
        stack.push(1)  # This might be encoded
        
        assert stack.top() == 1
    
    def test_top_with_regular_value(self):
        """Test getting top with non-encoded value."""
        stack = MinStackOptimized()
        stack.push(1)
        stack.push(5)
        
        assert stack.top() == 5
    
    def test_top_empty_stack(self):
        """Test getting top from empty stack."""
        stack = MinStackOptimized()
        with pytest.raises(ValueError, match="Stack is empty"):
            stack.top()
    
    def test_getMin_various_scenarios(self):
        """Test getMin in various scenarios."""
        stack = MinStackOptimized()
        
        stack.push(10)
        assert stack.getMin() == 10
        
        stack.push(5)
        assert stack.getMin() == 5
        
        stack.push(15)
        assert stack.getMin() == 5
        
        stack.push(2)
        assert stack.getMin() == 2
    
    def test_getMin_empty_stack(self):
        """Test getMin from empty stack."""
        stack = MinStackOptimized()
        with pytest.raises(ValueError, match="Stack is empty"):
            stack.getMin()


class TestMinStackTuples:
    """Test the tuple-based MinStack implementation."""
    
    def test_initialization(self):
        """Test MinStackTuples initialization."""
        stack = MinStackTuples()
        assert len(stack.stack) == 0
    
    def test_push_single_element(self):
        """Test pushing single element with tuple approach."""
        stack = MinStackTuples()
        stack.push(5)
        assert len(stack.stack) == 1
        assert stack.stack[0] == (5, 5)  # (value, min_so_far)
    
    def test_push_decreasing_minimum(self):
        """Test pushing elements with decreasing minimum."""
        stack = MinStackTuples()
        stack.push(5)
        stack.push(3)
        stack.push(1)
        
        expected = [(5, 5), (3, 3), (1, 1)]
        assert stack.stack == expected
    
    def test_push_with_same_minimum(self):
        """Test pushing elements that don't change minimum."""
        stack = MinStackTuples()
        stack.push(1)
        stack.push(5)
        stack.push(3)
        stack.push(7)
        
        expected = [(1, 1), (5, 1), (3, 1), (7, 1)]
        assert stack.stack == expected
    
    def test_pop_single_element(self):
        """Test popping single element."""
        stack = MinStackTuples()
        stack.push(42)
        stack.pop()
        assert len(stack.stack) == 0
    
    def test_pop_multiple_elements(self):
        """Test popping multiple elements."""
        stack = MinStackTuples()
        values = [5, 3, 7, 1, 9]
        for val in values:
            stack.push(val)
        
        stack.pop()  # Remove 9
        stack.pop()  # Remove 1
        
        assert len(stack.stack) == 3
        assert stack.getMin() == 3  # Minimum should be restored
    
    def test_top_various_scenarios(self):
        """Test top method in various scenarios."""
        stack = MinStackTuples()
        stack.push(5)
        assert stack.top() == 5
        
        stack.push(3)
        assert stack.top() == 3
        
        stack.push(7)
        assert stack.top() == 7
    
    def test_top_empty_stack(self):
        """Test top from empty stack."""
        stack = MinStackTuples()
        with pytest.raises(ValueError, match="Stack is empty"):
            stack.top()
    
    def test_getMin_various_scenarios(self):
        """Test getMin in various scenarios."""
        stack = MinStackTuples()
        
        stack.push(5)
        assert stack.getMin() == 5
        
        stack.push(3)
        assert stack.getMin() == 3
        
        stack.push(7)
        assert stack.getMin() == 3  # Should remain 3
        
        stack.push(1)
        assert stack.getMin() == 1
    
    def test_getMin_empty_stack(self):
        """Test getMin from empty stack."""
        stack = MinStackTuples()
        with pytest.raises(ValueError, match="Stack is empty"):
            stack.getMin()


class TestAllImplementationsConsistency:
    """Test that all three implementations produce consistent results."""
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_basic_operations_consistency(self, stack_class):
        """Test basic operations across all implementations."""
        stack = stack_class()
        
        # Push some values
        values = [3, 1, 4, 1, 5, 9, 2, 6]
        for val in values:
            stack.push(val)
        
        # Test current state
        assert stack.top() == 6
        assert stack.getMin() == 1
        
        # Pop and test again
        stack.pop()
        assert stack.top() == 2
        assert stack.getMin() == 1
        
        stack.pop()
        assert stack.top() == 9
        assert stack.getMin() == 1
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_problem_example_consistency(self, stack_class):
        """Test the problem example across all implementations."""
        stack = stack_class()
        
        stack.push(-2)
        stack.push(0)
        stack.push(-3)
        assert stack.getMin() == -3
        
        stack.pop()
        assert stack.top() == 0
        assert stack.getMin() == -2
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_duplicate_minimums_consistency(self, stack_class):
        """Test handling of duplicate minimum values."""
        stack = stack_class()
        
        stack.push(2)
        stack.push(1)
        stack.push(1)  # Duplicate minimum
        stack.push(3)
        stack.push(1)  # Another duplicate
        
        assert stack.getMin() == 1
        
        stack.pop()  # Remove last 1
        assert stack.getMin() == 1  # Should still be 1
        
        stack.pop()  # Remove 3
        assert stack.getMin() == 1  # Should still be 1
        
        stack.pop()  # Remove second 1
        assert stack.getMin() == 1  # Should still be 1
        
        stack.pop()  # Remove first 1
        assert stack.getMin() == 2  # Now should be 2


class TestEdgeCasesAndBoundaries:
    """Test edge cases and boundary conditions."""
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_constraint_boundary_values(self, stack_class):
        """Test with constraint boundary values."""
        stack = stack_class()
        
        # Test minimum constraint value
        min_val = -(2**31)
        stack.push(min_val)
        assert stack.getMin() == min_val
        assert stack.top() == min_val
        
        # Test maximum constraint value
        max_val = 2**31 - 1
        stack.push(max_val)
        assert stack.top() == max_val
        assert stack.getMin() == min_val  # Min should still be the smaller value
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_single_element_operations(self, stack_class):
        """Test all operations with single element."""
        stack = stack_class()
        
        stack.push(42)
        assert stack.top() == 42
        assert stack.getMin() == 42
        
        stack.pop()
        # Stack should be empty now, operations should raise errors
        with pytest.raises(ValueError):
            stack.top()
        with pytest.raises(ValueError):
            stack.getMin()
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_all_same_values(self, stack_class):
        """Test with all identical values."""
        stack = stack_class()
        
        value = 7
        for _ in range(5):
            stack.push(value)
        
        for _ in range(5):
            assert stack.top() == value
            assert stack.getMin() == value
            stack.pop()
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_negative_values(self, stack_class):
        """Test with negative values."""
        stack = stack_class()
        
        values = [-5, -1, -10, -3, -7]
        for val in values:
            stack.push(val)
        
        assert stack.getMin() == -10
        assert stack.top() == -7
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_zero_and_negative_zero(self, stack_class):
        """Test with zero values."""
        stack = stack_class()
        
        stack.push(1)
        stack.push(0)
        stack.push(-1)
        stack.push(0)
        
        assert stack.getMin() == -1
        assert stack.top() == 0


class TestPerformanceConsiderations:
    """Test performance characteristics and O(1) compliance."""
    
    def test_push_performance(self):
        """Test that push operation is O(1)."""
        stack = MinStack()
        
        # Time pushing many elements
        start_time = time.time()
        for i in range(1000):
            stack.push(i)
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 0.1
        assert len(stack.stack) == 1000
    
    def test_pop_performance(self):
        """Test that pop operation is O(1)."""
        stack = MinStack()
        
        # Fill stack
        for i in range(1000):
            stack.push(i)
        
        # Time popping all elements
        start_time = time.time()
        for _ in range(1000):
            stack.pop()
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 0.1
        assert len(stack.stack) == 0
    
    def test_getMin_performance(self):
        """Test that getMin operation is O(1)."""
        stack = MinStack()
        
        # Create a scenario with many elements
        for i in range(1000, 0, -1):  # Decreasing order
            stack.push(i)
        
        # Time multiple getMin calls
        start_time = time.time()
        for _ in range(1000):
            min_val = stack.getMin()
            assert min_val == 1
        end_time = time.time()
        
        # Should complete very quickly
        assert end_time - start_time < 0.1
    
    def test_top_performance(self):
        """Test that top operation is O(1)."""
        stack = MinStack()
        
        for i in range(1000):
            stack.push(i)
        
        # Time multiple top calls
        start_time = time.time()
        for _ in range(1000):
            top_val = stack.top()
            assert top_val == 999
        end_time = time.time()
        
        # Should complete very quickly
        assert end_time - start_time < 0.1
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_large_sequence_operations(self, stack_class):
        """Test performance with large sequence of operations."""
        stack = stack_class()
        
        start_time = time.time()
        
        # Perform many mixed operations
        for i in range(1000):
            stack.push(i % 100)  # Create some patterns
            if i % 10 == 0 and i > 0:
                stack.pop()
            if i % 5 == 0:
                _ = stack.getMin()
                _ = stack.top()
        
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 0.5


class TestComplexScenarios:
    """Test complex scenarios and sequences of operations."""
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_interleaved_operations(self, stack_class):
        """Test complex interleaved operations."""
        stack = stack_class()
        
        # Complex sequence
        stack.push(3)
        assert stack.getMin() == 3
        
        stack.push(5)
        assert stack.getMin() == 3
        
        stack.push(2)
        assert stack.getMin() == 2
        
        stack.push(1)
        assert stack.getMin() == 1
        
        stack.pop()  # Remove 1
        assert stack.getMin() == 2
        
        stack.pop()  # Remove 2
        assert stack.getMin() == 3
        
        stack.push(0)
        assert stack.getMin() == 0
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_build_and_destroy_pattern(self, stack_class):
        """Test building up stack and then destroying it."""
        stack = stack_class()
        
        values = [10, 5, 15, 2, 8, 1, 12]
        
        # Build up
        for val in values:
            stack.push(val)
        
        assert stack.top() == 12
        assert stack.getMin() == 1
        
        # Destroy - checking state before each pop
        expected_tops = [12, 1, 8, 2, 15, 5, 10]
        expected_mins = [1, 1, 2, 2, 5, 5, 10]
        
        for i in range(len(values)):
            assert stack.top() == expected_tops[i]
            assert stack.getMin() == expected_mins[i]
            stack.pop()
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_alternating_min_max_pattern(self, stack_class):
        """Test alternating minimum and maximum values."""
        stack = stack_class()
        
        # Push alternating small and large values
        pattern = [1, 100, 2, 99, 3, 98, 4, 97]
        
        for val in pattern:
            stack.push(val)
        
        assert stack.top() == 97
        assert stack.getMin() == 1
        
        # Pop half and check
        for _ in range(4):
            stack.pop()
        
        assert stack.top() == 99
        assert stack.getMin() == 1
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_maximum_operations_constraint(self, stack_class):
        """Test near the maximum operations constraint."""
        stack = stack_class()
        
        # Perform close to 3*10^4 operations (using smaller number for test speed)
        operations_count = 1000
        
        for i in range(operations_count // 4):
            stack.push(i % 100)
            stack.push(-(i % 50))  # Some negatives
            _ = stack.getMin()
            _ = stack.top()
            if i % 10 == 0 and i > 0:
                stack.pop()
                stack.pop()
        
        # Stack should still be functional
        stack.push(999)
        assert stack.top() == 999


class TestErrorHandling:
    """Test error handling and edge cases."""
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_empty_stack_operations(self, stack_class):
        """Test all operations on empty stack."""
        stack = stack_class()
        
        # pop on empty stack should not raise (per constraint)
        stack.pop()
        
        # top and getMin should raise since they're called on non-empty stacks per constraint
        with pytest.raises(ValueError):
            stack.top()
        
        with pytest.raises(ValueError):
            stack.getMin()
    
    @pytest.mark.parametrize("stack_class", [MinStack, MinStackOptimized, MinStackTuples])
    def test_operations_after_complete_drain(self, stack_class):
        """Test operations after completely draining the stack."""
        stack = stack_class()
        
        # Fill and drain
        for i in range(5):
            stack.push(i)
        
        for _ in range(5):
            stack.pop()
        
        # Now test operations on drained stack
        with pytest.raises(ValueError):
            stack.top()
        
        with pytest.raises(ValueError):
            stack.getMin()
        
        # Should be able to push again
        stack.push(42)
        assert stack.top() == 42
        assert stack.getMin() == 42
    
    def test_minstack_internal_consistency(self):
        """Test internal consistency of MinStack auxiliary stack."""
        stack = MinStack()
        
        # Push values
        values = [5, 2, 8, 1, 9, 1, 3]
        for val in values:
            stack.push(val)
        
        # Verify internal state consistency
        assert len(stack.min_stack) <= len(stack.stack)
        
        # min_stack should contain minimums in order
        for i in range(len(stack.min_stack) - 1):
            assert stack.min_stack[i] >= stack.min_stack[i + 1]
    
    def test_minstack_optimized_encoding_integrity(self):
        """Test that MinStackOptimized maintains data integrity through encoding."""
        stack = MinStackOptimized()
        
        # Push values that will cause encoding
        values = [10, 5, 15, 2, 20, 1, 25]
        
        for val in values:
            stack.push(val)
        
        # Verify we can still get correct values
        assert stack.top() == 25
        assert stack.getMin() == 1
        
        # Pop and verify integrity maintained
        stack.pop()  # Remove 25
        assert stack.top() == 1
        assert stack.getMin() == 1
        
        stack.pop()  # Remove 1 (encoded)
        assert stack.top() == 20
        assert stack.getMin() == 2  # Should be restored


if __name__ == "__main__":
    # Allow running tests directly
    pytest.main([__file__, "-v"])
