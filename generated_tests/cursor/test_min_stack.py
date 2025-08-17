"""
Comprehensive pytest unit tests for min_stack.py

This test suite provides complete coverage of all functions with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Robust assertions for bug detection
- Performance validation (O(1) operations)
- Error handling verification
- Cross-implementation consistency validation

Tests cover all three MinStack implementations:
1. MinStack (auxiliary stack approach)
2. MinStackOptimized (encoding technique)
3. MinStackTuples (tuple storage approach)
"""

import pytest
import time
from typing import List, Type, Any
from leetcode_problems.min_stack import MinStack, MinStackOptimized, MinStackTuples


class TestHelperFunctions:
    """Helper functions and utilities for testing."""
    
    @staticmethod
    def create_stack_from_operations(stack_class: Type, operations: List[tuple]) -> Any:
        """
        Create and execute a series of operations on a stack.
        
        Args:
            stack_class: The stack class to instantiate
            operations: List of (method_name, args, expected_result) tuples
            
        Returns:
            The stack instance after all operations
        """
        stack = stack_class()
        results = []
        
        for operation in operations:
            method_name = operation[0]
            args = operation[1] if len(operation) > 1 else []
            
            if method_name == "push":
                stack.push(args[0])
                results.append(None)
            elif method_name == "pop":
                stack.pop()
                results.append(None)
            elif method_name == "top":
                result = stack.top()
                results.append(result)
            elif method_name == "getMin":
                result = stack.getMin()
                results.append(result)
        
        return stack, results
    
    @staticmethod
    def validate_stack_state(stack_class: Type, operations: List[tuple], expected_results: List[Any]) -> bool:
        """
        Validate that a series of operations produces expected results.
        
        Args:
            stack_class: The stack class to test
            operations: List of (method_name, args) tuples
            expected_results: List of expected results for each operation
            
        Returns:
            True if all results match expectations
        """
        stack = stack_class()
        
        for i, operation in enumerate(operations):
            method_name = operation[0]
            args = operation[1] if len(operation) > 1 else []
            
            if method_name == "push":
                stack.push(args[0])
                # Push operations return None
                assert expected_results[i] is None
            elif method_name == "pop":
                stack.pop()
                # Pop operations return None
                assert expected_results[i] is None
            elif method_name == "top":
                result = stack.top()
                assert result == expected_results[i], f"top() at step {i}: expected {expected_results[i]}, got {result}"
            elif method_name == "getMin":
                result = stack.getMin()
                assert result == expected_results[i], f"getMin() at step {i}: expected {expected_results[i]}, got {result}"
        
        return True


