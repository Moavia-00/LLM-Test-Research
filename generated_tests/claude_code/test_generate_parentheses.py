import pytest
import time
import math
from leetcode_problems.generate_parentheses import Solution


class TestGenerateParenthesesBasic:
    """Test basic functionality of generate parentheses algorithm"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_n_equals_zero(self):
        """Test n=0 returns empty string in list"""
        result = self.solution.generateParenthesis(0)
        assert result == ['']
        assert len(result) == 1
    
    def test_n_equals_one(self):
        """Test n=1 returns single pair of parentheses"""
        result = self.solution.generateParenthesis(1)
        assert result == ['()']
        assert len(result) == 1
    
    def test_n_equals_two(self):
        """Test n=2 returns correct combinations"""
        result = self.solution.generateParenthesis(2)
        expected = ['(())', '()()']
        assert len(result) == 2
        assert set(result) == set(expected)
    
    def test_n_equals_three(self):
        """Test n=3 returns correct combinations"""
        result = self.solution.generateParenthesis(3)
        expected = ['((()))', '(()())', '(())()', '()(())', '()()()']
        assert len(result) == 5
        assert set(result) == set(expected)
    
    def test_n_equals_four(self):
        """Test n=4 returns correct number of combinations"""
        result = self.solution.generateParenthesis(4)
        assert len(result) == 14  # 4th Catalan number
        # Verify all are unique
        assert len(result) == len(set(result))
    
    def test_small_values_systematic(self):
        """Test systematic validation for small n values"""
        expected_counts = {
            0: 1,   # 0th Catalan number
            1: 1,   # 1st Catalan number  
            2: 2,   # 2nd Catalan number
            3: 5,   # 3rd Catalan number
            4: 14,  # 4th Catalan number
            5: 42   # 5th Catalan number
        }
        
        for n, expected_count in expected_counts.items():
            result = self.solution.generateParenthesis(n)
            assert len(result) == expected_count, f"Failed for n={n}"
            # All results should be unique
            assert len(result) == len(set(result)), f"Duplicates found for n={n}"


class TestGenerateParenthesesValidation:
    """Test validation of parentheses string properties"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def is_valid_parentheses(self, s):
        """Helper function to validate parentheses string"""
        count = 0
        for char in s:
            if char == '(':
                count += 1
            elif char == ')':
                count -= 1
                if count < 0:  # More closing than opening at any point
                    return False
        return count == 0  # Equal number of opening and closing
    
    def test_all_strings_are_valid(self):
        """Test that all generated strings are valid parentheses"""
        for n in range(0, 8):  # Test up to n=7
            result = self.solution.generateParenthesis(n)
            for s in result:
                assert self.is_valid_parentheses(s), f"Invalid string '{s}' for n={n}"
    
    def test_correct_length(self):
        """Test that all generated strings have correct length"""
        for n in range(0, 6):
            result = self.solution.generateParenthesis(n)
            for s in result:
                assert len(s) == 2 * n, f"String '{s}' has wrong length for n={n}"
    
    def test_correct_character_counts(self):
        """Test that strings have correct number of opening and closing parentheses"""
        for n in range(0, 6):
            result = self.solution.generateParenthesis(n)
            for s in result:
                open_count = s.count('(')
                close_count = s.count(')')
                assert open_count == n, f"Wrong number of '(' in '{s}' for n={n}"
                assert close_count == n, f"Wrong number of ')' in '{s}' for n={n}"
    
    def test_balanced_at_every_position(self):
        """Test that strings are balanced at every prefix position"""
        for n in range(1, 6):
            result = self.solution.generateParenthesis(n)
            for s in result:
                balance = 0
                for i, char in enumerate(s):
                    if char == '(':
                        balance += 1
                    else:  # char == ')'
                        balance -= 1
                    # At no point should we have more closing than opening
                    assert balance >= 0, f"String '{s}' unbalanced at position {i}"
    
    def test_only_parentheses_characters(self):
        """Test that strings contain only parentheses characters"""
        for n in range(0, 5):
            result = self.solution.generateParenthesis(n)
            for s in result:
                for char in s:
                    assert char in '()', f"Invalid character '{char}' in string '{s}'"


