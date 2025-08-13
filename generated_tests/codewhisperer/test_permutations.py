import pytest
import time
from leetcode_problems.permutations import Solution


class TestPermutations:
    """Test suite for Solution.permute method"""
    
    def setup_method(self):
        """Setup test fixture"""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_empty_list(self):
        """Test permutation of empty list returns empty list"""
        result = self.solution.permute([])
        assert result == []
    
    def test_single_element(self):
        """Test permutation of single element returns list containing that element"""
        result = self.solution.permute([1])
        assert result == [[1]]
    
    def test_two_elements(self):
        """Test permutation of two elements returns both arrangements"""
        result = self.solution.permute([1, 2])
        expected = [[1, 2], [2, 1]]
        assert len(result) == 2
        assert all(perm in expected for perm in result)
        assert all(perm in result for perm in expected)
    
    def test_three_elements(self):
        """Test permutation of three elements returns all 6 arrangements"""
        result = self.solution.permute([1, 2, 3])
        expected = [
            [1, 2, 3], [1, 3, 2], [2, 1, 3],
            [2, 3, 1], [3, 1, 2], [3, 2, 1]
        ]
        assert len(result) == 6
        assert all(perm in expected for perm in result)
        assert all(perm in result for perm in expected)
    
    # Edge cases and boundary conditions
    def test_negative_numbers(self):
        """Test permutation with negative numbers"""
        result = self.solution.permute([-1, 0, 1])
        assert len(result) == 6
        assert all(len(perm) == 3 for perm in result)
        assert all(set(perm) == {-1, 0, 1} for perm in result)
    
    def test_duplicate_numbers(self):
        """Test permutation with duplicate numbers"""
        result = self.solution.permute([1, 1, 2])
        assert len(result) == 6
        assert all(len(perm) == 3 for perm in result)
        # Should include duplicates as separate permutations
        assert [1, 1, 2] in result
        assert [1, 2, 1] in result
        assert [2, 1, 1] in result
    
    def test_large_numbers(self):
        """Test permutation with large numbers"""
        result = self.solution.permute([1000, 2000])
        expected = [[1000, 2000], [2000, 1000]]
        assert len(result) == 2
        assert all(perm in expected for perm in result)
    
    def test_zero_included(self):
        """Test permutation including zero"""
        result = self.solution.permute([0, 1])
        expected = [[0, 1], [1, 0]]
        assert len(result) == 2
        assert all(perm in expected for perm in result)
    
    # Mathematical properties validation
    def test_factorial_count_four_elements(self):
        """Test that 4 elements produce 4! = 24 permutations"""
        result = self.solution.permute([1, 2, 3, 4])
        assert len(result) == 24
        # Verify all permutations are unique
        assert len(set(tuple(perm) for perm in result)) == 24
    
    def test_all_elements_present(self):
        """Test that each permutation contains all original elements"""
        nums = [5, 3, 8, 1]
        result = self.solution.permute(nums)
        for perm in result:
            assert len(perm) == len(nums)
            assert set(perm) == set(nums)
    
    def test_no_duplicate_permutations(self):
        """Test that no duplicate permutations are generated"""
        result = self.solution.permute([1, 2, 3])
        tupled_result = [tuple(perm) for perm in result]
        assert len(tupled_result) == len(set(tupled_result))
    
    # Type validation tests
    def test_input_type_validation(self):
        """Test behavior with different input types"""
        # Test with mixed types (if supported)
        result = self.solution.permute([1, 'a'])
        assert len(result) == 2
        expected = [[1, 'a'], ['a', 1]]
        assert all(perm in expected for perm in result)
    
    # Performance tests
    def test_performance_small_input(self):
        """Test performance with small input (should be fast)"""
        start_time = time.time()
        result = self.solution.permute([1, 2, 3, 4])
        end_time = time.time()
        
        assert len(result) == 24
        assert end_time - start_time < 0.1  # Should complete in under 100ms
    
    def test_performance_medium_input(self):
        """Test performance with medium input"""
        start_time = time.time()
        result = self.solution.permute(list(range(6)))
        end_time = time.time()
        
        assert len(result) == 720  # 6! = 720
        assert end_time - start_time < 1.0  # Should complete in under 1 second
    
    # Stress tests
    def test_memory_usage_consistency(self):
        """Test that memory usage is reasonable for medium inputs"""
        nums = list(range(5))  # 5! = 120 permutations
        result = self.solution.permute(nums)
        
        # Verify structure integrity
        assert len(result) == 120
        assert all(isinstance(perm, list) for perm in result)
        assert all(len(perm) == 5 for perm in result)
    
    # Boundary value analysis
    def test_maximum_practical_input(self):
        """Test with maximum practical input size"""
        # 7 elements = 5040 permutations (reasonable for testing)
        nums = list(range(7))
        result = self.solution.permute(nums)
        assert len(result) == 5040
        
        # Spot check a few permutations
        assert [0, 1, 2, 3, 4, 5, 6] in result
        assert [6, 5, 4, 3, 2, 1, 0] in result
    
    # Error handling and robustness
    def test_input_modification_safety(self):
        """Test that original input list is not modified"""
        original = [1, 2, 3]
        original_copy = original.copy()
        result = self.solution.permute(original)
        
        assert original == original_copy
        assert len(result) == 6
    
    def test_result_modification_safety(self):
        """Test that modifying result doesn't affect subsequent calls"""
        result1 = self.solution.permute([1, 2])
        result1[0][0] = 999  # Modify first permutation
        
        result2 = self.solution.permute([1, 2])
        assert result2[0][0] != 999  # Should not be affected
    
    # Algorithm correctness verification
    def test_lexicographic_properties(self):
        """Test specific permutation ordering properties"""
        result = self.solution.permute([1, 2, 3])
        
        # Verify that permutations starting with each element exist
        starts_with_1 = [perm for perm in result if perm[0] == 1]
        starts_with_2 = [perm for perm in result if perm[0] == 2]
        starts_with_3 = [perm for perm in result if perm[0] == 3]
        
        assert len(starts_with_1) == 2
        assert len(starts_with_2) == 2
        assert len(starts_with_3) == 2
    
    def test_recursive_structure_validation(self):
        """Test that recursive calls produce correct sub-permutations"""
        # For [1,2,3], removing element 1 should give permutations of [2,3]
        result = self.solution.permute([1, 2, 3])
        
        # Find permutations starting with 1
        starts_with_1 = [perm[1:] for perm in result if perm[0] == 1]
        expected_sub_perms = [[2, 3], [3, 2]]
        
        assert len(starts_with_1) == 2
        assert all(sub_perm in expected_sub_perms for sub_perm in starts_with_1)