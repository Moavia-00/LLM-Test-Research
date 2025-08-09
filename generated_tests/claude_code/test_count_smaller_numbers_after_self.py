import pytest
import time
from leetcode_problems.count_smaller_numbers_after_self import Solution, TreeNode


class TestTreeNode:
    """Test cases for TreeNode class"""
    
    def test_tree_node_initialization(self):
        """Test TreeNode is initialized correctly with default values"""
        node = TreeNode(5)
        assert node.val == 5
        assert node.count == 1
        assert node.left is None
        assert node.right is None
    
    def test_tree_node_with_negative_value(self):
        """Test TreeNode can handle negative values"""
        node = TreeNode(-10)
        assert node.val == -10
        assert node.count == 1
    
    def test_tree_node_with_zero_value(self):
        """Test TreeNode can handle zero value"""
        node = TreeNode(0)
        assert node.val == 0
        assert node.count == 1


class TestCountSmaller:
    """Test cases for countSmaller method"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_empty_array(self):
        """Test empty array returns empty list"""
        result = self.solution.countSmaller([])
        assert result == []
    
    def test_single_element_array(self):
        """Test single element array returns [0]"""
        result = self.solution.countSmaller([5])
        assert result == [0]
    
    def test_two_element_ascending(self):
        """Test two elements in ascending order"""
        result = self.solution.countSmaller([1, 2])
        assert result == [0, 0]
    
    def test_two_element_descending(self):
        """Test two elements in descending order"""
        result = self.solution.countSmaller([2, 1])
        assert result == [1, 0]
    
    def test_two_identical_elements(self):
        """Test two identical elements"""
        result = self.solution.countSmaller([1, 1])
        assert result == [0, 0]
    
    def test_basic_example_from_problem(self):
        """Test the basic example from LeetCode problem"""
        result = self.solution.countSmaller([5, 2, 6, 1])
        assert result == [2, 1, 1, 0]
    
    def test_ascending_sequence(self):
        """Test strictly ascending sequence"""
        result = self.solution.countSmaller([1, 2, 3, 4, 5])
        assert result == [0, 0, 0, 0, 0]
    
    def test_descending_sequence(self):
        """Test strictly descending sequence"""
        result = self.solution.countSmaller([5, 4, 3, 2, 1])
        assert result == [4, 3, 2, 1, 0]
    
    def test_all_identical_elements(self):
        """Test array with all identical elements"""
        result = self.solution.countSmaller([3, 3, 3, 3])
        assert result == [0, 0, 0, 0]
    
    def test_with_negative_numbers(self):
        """Test array containing negative numbers"""
        result = self.solution.countSmaller([-1, -3, 2, 0])
        assert result == [1, 0, 1, 0]
    
    def test_all_negative_numbers(self):
        """Test array with all negative numbers"""
        result = self.solution.countSmaller([-5, -2, -8, -1])
        assert result == [1, 1, 0, 0]
    
    def test_mixed_positive_negative_zero(self):
        """Test array with mix of positive, negative, and zero"""
        result = self.solution.countSmaller([0, -1, 1, -2, 2])
        assert result == [2, 1, 1, 0, 0]
    
    def test_with_duplicates_scattered(self):
        """Test array with duplicates scattered throughout"""
        result = self.solution.countSmaller([3, 1, 3, 1, 3])
        assert result == [2, 0, 1, 0, 0]
    
    def test_large_numbers(self):
        """Test with large integer values"""
        result = self.solution.countSmaller([1000000, 500000, 750000])
        assert result == [2, 0, 0]
    
    def test_extreme_values(self):
        """Test with extreme integer values"""
        result = self.solution.countSmaller([2147483647, -2147483648, 0])
        assert result == [2, 0, 0]


class TestInsertNodeMethod:
    """Test cases for insertNode method"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_insert_smaller_value_creates_left_child(self):
        """Test inserting smaller value creates left child"""
        root = TreeNode(5)
        count = self.solution.insertNode(root, 3)
        assert count == 0
        assert root.left is not None
        assert root.left.val == 3
        assert root.count == 2
    
    def test_insert_larger_value_creates_right_child(self):
        """Test inserting larger value creates right child"""
        root = TreeNode(5)
        count = self.solution.insertNode(root, 7)
        assert count == 1
        assert root.right is not None
        assert root.right.val == 7
        assert root.count == 1
    
    def test_insert_equal_value_goes_left(self):
        """Test inserting equal value goes to left subtree"""
        root = TreeNode(5)
        count = self.solution.insertNode(root, 5)
        assert count == 0
        assert root.left is not None
        assert root.left.val == 5
        assert root.count == 2
    
    def test_insert_multiple_values_builds_tree(self):
        """Test inserting multiple values builds correct tree structure"""
        root = TreeNode(5)
        
        # Insert 3 (goes left)
        count1 = self.solution.insertNode(root, 3)
        assert count1 == 0
        assert root.count == 2
        
        # Insert 7 (goes right)
        count2 = self.solution.insertNode(root, 7)
        assert count2 == 2
        assert root.count == 2
        
        # Insert 1 (goes left of 3)
        count3 = self.solution.insertNode(root, 1)
        assert count3 == 0
        assert root.count == 3
        assert root.left.count == 2