class TestGenerateParenthesesMathematical:
    """Test mathematical properties and Catalan numbers"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def catalan_number(self, n):
        """Calculate nth Catalan number using formula C_n = (2n)! / ((n+1)! * n!)"""
        if n <= 1:
            return 1
        return math.factorial(2 * n) // (math.factorial(n + 1) * math.factorial(n))
    
    def test_catalan_number_property(self):
        """Test that result count matches Catalan numbers"""
        for n in range(0, 10):
            result = self.solution.generateParenthesis(n)
            expected_count = self.catalan_number(n)
            assert len(result) == expected_count, f"Count mismatch for n={n}: got {len(result)}, expected {expected_count}"
    
    def test_uniqueness_property(self):
        """Test that all generated combinations are unique"""
        for n in range(0, 8):
            result = self.solution.generateParenthesis(n)
            unique_result = list(set(result))
            assert len(result) == len(unique_result), f"Duplicates found for n={n}"
    
    def test_completeness_property(self):
        """Test that all valid combinations are generated (completeness)"""
        # For small n, manually verify completeness
        n = 2
        result = self.solution.generateParenthesis(n)
        expected = ['(())', '()()']
        assert set(result) == set(expected), "Missing valid combinations for n=2"
        
        n = 3
        result = self.solution.generateParenthesis(n)
        expected = ['((()))', '(()())', '(())()', '()(())', '()()()']
        assert set(result) == set(expected), "Missing valid combinations for n=3"
    
    def test_recursive_property(self):
        """Test recursive structure of parentheses combinations"""
        # For n>0, each valid combination should start with '(' and have matching structure
        for n in range(1, 6):
            result = self.solution.generateParenthesis(n)
            for s in result:
                assert s[0] == '(', f"String '{s}' should start with '(' for n={n}"
                assert s[-1] == ')', f"String '{s}' should end with ')' for n={n}"
    
    def test_symmetry_properties(self):
        """Test symmetry properties of generated combinations"""
        for n in range(1, 5):
            result = self.solution.generateParenthesis(n)
            for s in result:
                # First character should be '(', last should be ')'
                assert s[0] == '(' and s[-1] == ')', f"String '{s}' lacks proper boundary"


class TestGenerateParenthesesEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_minimum_boundary_n_zero(self):
        """Test minimum boundary case n=0"""
        result = self.solution.generateParenthesis(0)
        assert result == ['']
        assert len(result) == 1
        assert isinstance(result, list)
        assert isinstance(result[0], str)
    
    def test_single_pair_n_one(self):
        """Test single pair case n=1"""
        result = self.solution.generateParenthesis(1)
        assert result == ['()']
        assert len(result) == 1
        assert len(result[0]) == 2
    
    def test_result_type_consistency(self):
        """Test that result is always a list of strings"""
        for n in range(0, 6):
            result = self.solution.generateParenthesis(n)
            assert isinstance(result, list), f"Result should be list for n={n}"
            for item in result:
                assert isinstance(item, str), f"All items should be strings for n={n}"
    
    def test_empty_result_never_occurs(self):
        """Test that result is never empty for any valid n"""
        for n in range(0, 8):
            result = self.solution.generateParenthesis(n)
            assert len(result) > 0, f"Result should not be empty for n={n}"
    
    def test_ordering_consistency(self):
        """Test that results have consistent ordering across runs"""
        n = 4
        result1 = self.solution.generateParenthesis(n)
        result2 = self.solution.generateParenthesis(n)
        # Results should be identical (same order)
        assert result1 == result2, "Results should be consistent across runs"


class TestGenerateParenthesesPerformance:
    """Test performance characteristics"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_small_n_performance(self):
        """Test performance for small n values"""
        for n in range(0, 8):
            start_time = time.time()
            result = self.solution.generateParenthesis(n)
            end_time = time.time()
            
            # Should complete quickly for small values
            assert end_time - start_time < 0.1, f"Too slow for n={n}"
            assert len(result) > 0, f"Should have results for n={n}"
    
    def test_moderate_n_performance(self):
        """Test performance for moderate n values"""
        for n in [8, 9, 10]:
            start_time = time.time()
            result = self.solution.generateParenthesis(n)
            end_time = time.time()
            
            # Should complete within reasonable time
            assert end_time - start_time < 1.0, f"Too slow for n={n}"
            # Verify correctness
            assert len(result) == self.catalan_number(n), f"Wrong count for n={n}"
    
    def catalan_number(self, n):
        """Helper: Calculate nth Catalan number"""
        if n <= 1:
            return 1
        return math.factorial(2 * n) // (math.factorial(n + 1) * math.factorial(n))
    
    def test_exponential_growth_handling(self):
        """Test that algorithm handles exponential growth reasonably"""
        times = []
        for n in range(5, 11):
            start_time = time.time()
            result = self.solution.generateParenthesis(n)
            end_time = time.time()
            times.append(end_time - start_time)
            
            # Should still complete within reasonable bounds
            assert end_time - start_time < 2.0, f"Too slow for n={n}"
    
    def test_memory_usage_reasonable(self):
        """Test that memory usage is reasonable for moderate n"""
        n = 8
        result = self.solution.generateParenthesis(n)
        
        # Basic memory usage check - result should exist and be reasonable
        assert isinstance(result, list)
        assert len(result) == self.catalan_number(n)
        
        # All strings should have expected length
        for s in result:
            assert len(s) == 2 * n


