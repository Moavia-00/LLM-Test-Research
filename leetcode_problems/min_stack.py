"""
LeetCode Problem 155: Min Stack
Difficulty: Medium

Design a stack that supports push, pop, top, and retrieving the minimum element in constant time.

Implement the MinStack class:
- MinStack() initializes the stack object.
- void push(int val) pushes the element val onto the stack.
- void pop() removes the element on the top of the stack.
- int top() gets the top element of the stack.
- int getMin() retrieves the minimum element in the stack.

You must implement a solution with O(1) time complexity for each function.

Example 1:
    Input:
    ["MinStack","push","push","push","getMin","pop","top","getMin"]
    [[],[-2],[0],[-3],[],[],[],[]]
    
    Output:
    [null,null,null,null,-3,null,0,-2]
    
    Explanation:
    MinStack minStack = new MinStack();
    minStack.push(-2);
    minStack.push(0);
    minStack.push(-3);
    minStack.getMin(); // return -3
    minStack.pop();
    minStack.top();    // return 0
    minStack.getMin(); // return -2

Constraints:
    - -2^31 <= val <= 2^31 - 1
    - Methods pop, top and getMin operations will always be called on non-empty stacks.
    - At most 3 * 10^4 calls will be made to push, pop, top, and getMin.
"""

from typing import List, Optional


class MinStack:
    """
    Stack with O(1) minimum retrieval using auxiliary stack approach.
    
    Uses two stacks: one for actual values and another for tracking minimums.
    The min_stack keeps track of the minimum value at each level.
    """
    
    def __init__(self):
        """Initialize the stack data structures."""
        self.stack: List[int] = []
        self.min_stack: List[int] = []
    
    def push(self, val: int) -> None:
        """
        Push element onto stack and update minimum tracking.
        
        Time complexity: O(1)
        
        Args:
            val: Value to push onto the stack
        """
        self.stack.append(val)
        
        # Update minimum stack
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)
    
    def pop(self) -> None:
        """
        Remove top element from stack and update minimum tracking.
        
        Time complexity: O(1)
        """
        if not self.stack:
            return
        
        popped = self.stack.pop()
        
        # Update minimum stack if necessary
        if self.min_stack and popped == self.min_stack[-1]:
            self.min_stack.pop()
    
    def top(self) -> int:
        """
        Get the top element of the stack.
        
        Time complexity: O(1)
        
        Returns:
            Top element of the stack
        """
        if self.stack:
            return self.stack[-1]
        raise ValueError("Stack is empty")
    
    def getMin(self) -> int:
        """
        Retrieve the minimum element in the stack.
        
        Time complexity: O(1)
        
        Returns:
            Minimum element in the stack
        """
        if self.min_stack:
            return self.min_stack[-1]
        raise ValueError("Stack is empty")


class MinStackOptimized:
    """
    Space-optimized version using single stack with encoding technique.
    
    Stores the difference between current value and minimum when pushing.
    This allows us to track the minimum without an auxiliary stack.
    """
    
    def __init__(self):
        """Initialize the optimized stack."""
        self.stack: List[int] = []
        self.min_val: Optional[int] = None
    
    def push(self, val: int) -> None:
        """
        Push element using encoding technique.
        
        Args:
            val: Value to push onto the stack
        """
        if not self.stack:
            self.stack.append(val)
            self.min_val = val
        else:
            if val < self.min_val:
                # Store encoded value: 2*val - min_val
                self.stack.append(2 * val - self.min_val)
                self.min_val = val
            else:
                self.stack.append(val)
    
    def pop(self) -> None:
        """
        Pop element and decode if necessary.
        """
        if not self.stack:
            return
        
        top = self.stack.pop()
        
        if self.min_val is not None and top < self.min_val:
            # Decode the previous minimum
            self.min_val = 2 * self.min_val - top
        
        if not self.stack:
            self.min_val = None
    
    def top(self) -> int:
        """
        Get top element, decoding if necessary.
        
        Returns:
            Top element of the stack
        """
        if not self.stack:
            raise ValueError("Stack is empty")
        
        top = self.stack[-1]
        
        if self.min_val is not None and top < self.min_val:
            return self.min_val
        
        return top
    
    def getMin(self) -> int:
        """
        Get minimum element.
        
        Returns:
            Minimum element in the stack
        """
        if self.min_val is None:
            raise ValueError("Stack is empty")
        
        return self.min_val


class MinStackTuples:
    """
    Alternative implementation using tuples to store (value, min_so_far).
    
    Each stack entry contains both the value and the minimum value
    at the time of insertion.
    """
    
    def __init__(self):
        """Initialize stack with tuples."""
        self.stack: List[tuple[int, int]] = []
    
    def push(self, val: int) -> None:
        """
        Push value along with current minimum.
        
        Args:
            val: Value to push onto the stack
        """
        current_min = val
        if self.stack:
            current_min = min(val, self.stack[-1][1])
        
        self.stack.append((val, current_min))
    
    def pop(self) -> None:
        """Remove top element."""
        if self.stack:
            self.stack.pop()
    
    def top(self) -> int:
        """
        Get top element value.
        
        Returns:
            Top element of the stack
        """
        if self.stack:
            return self.stack[-1][0]
        raise ValueError("Stack is empty")
    
    def getMin(self) -> int:
        """
        Get minimum element.
        
        Returns:
            Minimum element in the stack
        """
        if self.stack:
            return self.stack[-1][1]
        raise ValueError("Stack is empty")