class TestMinStackBasic:
    """Test suite for the basic MinStack implementation."""
    
    def test_initialization(self):
        """Test MinStack initialization."""
        stack = MinStack()
        assert len(stack.stack) == 0
        assert len(stack.min_stack) == 0
    
    def test_single_element_operations(self):
        """Test operations with a single element."""
        stack = MinStack()
        
        # Push single element
        stack.push(5)
        assert stack.top() == 5
        assert stack.getMin() == 5
        
        # Pop single element
        stack.pop()
        
        # Stack should be empty after popping
        with pytest.raises(ValueError):
            stack.top()
        with pytest.raises(ValueError):
            stack.getMin()
    
    def test_leetcode_example(self):
        """Test the exact LeetCode example scenario."""
        stack = MinStack()
        
        # Follow the example sequence
        stack.push(-2)
        stack.push(0)
        stack.push(-3)
        
        assert stack.getMin() == -3
        
        stack.pop()
        assert stack.top() == 0
        assert stack.getMin() == -2
    
    def test_push_multiple_elements(self):
        """Test pushing multiple elements."""
        stack = MinStack()
        
        stack.push(1)
        stack.push(2)
        stack.push(3)
        
        assert stack.top() == 3
        assert stack.getMin() == 1
    
    def test_pop_multiple_elements(self):
        """Test popping multiple elements."""
        stack = MinStack()
        
        stack.push(1)
        stack.push(2)
        stack.push(3)
        
        stack.pop()
        assert stack.top() == 2
        assert stack.getMin() == 1
        
        stack.pop()
        assert stack.top() == 1
        assert stack.getMin() == 1
        
        stack.pop()
        
        # Stack should be empty
        with pytest.raises(ValueError):
            stack.top()
        with pytest.raises(ValueError):
            stack.getMin()
    
    def test_minimum_updates_correctly(self):
        """Test that minimum is updated correctly."""
        stack = MinStack()
        
        # Push decreasing values
        stack.push(5)
        assert stack.getMin() == 5
        
        stack.push(3)
        assert stack.getMin() == 3
        
        stack.push(1)
        assert stack.getMin() == 1
        
        # Pop and check minimum updates
        stack.pop()
        assert stack.getMin() == 3
        
        stack.pop()
        assert stack.getMin() == 5
    
    def test_duplicate_minimums(self):
        """Test handling of duplicate minimum values."""
        stack = MinStack()
        
        stack.push(1)
        stack.push(1)
        stack.push(2)
        
        assert stack.getMin() == 1
        
        stack.pop()  # Remove 2
        assert stack.getMin() == 1
        
        stack.pop()  # Remove one 1
        assert stack.getMin() == 1
        
        stack.pop()  # Remove last 1
        
        with pytest.raises(ValueError):
            stack.getMin()
    
    def test_negative_values(self):
        """Test with negative values."""
        stack = MinStack()
        
        stack.push(-1)
        stack.push(-3)
        stack.push(-2)
        
        assert stack.getMin() == -3
        assert stack.top() == -2
        
        stack.pop()
        assert stack.getMin() == -3
        
        stack.pop()
        assert stack.getMin() == -1
    
    def test_zero_values(self):
        """Test with zero values."""
        stack = MinStack()
        
        stack.push(0)
        stack.push(-1)
        stack.push(0)
        
        assert stack.getMin() == -1
        assert stack.top() == 0
        
        stack.pop()
        assert stack.getMin() == -1
        
        stack.pop()
        assert stack.getMin() == 0
    
    def test_pop_on_empty_stack(self):
        """Test pop operation on empty stack."""
        stack = MinStack()
        
        # Should not raise error
        stack.pop()
        
        # Stack should remain empty
        with pytest.raises(ValueError):
            stack.top()
        with pytest.raises(ValueError):
            stack.getMin()
    
    def test_large_values(self):
        """Test with large values within constraints."""
        stack = MinStack()
        
        max_val = 2**31 - 1
        min_val = -2**31
        
        stack.push(max_val)
        stack.push(min_val)
        
        assert stack.getMin() == min_val
        assert stack.top() == min_val
        
        stack.pop()
        assert stack.getMin() == max_val
        assert stack.top() == max_val