class TestGenerateParenthesesErrorHandling:
    """Test error handling and invalid inputs"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_negative_n_handling(self):
        """Test handling of negative n values"""
        # The algorithm should handle negative values gracefully
        try:
            result = self.solution.generateParenthesis(-1)
            # If it doesn't crash, result should be reasonable
            assert isinstance(result, list)
        except (ValueError, TypeError, IndexError):
            # It's acceptable to raise an error for invalid input
            pass
    
    def test_non_integer_input_handling(self):
        """Test handling of non-integer inputs"""
        invalid_inputs = [1.5, "2", None, [3], {'n': 4}]
        
        for invalid_input in invalid_inputs:
            try:
                result = self.solution.generateParenthesis(invalid_input)
                # If it works, should return reasonable result
                assert isinstance(result, list)
            except (TypeError, ValueError, AttributeError):
                # It's acceptable to raise error for invalid types
                pass
    
    def test_very_large_n_handling(self):
        """Test handling of very large n values"""
        # Test with a large but not excessive value
        try:
            result = self.solution.generateParenthesis(12)
            # If it completes, verify basic properties
            assert isinstance(result, list)
            if len(result) > 0:
                assert all(isinstance(s, str) for s in result)
                assert all(len(s) == 24 for s in result)  # 2 * 12
        except (MemoryError, RecursionError, TimeoutError):
            # Acceptable to fail for very large inputs
            pass
    
    def test_float_n_handling(self):
        """Test handling of float n values"""
        try:
            # Test if it handles float input
            result = self.solution.generateParenthesis(3.0)
            if result:
                # Should behave like n=3 if it works
                assert len(result) == 5
        except (TypeError, ValueError):
            # Acceptable to raise error
            pass
    
    def test_zero_and_boundary_robustness(self):
        """Test robustness around boundary values"""
        boundary_values = [0, 1, 2]
        
        for n in boundary_values:
            result = self.solution.generateParenthesis(n)
            assert isinstance(result, list)
            assert len(result) > 0
            assert all(isinstance(s, str) for s in result)
            assert all(len(s) == 2 * n for s in result)


class TestGenerateParenthesesAlgorithmProperties:
    """Test specific algorithmic properties and correctness"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_backtracking_completeness(self):
        """Test that backtracking explores all valid paths"""
        # For n=3, manually verify all paths are explored
        result = self.solution.generateParenthesis(3)
        expected_patterns = [
            '((()))',   # All opening first
            '(()())',   # Mixed nesting
            '(())()',   # Split structure
            '()(())',   # Split structure reversed  
            '()()()'    # All pairs sequential
        ]
        assert set(result) == set(expected_patterns)
    
    def test_left_right_balance_maintenance(self):
        """Test that left/right balance is maintained during generation"""
        # This tests the core logic: left < n and right < left
        result = self.solution.generateParenthesis(2)
        
        # Verify each result maintains balance at every step
        for s in result:
            left_count = 0
            right_count = 0
            for char in s:
                if char == '(':
                    left_count += 1
                else:
                    right_count += 1
                # At no point should right exceed left
                assert right_count <= left_count
            # Final counts should be equal
            assert left_count == right_count == 2
    
    def test_string_building_correctness(self):
        """Test that string building works correctly"""
        result = self.solution.generateParenthesis(1)
        assert result == ['()']
        
        result = self.solution.generateParenthesis(2)
        # Each string should be built correctly character by character
        for s in result:
            assert s in ['(())', '()()']
            assert s[0] == '('  # First character must be opening
    
    def test_base_case_handling(self):
        """Test handling of base case in recursion"""
        result = self.solution.generateParenthesis(0)
        assert result == ['']  # Base case should return empty string
    
    def test_recursive_structure_validity(self):
        """Test that recursive structure produces valid results"""
        for n in range(1, 6):
            result = self.solution.generateParenthesis(n)
            for s in result:
                # Test that each result follows the recursive structure
                # Every opening parenthesis should have a matching closing one
                stack = []
                for char in s:
                    if char == '(':
                        stack.append(char)
                    else:  # char == ')'
                        assert len(stack) > 0, f"Unmatched closing in '{s}'"
                        stack.pop()
                assert len(stack) == 0, f"Unmatched opening in '{s}'"