class TestEdgeCasesComprehensive:
    """Comprehensive edge case testing"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_alternating_high_low_pattern(self):
        """Test alternating high-low pattern"""
        result = self.solution.countSmaller([10, 1, 9, 2, 8, 3])
        assert result == [5, 0, 3, 0, 1, 0]
    
    def test_plateau_pattern(self):
        """Test plateau pattern with identical values in middle"""
        result = self.solution.countSmaller([1, 5, 5, 5, 2])
        assert result == [0, 1, 1, 1, 0]
    
    def test_reverse_sorted_with_duplicates(self):
        """Test reverse sorted array with duplicates"""
        result = self.solution.countSmaller([5, 5, 3, 3, 1, 1])
        assert result == [4, 4, 2, 2, 0, 0]
    
    def test_mountain_pattern(self):
        """Test mountain pattern (increase then decrease)"""
        result = self.solution.countSmaller([1, 3, 5, 4, 2])
        assert result == [0, 1, 2, 1, 0]
    
    def test_valley_pattern(self):
        """Test valley pattern (decrease then increase)"""
        result = self.solution.countSmaller([5, 3, 1, 2, 4])
        assert result == [4, 2, 0, 0, 0]


class TestPerformanceConsiderations:
    """Performance and stress testing"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_medium_size_array_performance(self):
        """Test performance with medium-sized array (100 elements)"""
        nums = list(range(100, 0, -1))  # Worst case: descending order
        start_time = time.time()
        result = self.solution.countSmaller(nums)
        end_time = time.time()
        
        # Verify correctness
        expected = list(range(99, -1, -1))
        assert result == expected
        
        # Performance should complete in reasonable time
        assert end_time - start_time < 1.0  # Should complete within 1 second
    
    def test_large_array_performance(self):
        """Test performance with larger array (1000 elements)"""
        nums = list(range(1000, 0, -1))  # Worst case: descending order
        start_time = time.time()
        result = self.solution.countSmaller(nums)
        end_time = time.time()
        
        # Verify correctness for first few and last few elements
        assert result[0] == 999
        assert result[1] == 998
        assert result[-2] == 1
        assert result[-1] == 0
        assert len(result) == 1000
        
        # Performance should complete in reasonable time
        assert end_time - start_time < 5.0  # Should complete within 5 seconds
    
    def test_balanced_tree_performance(self):
        """Test performance with input that creates balanced tree"""
        # Create array that should result in relatively balanced BST
        nums = [500, 250, 750, 125, 375, 625, 875, 62, 187, 312, 437, 562, 687, 812, 937]
        start_time = time.time()
        result = self.solution.countSmaller(nums)
        end_time = time.time()
        
        # Should complete quickly with balanced tree
        assert end_time - start_time < 0.1
        assert len(result) == len(nums)
    
    def test_skewed_tree_performance(self):
        """Test performance with input that creates skewed tree (worst case)"""
        nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]  # Creates right-skewed tree
        start_time = time.time()
        result = self.solution.countSmaller(nums)
        end_time = time.time()
        
        # Verify correctness
        expected = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        assert result == expected
        
        # Should still complete in reasonable time
        assert end_time - start_time < 0.1