class TestMinStackOptimized:
    """Test suite for the optimized MinStack implementation."""
    
    def test_initialization_optimized(self):
        """Test MinStackOptimized initialization."""
        stack = MinStackOptimized()
        assert len(stack.stack) == 0
        assert stack.min_val is None
    
    def test_single_element_optimized(self):
        """Test optimized implementation with single element."""
        stack = MinStackOptimized()
        
        stack.push(42)
        assert stack.top() == 42
        assert stack.getMin() == 42
        
        stack.pop()
        
        with pytest.raises(ValueError):
            stack.top()
        with pytest.raises(ValueError):
            stack.getMin()
    
    def test_leetcode_example_optimized(self):
        """Test optimized implementation with LeetCode example."""
        stack = MinStackOptimized()
        
        stack.push(-2)
        stack.push(0)
        stack.push(-3)
        
        assert stack.getMin() == -3
        
        stack.pop()
        assert stack.top() == 0
        assert stack.getMin() == -2
    
    def test_encoding_decoding_logic(self):
        """Test the encoding/decoding logic for new minimums."""
        stack = MinStackOptimized()
        
        # Push values where each new value is smaller (triggers encoding)
        stack.push(5)
        assert stack.getMin() == 5
        assert stack.top() == 5
        
        stack.push(3)  # New minimum, should trigger encoding
        assert stack.getMin() == 3
        assert stack.top() == 3
        
        stack.push(1)  # New minimum, should trigger encoding
        assert stack.getMin() == 1
        assert stack.top() == 1
        
        # Pop and verify decoding works
        stack.pop()
        assert stack.getMin() == 3
        assert stack.top() == 3
        
        stack.pop()
        assert stack.getMin() == 5
        assert stack.top() == 5
    
    def test_no_encoding_when_not_minimum(self):
        """Test that values larger than minimum are not encoded."""
        stack = MinStackOptimized()
        
        stack.push(1)
        stack.push(5)  # Larger than minimum
        stack.push(3)  # Larger than minimum
        
        assert stack.getMin() == 1
        assert stack.top() == 3
        
        stack.pop()
        assert stack.top() == 5
        assert stack.getMin() == 1
    
    def test_duplicate_minimums_optimized(self):
        """Test optimized implementation with duplicate minimums."""
        stack = MinStackOptimized()
        
        stack.push(2)
        stack.push(1)
        stack.push(1)  # Duplicate minimum
        
        assert stack.getMin() == 1
        
        stack.pop()
        assert stack.getMin() == 1  # Still 1 due to duplicate
        
        stack.pop()
        assert stack.getMin() == 2
    
    def test_negative_values_optimized(self):
        """Test optimized implementation with negative values."""
        stack = MinStackOptimized()
        
        stack.push(-1)
        stack.push(-5)
        stack.push(-2)
        
        assert stack.getMin() == -5
        assert stack.top() == -2
        
        stack.pop()
        assert stack.getMin() == -5
        assert stack.top() == -5
    
    def test_pop_empty_optimized(self):
        """Test pop on empty optimized stack."""
        stack = MinStackOptimized()
        
        stack.pop()  # Should not raise error
        
        with pytest.raises(ValueError):
            stack.top()
        with pytest.raises(ValueError):
            stack.getMin()


class TestMinStackTuples:
    """Test suite for the tuple-based MinStack implementation."""
    
    def test_initialization_tuples(self):
        """Test MinStackTuples initialization."""
        stack = MinStackTuples()
        assert len(stack.stack) == 0
    
    def test_single_element_tuples(self):
        """Test tuple implementation with single element."""
        stack = MinStackTuples()
        
        stack.push(7)
        assert stack.top() == 7
        assert stack.getMin() == 7
        
        stack.pop()
        
        with pytest.raises(ValueError):
            stack.top()
        with pytest.raises(ValueError):
            stack.getMin()
    
    def test_leetcode_example_tuples(self):
        """Test tuple implementation with LeetCode example."""
        stack = MinStackTuples()
        
        stack.push(-2)
        stack.push(0)
        stack.push(-3)
        
        assert stack.getMin() == -3
        
        stack.pop()
        assert stack.top() == 0
        assert stack.getMin() == -2
    
    def test_tuple_storage_logic(self):
        """Test that tuples store (value, min_so_far) correctly."""
        stack = MinStackTuples()
        
        stack.push(5)
        # Should store (5, 5)
        assert stack.stack[-1] == (5, 5)
        
        stack.push(3)
        # Should store (3, 3)
        assert stack.stack[-1] == (3, 3)
        
        stack.push(7)
        # Should store (7, 3) - value 7, min still 3
        assert stack.stack[-1] == (7, 3)
        
        assert stack.top() == 7
        assert stack.getMin() == 3
    
    def test_minimum_tracking_tuples(self):
        """Test minimum tracking with tuple approach."""
        stack = MinStackTuples()
        
        stack.push(10)
        stack.push(5)
        stack.push(15)
        stack.push(2)
        
        assert stack.getMin() == 2
        
        stack.pop()  # Remove 2
        assert stack.getMin() == 5
        
        stack.pop()  # Remove 15
        assert stack.getMin() == 5
        
        stack.pop()  # Remove 5
        assert stack.getMin() == 10
    
    def test_duplicate_values_tuples(self):
        """Test tuple implementation with duplicate values."""
        stack = MinStackTuples()
        
        stack.push(3)
        stack.push(3)
        stack.push(1)
        stack.push(1)
        
        assert stack.getMin() == 1
        
        stack.pop()
        assert stack.getMin() == 1
        
        stack.pop()
        assert stack.getMin() == 3