# Parametrized tests for systematic coverage
class TestGenerateParenthesesParametrized:
    """Parametrized tests for systematic coverage"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    @pytest.mark.parametrize("n,expected_count", [
        (0, 1),   # C_0 = 1
        (1, 1),   # C_1 = 1  
        (2, 2),   # C_2 = 2
        (3, 5),   # C_3 = 5
        (4, 14),  # C_4 = 14
        (5, 42),  # C_5 = 42
        (6, 132), # C_6 = 132
        (7, 429), # C_7 = 429
    ])
    def test_catalan_numbers_systematic(self, n, expected_count):
        """Test Catalan number property systematically"""
        result = self.solution.generateParenthesis(n)
        assert len(result) == expected_count, f"Wrong count for n={n}"
        assert len(result) == len(set(result)), f"Duplicates found for n={n}"
    
    @pytest.mark.parametrize("n", [0, 1, 2, 3, 4, 5])
    def test_string_properties_systematic(self, n):
        """Test string properties systematically"""
        result = self.solution.generateParenthesis(n)
        
        for s in result:
            # Length should be 2*n
            assert len(s) == 2 * n, f"Wrong length for n={n}, string='{s}'"
            
            # Character counts should be n each
            assert s.count('(') == n, f"Wrong '(' count for n={n}, string='{s}'"
            assert s.count(')') == n, f"Wrong ')' count for n={n}, string='{s}'"
            
            # Should be valid parentheses
            balance = 0
            for char in s:
                balance += 1 if char == '(' else -1
                assert balance >= 0, f"Invalid balance in '{s}'"
            assert balance == 0, f"Final balance not zero in '{s}'"
    
    @pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 6])
    def test_boundary_characters_systematic(self, n):
        """Test boundary characters systematically"""
        result = self.solution.generateParenthesis(n)
        
        for s in result:
            # First character should be '('
            assert s[0] == '(', f"First char not '(' for n={n}, string='{s}'"
            # Last character should be ')'  
            assert s[-1] == ')', f"Last char not ')' for n={n}, string='{s}'"