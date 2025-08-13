"""
Comprehensive pytest unit tests for min_stack.py

Tests cover:
- All code paths and edge cases
- Boundary conditions
- Performance considerations
- Error handling validation
"""

import pytest
import time
from typing import List
from leetcode_problems.min_stack import MinStack, MinStackOptimized, MinStackTuples


class TestMinStack:
    """Test cases for MinStack (auxiliary stack approach)."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.stack = MinStack()
    
    def test_initialization(self):
        """Test stack initialization."""
        assert len(self.stack.stack) == 0
        assert len(self.stack.min_stack) == 0
    
    def test_single_element_push_pop(self):
        """Test pushing and popping single element."""
        self.stack.push(5)
        assert self.stack.top() == 5
        assert self.stack.getMin() == 5
        
        self.stack.pop()
        assert len(self.stack.stack) == 0
        assert len(self.stack.min_stack) == 0
    
    def test_multiple_elements_ascending(self):
        """Test with multiple elements in ascending order."""
        values = [1, 2, 3, 4, 5]
        for val in values:
            self.stack.push(val)
        
        # Top should be last pushed
        assert self.stack.top() == 5
        # Min should be first pushed
        assert self.stack.getMin() == 1
        
        # Pop all and verify order
        for expected in reversed(values):
            assert self.stack.top() == expected
            self.stack.pop()
    
    def test_multiple_elements_descending(self):
        """Test with multiple elements in descending order."""
        values = [5, 4, 3, 2, 1]
        for val in values:
            self.stack.push(val)
        
        # Top should be last pushed
        assert self.stack.top() == 1
        # Min should be last pushed
        assert self.stack.getMin() == 1
        
        # Pop and verify minimum updates correctly
        expected_mins = [1, 2, 3, 4, 5]
        for i, expected_min in enumerate(expected_mins):
            assert self.stack.getMin() == expected_min
            self.stack.pop()
    
    def test_leetcode_example(self):
        """Test LeetCode example sequence."""
        # MinStack minStack = new MinStack();
        # minStack.push(-2);
        self.stack.push(-2)
        assert self.stack.getMin() == -2
        
        # minStack.push(0);
        self.stack.push(0)
        assert self.stack.getMin() == -2
        
        # minStack.push(-3);
        self.stack.push(-3)
        assert self.stack.getMin() == -3
        
        # minStack.getMin(); // return -3
        assert self.stack.getMin() == -3
        
        # minStack.pop();
        self.stack.pop()
        
        # minStack.top();    // return 0
        assert self.stack.top() == 0
        
        # minStack.getMin(); // return -2
        assert self.stack.getMin() == -2
    
    def test_duplicate_minimums(self):
        """Test with duplicate minimum values."""
        self.stack.push(1)
        self.stack.push(1)
        self.stack.push(2)
        self.stack.push(1)
        
        assert self.stack.getMin() == 1
        
        # Pop one minimum
        self.stack.pop()
        assert self.stack.getMin() == 1  # Still 1 due to duplicates
        
        # Pop non-minimum
        self.stack.pop()
        assert self.stack.getMin() == 1  # Still 1
        
        # Pop another minimum
        self.stack.pop()
        assert self.stack.getMin() == 1  # Still 1
        
        # Pop last element
        self.stack.pop()
        assert len(self.stack.stack) == 0
    
    def test_negative_values(self):
        """Test with negative values."""
        values = [-5, -2, -8, -1, -10]
        for val in values:
            self.stack.push(val)
        
        assert self.stack.getMin() == -10
        assert self.stack.top() == -10
        
        self.stack.pop()  # Remove -10
        assert self.stack.getMin() == -8
    
    def test_mixed_positive_negative(self):
        """Test with mix of positive and negative values."""
        values = [3, -1, 4, -5, 2]
        for val in values:
            self.stack.push(val)
        
        assert self.stack.getMin() == -5
        assert self.stack.top() == 2
        
        # Pop until we remove the minimum
        self.stack.pop()  # Remove 2
        assert self.stack.getMin() == -5
        
        self.stack.pop()  # Remove -5
        assert self.stack.getMin() == -1
    
    def test_zero_values(self):
        """Test with zero values."""
        self.stack.push(0)
        self.stack.push(-1)
        self.stack.push(0)
        
        assert self.stack.getMin() == -1
        assert self.stack.top() == 0
        
        self.stack.pop()  # Remove 0
        assert self.stack.getMin() == -1
        
        self.stack.pop()  # Remove -1
        assert self.stack.getMin() == 0
    
    def test_boundary_values(self):
        """Test with boundary constraint values."""
        # Test with maximum and minimum 32-bit integers
        max_val = 2**31 - 1
        min_val = -2**31
        
        self.stack.push(max_val)
        self.stack.push(min_val)
        
        assert self.stack.getMin() == min_val
        assert self.stack.top() == min_val
        
        self.stack.pop()
        assert self.stack.getMin() == max_val
        assert self.stack.top() == max_val
    
    def test_empty_stack_operations(self):
        """Test operations on empty stack."""
        # top() should raise exception on empty stack
        with pytest.raises(ValueError, match="Stack is empty"):
            self.stack.top()
        
        # getMin() should raise exception on empty stack
        with pytest.raises(ValueError, match="Stack is empty"):
            self.stack.getMin()
        
        # pop() should handle empty stack gracefully
        self.stack.pop()  # Should not raise exception
        assert len(self.stack.stack) == 0
    
    def test_alternating_min_max(self):
        """Test alternating minimum and maximum values."""
        self.stack.push(1)    # min: 1
        self.stack.push(100)  # min: 1
        self.stack.push(0)    # min: 0
        self.stack.push(200)  # min: 0
        self.stack.push(-1)   # min: -1
        
        assert self.stack.getMin() == -1
        
        self.stack.pop()  # Remove -1
        assert self.stack.getMin() == 0
        
        self.stack.pop()  # Remove 200
        assert self.stack.getMin() == 0
        
        self.stack.pop()  # Remove 0
        assert self.stack.getMin() == 1


class TestMinStackOptimized:
    """Test cases for MinStackOptimized (encoding approach)."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.stack = MinStackOptimized()
    
    def test_initialization(self):
        """Test optimized stack initialization."""
        assert len(self.stack.stack) == 0
        assert self.stack.min_val is None
    
    def test_single_element(self):
        """Test single element operations."""
        self.stack.push(42)
        assert self.stack.top() == 42
        assert self.stack.getMin() == 42
        assert self.stack.min_val == 42
        
        self.stack.pop()
        assert len(self.stack.stack) == 0
        assert self.stack.min_val is None
    
    def test_leetcode_example_optimized(self):
        """Test LeetCode example with optimized implementation."""
        self.stack.push(-2)
        assert self.stack.getMin() == -2
        
        self.stack.push(0)
        assert self.stack.getMin() == -2
        
        self.stack.push(-3)
        assert self.stack.getMin() == -3
        
        self.stack.pop()
        assert self.stack.top() == 0
        assert self.stack.getMin() == -2
    
    def test_descending_sequence(self):
        """Test descending sequence with encoding."""
        values = [5, 4, 3, 2, 1]
        for val in values:
            self.stack.push(val)
        
        # Each push should update minimum
        assert self.stack.getMin() == 1
        assert self.stack.top() == 1
        
        # Pop and verify minimum restoration
        expected_mins = [1, 2, 3, 4, 5]
        for expected_min in expected_mins:
            assert self.stack.getMin() == expected_min
            self.stack.pop()
    
    def test_encoding_edge_cases(self):
        """Test edge cases in encoding/decoding."""
        # Test case where encoded value might be very large/small
        self.stack.push(1000000)
        self.stack.push(-1000000)  # This will be encoded
        
        assert self.stack.getMin() == -1000000
        assert self.stack.top() == -1000000
        
        self.stack.pop()
        assert self.stack.getMin() == 1000000
        assert self.stack.top() == 1000000
    
    def test_empty_stack_operations_optimized(self):
        """Test operations on empty optimized stack."""
        with pytest.raises(ValueError, match="Stack is empty"):
            self.stack.top()
        
        with pytest.raises(ValueError, match="Stack is empty"):
            self.stack.getMin()
        
        self.stack.pop()  # Should not raise exception
        assert len(self.stack.stack) == 0