class TestBoundaryConditions:
    """Test boundary and limit conditions"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_minimum_integer_value(self):
        """Test with minimum integer value"""
        result = self.solution.countSmaller([-2147483648, 0, 2147483647])
        assert result == [0, 0, 0]
    
    def test_maximum_integer_value(self):
        """Test with maximum integer value"""
        result = self.solution.countSmaller([2147483647, 0, -2147483648])
        assert result == [2, 1, 0]
    
    def test_zero_boundary_cases(self):
        """Test various cases around zero"""
        result = self.solution.countSmaller([0, 0, 0])
        assert result == [0, 0, 0]
        
        result = self.solution.countSmaller([-1, 0, 1])
        assert result == [0, 0, 0]
        
        result = self.solution.countSmaller([1, 0, -1])
        assert result == [2, 1, 0]
    
    def test_three_element_all_permutations(self):
        """Test all permutations of three distinct elements"""
        # [1, 2, 3]
        assert self.solution.countSmaller([1, 2, 3]) == [0, 0, 0]
        # [1, 3, 2]
        assert self.solution.countSmaller([1, 3, 2]) == [0, 1, 0]
        # [2, 1, 3]
        assert self.solution.countSmaller([2, 1, 3]) == [1, 0, 0]
        # [2, 3, 1]
        assert self.solution.countSmaller([2, 3, 1]) == [1, 1, 0]
        # [3, 1, 2]
        assert self.solution.countSmaller([3, 1, 2]) == [2, 0, 0]
        # [3, 2, 1]
        assert self.solution.countSmaller([3, 2, 1]) == [2, 1, 0]


class TestErrorHandlingAndRobustness:
    """Test error handling and robustness"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_none_input_handling(self):
        """Test that method handles None input gracefully"""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.countSmaller(None)
    
    def test_non_list_input_handling(self):
        """Test that method handles non-list input"""
        # The implementation treats strings as iterables, so it processes each character
        result = self.solution.countSmaller("test")
        assert isinstance(result, list)
        assert len(result) == 4
    
    def test_non_integer_elements_handling(self):
        """Test that method handles non-integer elements"""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.countSmaller([1, "2", 3])
    
    def test_float_elements_handling(self):
        """Test behavior with float elements (if supported)"""
        # This might work or raise an error depending on implementation
        try:
            result = self.solution.countSmaller([1.5, 2.5, 1.0])
            # If it works, verify the result makes sense
            assert len(result) == 3
        except (TypeError, AttributeError):
            # If it doesn't work, that's also acceptable
            pass


# Parametrized tests for systematic testing
class TestParametrized:
    """Parametrized tests for systematic coverage"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    @pytest.mark.parametrize("nums,expected", [
        ([5, 2, 6, 1], [2, 1, 1, 0]),
        ([1, 2, 3], [0, 0, 0]),
        ([3, 2, 1], [2, 1, 0]),
        ([1, 1, 1], [0, 0, 0]),
        ([5], [0]),
        ([], []),
        ([-1, -1], [0, 0]),
        ([0, 0], [0, 0]),
        ([1, 0, -1], [2, 1, 0]),
    ])
    def test_various_inputs_systematically(self, nums, expected):
        """Test various inputs systematically using parametrization"""
        result = self.solution.countSmaller(nums)
        assert result == expected
    
    @pytest.mark.parametrize("size", [1, 2, 3, 5, 10, 20, 50])
    def test_array_sizes_systematically(self, size):
        """Test various array sizes systematically"""
        nums = list(range(size, 0, -1))  # Descending order
        result = self.solution.countSmaller(nums)
        expected = list(range(size - 1, -1, -1))
        assert result == expected
        assert len(result) == size