class TestBoundaryConditionsAndConstraints:
    """Test boundary conditions and constraint validation."""
    
    def test_constraint_boundaries_all_implementations(self):
        """Test all implementations with constraint boundary values."""
        max_val = 2**31 - 1
        min_val = -2**31
        
        stack_classes = [MinStack, MinStackOptimized, MinStackTuples]
        
        for stack_class in stack_classes:
            stack = stack_class()
            
            # Test with maximum value
            stack.push(max_val)
            assert stack.top() == max_val
            assert stack.getMin() == max_val
            
            # Test with minimum value
            stack.push(min_val)
            assert stack.top() == min_val
            assert stack.getMin() == min_val
            
            # Test boundary values together
            stack.push(0)
            assert stack.getMin() == min_val
            
            stack.pop()  # Remove 0
            stack.pop()  # Remove min_val
            assert stack.getMin() == max_val
    
    def test_maximum_operations_simulation(self):
        """Simulate approaching maximum operations limit."""
        # Test with smaller number for efficiency
        operations_count = 1000
        
        for stack_class in [MinStack, MinStackOptimized, MinStackTuples]:
            stack = stack_class()
            
            # Push many values
            for i in range(operations_count // 4):
                stack.push(i % 100)
            
            # Perform mix of operations
            for i in range(operations_count // 4):
                if i % 3 == 0:
                    stack.getMin()
                elif i % 3 == 1:
                    stack.top()
                else:
                    if len(stack.stack if hasattr(stack, 'stack') else [1]) > 1:
                        stack.pop()
            
            # Verify stack still works
            if hasattr(stack, 'stack') and stack.stack:
                assert stack.top() is not None
                assert stack.getMin() is not None
    
    def test_alternating_min_max_values(self):
        """Test alternating between min and max constraint values."""
        max_val = 2**31 - 1
        min_val = -2**31
        
        for stack_class in [MinStack, MinStackOptimized, MinStackTuples]:
            stack = stack_class()
            
            stack.push(max_val)
            stack.push(min_val)
            stack.push(max_val)
            stack.push(min_val)
            
            assert stack.getMin() == min_val
            assert stack.top() == min_val
            
            stack.pop()
            assert stack.getMin() == min_val
            
            stack.pop()
            assert stack.getMin() == min_val
            
            stack.pop()
            assert stack.getMin() == max_val
    
    def test_zero_boundary_cases(self):
        """Test cases around zero boundary."""
        for stack_class in [MinStack, MinStackOptimized, MinStackTuples]:
            stack = stack_class()
            
            stack.push(-1)
            stack.push(0)
            stack.push(1)
            
            assert stack.getMin() == -1
            
            stack.pop()  # Remove 1
            assert stack.getMin() == -1
            
            stack.pop()  # Remove 0
            assert stack.getMin() == -1
            
            stack.pop()  # Remove -1
            
            with pytest.raises(ValueError):
                stack.getMin()


class TestPerformanceAndComplexity:
    """Test performance characteristics and O(1) time complexity."""
    
    def test_push_performance(self):
        """Test that push operation is O(1)."""
        operations_count = 10000
        
        for stack_class in [MinStack, MinStackOptimized, MinStackTuples]:
            stack = stack_class()
            
            start_time = time.time()
            
            for i in range(operations_count):
                stack.push(i)
            
            end_time = time.time()
            execution_time = end_time - start_time
            
            # Should complete quickly for O(1) operations
            assert execution_time < 1.0, f"{stack_class.__name__} push too slow: {execution_time:.3f}s"
    
    def test_pop_performance(self):
        """Test that pop operation is O(1)."""
        operations_count = 5000
        
        for stack_class in [MinStack, MinStackOptimized, MinStackTuples]:
            stack = stack_class()
            
            # First push elements
            for i in range(operations_count):
                stack.push(i)
            
            start_time = time.time()
            
            for i in range(operations_count):
                stack.pop()
            
            end_time = time.time()
            execution_time = end_time - start_time
            
            assert execution_time < 1.0, f"{stack_class.__name__} pop too slow: {execution_time:.3f}s"
    
    def test_top_performance(self):
        """Test that top operation is O(1)."""
        operations_count = 10000
        
        for stack_class in [MinStack, MinStackOptimized, MinStackTuples]:
            stack = stack_class()
            
            # Push some elements
            for i in range(100):
                stack.push(i)
            
            start_time = time.time()
            
            for i in range(operations_count):
                stack.top()
            
            end_time = time.time()
            execution_time = end_time - start_time
            
            assert execution_time < 0.5, f"{stack_class.__name__} top too slow: {execution_time:.3f}s"
    
    def test_getMin_performance(self):
        """Test that getMin operation is O(1)."""
        operations_count = 10000
        
        for stack_class in [MinStack, MinStackOptimized, MinStackTuples]:
            stack = stack_class()
            
            # Push some elements
            for i in range(100):
                stack.push(i)
            
            start_time = time.time()
            
            for i in range(operations_count):
                stack.getMin()
            
            end_time = time.time()
            execution_time = end_time - start_time
            
            assert execution_time < 0.5, f"{stack_class.__name__} getMin too slow: {execution_time:.3f}s"
    
    def test_mixed_operations_performance(self):
        """Test performance with mixed operations."""
        operations_count = 5000
        
        for stack_class in [MinStack, MinStackOptimized, MinStackTuples]:
            stack = stack_class()
            
            start_time = time.time()
            
            for i in range(operations_count):
                if i % 4 == 0:
                    stack.push(i)
                elif i % 4 == 1 and hasattr(stack, 'stack') and len(getattr(stack, 'stack', [])) > 0:
                    stack.top()
                elif i % 4 == 2 and hasattr(stack, 'stack') and len(getattr(stack, 'stack', [])) > 0:
                    stack.getMin()
                elif i % 4 == 3 and hasattr(stack, 'stack') and len(getattr(stack, 'stack', [])) > 0:
                    stack.pop()
            
            end_time = time.time()
            execution_time = end_time - start_time
            
            assert execution_time < 2.0, f"{stack_class.__name__} mixed operations too slow: {execution_time:.3f}s"


class TestCrossImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.mark.parametrize("operations", [
        # Basic operations
        [("push", [5]), ("push", [3]), ("push", [7]), ("getMin", []), ("top", [])],
        
        # LeetCode example
        [("push", [-2]), ("push", [0]), ("push", [-3]), ("getMin", []), ("pop", []), ("top", []), ("getMin", [])],
        
        # Duplicate values
        [("push", [1]), ("push", [1]), ("push", [2]), ("getMin", []), ("pop", []), ("getMin", [])],
        
        # All decreasing
        [("push", [5]), ("push", [4]), ("push", [3]), ("push", [2]), ("getMin", []), ("pop", []), ("getMin", [])],
        
        # All increasing
        [("push", [1]), ("push", [2]), ("push", [3]), ("push", [4]), ("getMin", []), ("pop", []), ("getMin", [])],
        
        # Mixed positive/negative
        [("push", [-1]), ("push", [1]), ("push", [-2]), ("push", [2]), ("getMin", []), ("top", [])],
        
        # Single element
        [("push", [42]), ("top", []), ("getMin", []), ("pop", [])],
        
        # Complex sequence
        [("push", [10]), ("push", [5]), ("getMin", []), ("push", [15]), ("top", []), 
         ("push", [2]), ("getMin", []), ("pop", []), ("getMin", []), ("pop", []), ("top", [])]
    ])
    def test_all_implementations_consistent(self, operations):
        """Parametrized test ensuring all implementations give identical results."""
        stack_classes = [MinStack, MinStackOptimized, MinStackTuples]
        
        results = {}
        
        for stack_class in stack_classes:
            stack = stack_class()
            class_results = []
            
            for operation in operations:
                method_name = operation[0]
                args = operation[1] if len(operation) > 1 else []
                
                try:
                    if method_name == "push":
                        stack.push(args[0])
                        class_results.append(None)
                    elif method_name == "pop":
                        stack.pop()
                        class_results.append(None)
                    elif method_name == "top":
                        result = stack.top()
                        class_results.append(result)
                    elif method_name == "getMin":
                        result = stack.getMin()
                        class_results.append(result)
                except ValueError as e:
                    class_results.append(f"ValueError: {str(e)}")
            
            results[stack_class.__name__] = class_results
        
        # All implementations should produce the same results
        first_result = list(results.values())[0]
        for class_name, result in results.items():
            assert result == first_result, \
                f"{class_name} produced different result: {result} vs {first_result}"
    
    def test_consistency_with_large_sequence(self):
        """Test consistency with a larger operation sequence."""
        stack_classes = [MinStack, MinStackOptimized, MinStackTuples]
        
        # Create a complex sequence and execute it on first implementation to get expected results
        operations = []
        for i in range(20):  # Reduced size for more manageable testing
            operations.append(("push", [i % 10]))
            if i % 5 == 0 and i > 0:
                operations.append(("getMin", []))
                operations.append(("top", []))
            if i % 7 == 0 and i > 0:
                operations.append(("pop", []))
        
        # Execute on first implementation to get expected results
        reference_stack = stack_classes[0]()
        expected_results = []
        
        for operation in operations:
            method_name = operation[0]
            args = operation[1] if len(operation) > 1 else []
            
            if method_name == "push":
                reference_stack.push(args[0])
                expected_results.append(None)
            elif method_name == "pop":
                reference_stack.pop()
                expected_results.append(None)
            elif method_name == "top":
                result = reference_stack.top()
                expected_results.append(result)
            elif method_name == "getMin":
                result = reference_stack.getMin()
                expected_results.append(result)
        
        # Now test all implementations against these expected results
        for stack_class in stack_classes:
            TestHelperFunctions.validate_stack_state(stack_class, operations, expected_results)


class TestErrorHandlingAndValidation:
    """Test error handling and edge cases."""
    
    def test_empty_stack_errors_all_implementations(self):
        """Test that all implementations handle empty stack errors correctly."""
        stack_classes = [MinStack, MinStackOptimized, MinStackTuples]
        
        for stack_class in stack_classes:
            stack = stack_class()
            
            # top() on empty stack should raise ValueError
            with pytest.raises(ValueError, match="Stack is empty"):
                stack.top()
            
            # getMin() on empty stack should raise ValueError
            with pytest.raises(ValueError, match="Stack is empty"):
                stack.getMin()
            
            # pop() on empty stack should not raise error (based on implementation)
            stack.pop()  # Should complete without error
    
    def test_edge_case_single_operation_cycles(self):
        """Test single operation cycles."""
        stack_classes = [MinStack, MinStackOptimized, MinStackTuples]
        
        for stack_class in stack_classes:
            stack = stack_class()
            
            # Push-pop cycle
            stack.push(10)
            assert stack.top() == 10
            assert stack.getMin() == 10
            stack.pop()
            
            with pytest.raises(ValueError):
                stack.top()
            
            # Another push-pop cycle
            stack.push(-5)
            assert stack.top() == -5
            assert stack.getMin() == -5
            stack.pop()
            
            with pytest.raises(ValueError):
                stack.getMin()
    
    def test_stress_test_with_error_conditions(self):
        """Stress test with potential error conditions."""
        stack_classes = [MinStack, MinStackOptimized, MinStackTuples]
        
        for stack_class in stack_classes:
            stack = stack_class()
            
            # Alternate push and pop to stress the implementation
            for i in range(100):
                stack.push(i)
                if i % 2 == 1:
                    stack.pop()
            
            # Should still have elements
            assert stack.top() >= 0
            assert stack.getMin() >= 0
            
            # Pop all remaining elements
            while True:
                try:
                    stack.pop()
                    if hasattr(stack, 'stack') and not stack.stack:
                        break
                    if not hasattr(stack, 'stack'):
                        # For optimized version, check if min_val is None
                        if hasattr(stack, 'min_val') and stack.min_val is None:
                            break
                except:
                    break
            
            # Should be empty now
            with pytest.raises(ValueError):
                stack.top()
            with pytest.raises(ValueError):
                stack.getMin()
    
    def test_boundary_value_operations(self):
        """Test operations with boundary values."""
        max_val = 2**31 - 1
        min_val = -2**31
        
        stack_classes = [MinStack, MinStackOptimized, MinStackTuples]
        
        for stack_class in stack_classes:
            stack = stack_class()
            
            # Test with extreme values
            stack.push(max_val)
            stack.push(min_val)
            stack.push(0)
            
            assert stack.getMin() == min_val
            assert stack.top() == 0
            
            stack.pop()
            assert stack.top() == min_val
            
            stack.pop()
            assert stack.top() == max_val
            assert stack.getMin() == max_val


class TestComplexScenarios:
    """Test complex real-world scenarios."""
    
    def test_fibonacci_sequence_scenario(self):
        """Test with Fibonacci sequence values."""
        fib_sequence = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
        
        for stack_class in [MinStack, MinStackOptimized, MinStackTuples]:
            stack = stack_class()
            
            # Push Fibonacci numbers
            for num in fib_sequence:
                stack.push(num)
                assert stack.getMin() == 1  # First number is always minimum
            
            # Pop half and verify
            for _ in range(len(fib_sequence) // 2):
                stack.pop()
                assert stack.getMin() == 1
    
    def test_mountain_pattern_scenario(self):
        """Test with mountain pattern (increase then decrease)."""
        mountain = [1, 3, 5, 7, 9, 7, 5, 3, 1]
        
        for stack_class in [MinStack, MinStackOptimized, MinStackTuples]:
            stack = stack_class()
            
            mins = []
            for num in mountain:
                stack.push(num)
                mins.append(stack.getMin())
            
            # Minimum should always be 1 (first element)
            assert all(m == 1 for m in mins)
            
            # Verify top changes correctly
            assert stack.top() == 1
    
    def test_random_operations_scenario(self):
        """Test with pseudo-random operations."""
        import random
        random.seed(42)  # For reproducible tests
        
        for stack_class in [MinStack, MinStackOptimized, MinStackTuples]:
            stack = stack_class()
            
            # Perform 200 random operations
            for i in range(200):
                operation = random.choice(['push', 'pop', 'top', 'getMin'])
                
                if operation == 'push':
                    value = random.randint(-100, 100)
                    stack.push(value)
                elif operation == 'pop':
                    stack.pop()
                elif operation == 'top':
                    try:
                        stack.top()
                    except ValueError:
                        pass  # Empty stack
                elif operation == 'getMin':
                    try:
                        stack.getMin()
                    except ValueError:
                        pass  # Empty stack
            
            # Stack should still be functional
            stack.push(100)
            assert stack.top() == 100


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