class TestMinStackTuples:
    """Test cases for MinStackTuples (tuple approach)."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.stack = MinStackTuples()
    
    def test_initialization(self):
        """Test tuple stack initialization."""
        assert len(self.stack.stack) == 0
    
    def test_tuple_storage(self):
        """Test that tuples store value and minimum correctly."""
        self.stack.push(5)
        assert self.stack.stack[-1] == (5, 5)
        
        self.stack.push(3)
        assert self.stack.stack[-1] == (3, 3)
        
        self.stack.push(7)
        assert self.stack.stack[-1] == (7, 3)  # Value 7, min still 3
    
    def test_leetcode_example_tuples(self):
        """Test LeetCode example with tuple implementation."""
        self.stack.push(-2)
        assert self.stack.getMin() == -2
        
        self.stack.push(0)
        assert self.stack.getMin() == -2
        
        self.stack.push(-3)
        assert self.stack.getMin() == -3
        
        self.stack.pop()
        assert self.stack.top() == 0
        assert self.stack.getMin() == -2
    
    def test_empty_stack_operations_tuples(self):
        """Test operations on empty tuple stack."""
        with pytest.raises(ValueError, match="Stack is empty"):
            self.stack.top()
        
        with pytest.raises(ValueError, match="Stack is empty"):
            self.stack.getMin()
        
        self.stack.pop()  # Should not raise exception
        assert len(self.stack.stack) == 0


class TestImplementationConsistency:
    """Test that all implementations produce the same results."""
    
    def test_all_implementations_consistency(self):
        """Test that all three implementations behave identically."""
        stacks = [MinStack(), MinStackOptimized(), MinStackTuples()]
        
        # Test sequence of operations
        operations = [
            ('push', -2),
            ('push', 0),
            ('push', -3),
            ('getMin', None),
            ('pop', None),
            ('top', None),
            ('getMin', None),
            ('push', 1),
            ('getMin', None)
        ]
        
        results = [[] for _ in stacks]
        
        for op, val in operations:
            for i, stack in enumerate(stacks):
                if op == 'push':
                    stack.push(val)
                    results[i].append(None)
                elif op == 'pop':
                    stack.pop()
                    results[i].append(None)
                elif op == 'top':
                    results[i].append(stack.top())
                elif op == 'getMin':
                    results[i].append(stack.getMin())
        
        # All implementations should produce same results
        for i in range(1, len(results)):
            assert results[0] == results[i], f"Implementation {i} differs from base implementation"
    
    @pytest.mark.parametrize("values", [
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [-1, -2, -3],
        [0, 0, 0],
        [1, -1, 2, -2],
        [100, -100, 50, -50]
    ])
    def test_push_pop_consistency(self, values):
        """Test push/pop consistency across implementations."""
        stacks = [MinStack(), MinStackOptimized(), MinStackTuples()]
        
        # Push all values
        for val in values:
            for stack in stacks:
                stack.push(val)
        
        # Verify all have same top and min
        tops = [stack.top() for stack in stacks]
        mins = [stack.getMin() for stack in stacks]
        
        assert all(top == tops[0] for top in tops)
        assert all(min_val == mins[0] for min_val in mins)
        
        # Pop all and verify consistency
        while stacks[0].stack:  # While not empty
            tops = [stack.top() for stack in stacks]
            mins = [stack.getMin() for stack in stacks]
            
            assert all(top == tops[0] for top in tops)
            assert all(min_val == mins[0] for min_val in mins)
            
            for stack in stacks:
                stack.pop()


class TestEdgeCasesAndBoundaries:
    """Test edge cases and boundary conditions."""
    
    def test_maximum_constraint_operations(self):
        """Test with maximum number of operations (simplified)."""
        stack = MinStack()
        
        # Simulate many operations (reduced for test performance)
        for i in range(1000):
            stack.push(i % 100)  # Push values 0-99 repeatedly
        
        assert stack.top() == 99
        assert stack.getMin() == 0
        
        # Pop half
        for _ in range(500):
            stack.pop()
        
        assert len(stack.stack) == 500
        assert stack.getMin() == 0  # Should still be 0
    
    def test_extreme_values(self):
        """Test with extreme integer values."""
        stack = MinStack()
        
        extreme_values = [
            2**31 - 1,    # Max 32-bit int
            -2**31,       # Min 32-bit int
            0,
            1,
            -1
        ]
        
        for val in extreme_values:
            stack.push(val)
        
        assert stack.getMin() == -2**31
        assert stack.top() == -1
    
    def test_large_number_of_duplicates(self):
        """Test with many duplicate values."""
        stack = MinStack()
        
        # Push same value many times
        for _ in range(100):
            stack.push(42)
        
        assert stack.getMin() == 42
        assert stack.top() == 42
        assert len(stack.stack) == 100
        assert len(stack.min_stack) == 100  # All should be in min_stack
        
        # Pop all
        for _ in range(100):
            assert stack.getMin() == 42
            stack.pop()
        
        assert len(stack.stack) == 0
        assert len(stack.min_stack) == 0
    
    def test_alternating_extremes(self):
        """Test alternating between extreme values."""
        stack = MinStack()
        
        max_val = 2**31 - 1
        min_val = -2**31
        
        for i in range(10):
            if i % 2 == 0:
                stack.push(max_val)
            else:
                stack.push(min_val)
        
        assert stack.getMin() == min_val
        assert stack.top() == min_val


class TestPerformance:
    """Performance tests for min stack implementations."""
    
    def test_push_performance(self):
        """Test push operation performance."""
        stack = MinStack()
        
        start_time = time.time()
        for i in range(10000):
            stack.push(i)
        end_time = time.time()
        
        assert end_time - start_time < 1.0  # Should complete quickly
        assert len(stack.stack) == 10000
    
    def test_mixed_operations_performance(self):
        """Test performance of mixed operations."""
        stack = MinStack()
        
        start_time = time.time()
        
        # Mix of operations
        for i in range(1000):
            stack.push(i)
            if i % 10 == 0:
                stack.getMin()
                stack.top()
            if i % 20 == 0 and len(stack.stack) > 0:
                stack.pop()
        
        end_time = time.time()
        
        assert end_time - start_time < 1.0
    
    def test_implementation_performance_comparison(self):
        """Compare performance of different implementations."""
        implementations = [
            ("MinStack", MinStack),
            ("MinStackOptimized", MinStackOptimized),
            ("MinStackTuples", MinStackTuples)
        ]
        
        times = {}
        
        for name, StackClass in implementations:
            stack = StackClass()
            
            start_time = time.time()
            
            # Standard test sequence
            for i in range(1000):
                stack.push(i % 100)
                if i % 10 == 0:
                    stack.getMin()
                    stack.top()
                if i % 20 == 0:
                    stack.pop()
            
            end_time = time.time()
            times[name] = end_time - start_time
        
        # All should complete in reasonable time
        for name, time_taken in times.items():
            assert time_taken < 1.0, f"{name} took too long: {time_taken}s"


class TestErrorHandling:
    """Test error handling and edge cases."""
    
    def test_pop_empty_stack_all_implementations(self):
        """Test pop on empty stack for all implementations."""
        implementations = [MinStack(), MinStackOptimized(), MinStackTuples()]
        
        for stack in implementations:
            # Pop on empty stack should not raise exception
            stack.pop()
            assert len(stack.stack) == 0
    
    def test_top_empty_stack_all_implementations(self):
        """Test top on empty stack for all implementations."""
        implementations = [MinStack(), MinStackOptimized(), MinStackTuples()]
        
        for stack in implementations:
            with pytest.raises(ValueError, match="Stack is empty"):
                stack.top()
    
    def test_getMin_empty_stack_all_implementations(self):
        """Test getMin on empty stack for all implementations."""
        implementations = [MinStack(), MinStackOptimized(), MinStackTuples()]
        
        for stack in implementations:
            with pytest.raises(ValueError, match="Stack is empty"):
                stack.getMin()
    
    def test_operations_after_empty(self):
        """Test operations after stack becomes empty."""
        stack = MinStack()
        
        # Push and pop to make empty
        stack.push(1)
        stack.pop()
        
        # Should be able to push again
        stack.push(2)
        assert stack.top() == 2
        assert stack.getMin() == 2
    
    def test_invalid_input_types(self):
        """Test behavior with invalid input types."""
        stack = MinStack()
        
        # The implementation should handle any numeric type
        stack.push(1.0)  # Float should work
        assert stack.top() == 1.0
        
        # String should cause issues in comparison
        with pytest.raises(TypeError):
            stack.push("invalid")
            stack.push(1)  # This comparison might fail


class TestSpecialSequences:
    """Test special sequences and patterns."""
    
    def test_fibonacci_sequence(self):
        """Test with Fibonacci-like sequence."""
        stack = MinStack()
        
        fib = [1, 1, 2, 3, 5, 8, 13, 21]
        for val in fib:
            stack.push(val)
        
        assert stack.getMin() == 1
        assert stack.top() == 21
        
        # Pop and verify minimum stays 1 until we remove all 1s
        stack.pop()  # Remove 21
        assert stack.getMin() == 1
        
        # Continue popping until we affect minimum
        while stack.top() != 1:
            stack.pop()
        
        # At this point we have [1, 1] in stack
        assert stack.getMin() == 1
        assert len(stack.stack) == 2
        
        stack.pop()  # Remove one 1
        assert stack.getMin() == 1  # Still 1 due to duplicate
        assert len(stack.stack) == 1
        
        stack.pop()  # Remove other 1
        assert len(stack.stack) == 0  # Stack is now empty
        
        # Test that we can still use the stack after emptying
        stack.push(42)
        assert stack.getMin() == 42
        assert stack.top() == 42
    
    def test_mountain_pattern(self):
        """Test with mountain pattern (up then down)."""
        stack = MinStack()
        
        # Mountain: 1, 2, 3, 4, 5, 4, 3, 2, 1
        mountain = [1, 2, 3, 4, 5, 4, 3, 2, 1]
        for val in mountain:
            stack.push(val)
        
        assert stack.getMin() == 1
        assert stack.top() == 1
        
        # Pop until we reach the peak area
        while stack.top() != 5:
            stack.pop()
        
        assert stack.getMin() == 1  # Should still be 1
        assert stack.top() == 5
    
    def test_sawtooth_pattern(self):
        """Test with sawtooth pattern."""
        stack = MinStack()
        
        # Sawtooth: alternating high and low
        sawtooth = [1, 10, 2, 9, 3, 8, 4, 7, 5]
        for val in sawtooth:
            stack.push(val)
        
        assert stack.getMin() == 1
        assert stack.top() == 5
        
        # Pop and verify minimum updates correctly
        expected_sequence = [5, 7, 4, 8, 3, 9, 2, 10, 1]
        expected_mins = [1, 1, 1, 1, 1, 1, 1, 1, 1]
        
        for expected_top, expected_min in zip(expected_sequence, expected_mins):
            assert stack.top() == expected_top
            assert stack.getMin() == expected_min
            stack.pop()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])