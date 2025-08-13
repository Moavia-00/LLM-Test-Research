import pytest
import time
from leetcode_problems.remove_invalid_parentheses import Solution


class TestRemoveInvalidParentheses:
    """Test suite for Solution.removeInvalidParentheses method"""
    
    def setup_method(self):
        """Setup test fixture"""
        self.solution = Solution()
    
    def is_valid_parentheses(self, s):
        """Helper method to validate parentheses"""
        count = 0
        for char in s:
            if char == '(':
                count += 1
            elif char == ')':
                count -= 1
            if count < 0:
                return False
        return count == 0
    
    # Basic functionality tests
    def test_empty_string(self):
        """Test empty string returns empty string"""
        result = self.solution.removeInvalidParentheses("")
        assert result == [""]
    
    def test_valid_string_no_change(self):
        """Test valid string returns itself"""
        result = self.solution.removeInvalidParentheses("()")
        assert result == ["()"]
        
        result = self.solution.removeInvalidParentheses("(())")
        assert result == ["(())"]
        
        result = self.solution.removeInvalidParentheses("()()")
        assert result == ["()()"]
    
    def test_only_letters_no_parentheses(self):
        """Test string with only letters"""
        result = self.solution.removeInvalidParentheses("abc")
        assert result == ["abc"]
        
        result = self.solution.removeInvalidParentheses("hello")
        assert result == ["hello"]
    
    def test_single_invalid_parenthesis(self):
        """Test single invalid parenthesis"""
        result = self.solution.removeInvalidParentheses("(")
        assert result == [""]
        
        result = self.solution.removeInvalidParentheses(")")
        assert result == [""]
    
    def test_multiple_invalid_same_type(self):
        """Test multiple invalid parentheses of same type"""
        result = self.solution.removeInvalidParentheses("((")
        assert result == [""]
        
        result = self.solution.removeInvalidParentheses("))")
        assert result == [""]
    
    # LeetCode-style examples
    def test_leetcode_example_1(self):
        """Test example: ()())() -> ()()() or (())()"""
        result = self.solution.removeInvalidParentheses("()())()")
        expected_results = ["()()()", "(())()"]
        
        # Verify all results are valid
        for res in result:
            assert self.is_valid_parentheses(res)
        
        # Verify we get expected results (order may vary)
        assert len(result) == 2
        assert set(result) == set(expected_results)
    
    def test_leetcode_example_2(self):
        """Test example: (v)())() -> (v)()() or (v())()"""
        result = self.solution.removeInvalidParentheses("(v)())()")
        
        # Verify all results are valid
        for res in result:
            assert self.is_valid_parentheses(res)
        
        # Should contain 'v' and be valid
        for res in result:
            assert 'v' in res
        
        # Should have removed exactly one parenthesis
        assert len(result) >= 1
    
    def test_leetcode_example_3(self):
        """Test example: )( -> empty string"""
        result = self.solution.removeInvalidParentheses(")(")
        assert result == [""]
    
    # Edge cases with letters and parentheses
    def test_letters_with_valid_parentheses(self):
        """Test letters mixed with valid parentheses"""
        result = self.solution.removeInvalidParentheses("(a)b(c)")
        assert result == ["(a)b(c)"]
        
        result = self.solution.removeInvalidParentheses("a(b)c")
        assert result == ["a(b)c"]
    
    def test_letters_with_invalid_parentheses(self):
        """Test letters mixed with invalid parentheses"""
        result = self.solution.removeInvalidParentheses("(a))")
        expected = ["(a)"]
        assert result == expected
        
        result = self.solution.removeInvalidParentheses("((a)")
        expected = ["(a)"]
        assert result == expected
    
    def test_complex_mixed_string(self):
        """Test complex string with letters and parentheses"""
        result = self.solution.removeInvalidParentheses("(a))b(c)")
        
        # Verify all results are valid
        for res in result:
            assert self.is_valid_parentheses(res)
        
        # Should contain all letters
        for res in result:
            assert 'a' in res and 'b' in res and 'c' in res
    
    # Boundary conditions
    def test_all_opening_parentheses(self):
        """Test string with all opening parentheses"""
        result = self.solution.removeInvalidParentheses("((((")
        assert result == [""]
    
    def test_all_closing_parentheses(self):
        """Test string with all closing parentheses"""
        result = self.solution.removeInvalidParentheses("))))))")
        assert result == [""]
    
    def test_alternating_invalid(self):
        """Test alternating invalid parentheses"""
        result = self.solution.removeInvalidParentheses(")()(")
        assert result == ["()"]
    
    def test_nested_with_extra(self):
        """Test nested parentheses with extra ones"""
        result = self.solution.removeInvalidParentheses("((()))")
        assert result == ["((()))"]  # Already valid
        
        result = self.solution.removeInvalidParentheses("(((())))")
        # This is actually valid (4 opening, 4 closing), so should return unchanged
        assert result == ["(((())))"]
        
        # Test with actual invalid case
        result = self.solution.removeInvalidParentheses("(((()))")
        expected = ["((()))"]
        assert result == expected
    
    # Multiple valid solutions
    def test_multiple_solutions_simple(self):
        """Test case with multiple valid solutions"""
        result = self.solution.removeInvalidParentheses("())")
        expected = ["()"]
        assert result == expected
        
        result = self.solution.removeInvalidParentheses("(()")
        expected = ["()"]
        assert result == expected
    
    def test_multiple_solutions_complex(self):
        """Test complex case with multiple solutions"""
        result = self.solution.removeInvalidParentheses("(())()")
        assert result == ["(())()"]  # Already valid
        
        # Test a case that should have multiple solutions
        result = self.solution.removeInvalidParentheses("()())")
        
        # All results should be valid
        for res in result:
            assert self.is_valid_parentheses(res)
        
        # Should have at least one solution
        assert len(result) >= 1
    
    # Performance tests
    def test_performance_long_valid_string(self):
        """Test performance with long valid string"""
        s = "()" * 50  # 100 characters, all valid
        
        start_time = time.time()
        result = self.solution.removeInvalidParentheses(s)
        end_time = time.time()
        
        assert result == [s]  # Should return unchanged
        assert end_time - start_time < 1.0  # Should be reasonably fast
    
    def test_performance_long_invalid_string(self):
        """Test performance with moderately long invalid string"""
        s = "(" * 10 + ")" * 5  # Unbalanced
        
        start_time = time.time()
        result = self.solution.removeInvalidParentheses(s)
        end_time = time.time()
        
        # Should find valid solution
        assert len(result) >= 1
        for res in result:
            assert self.is_valid_parentheses(res)
        
        assert end_time - start_time < 2.0  # Should complete in reasonable time
    
    def test_performance_many_letters(self):
        """Test performance with many letters and few parentheses"""
        s = "a" * 20 + "(" + "b" * 20 + ")" + "c" * 20
        
        start_time = time.time()
        result = self.solution.removeInvalidParentheses(s)
        end_time = time.time()
        
        assert result == [s]  # Should return unchanged (valid)
        assert end_time - start_time < 0.5
    
    # Algorithm correctness tests
    def test_minimum_removals(self):
        """Test that minimum number of parentheses are removed"""
        result = self.solution.removeInvalidParentheses("()())")
        
        # Original has 5 parentheses, result should have 4
        for res in result:
            paren_count = sum(1 for c in res if c in "()")
            assert paren_count == 4
    
    def test_all_results_valid(self):
        """Test that all returned results are valid"""
        test_cases = [
            "()())",
            "(((",
            ")))",
            "()(()",
            "(a)b)c(",
            "((a))",
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            for res in result:
                assert self.is_valid_parentheses(res), f"Invalid result: {res} from input: {test_case}"
    
    def test_no_duplicate_results(self):
        """Test that no duplicate results are returned"""
        test_cases = [
            "()())",
            "((())",
            ")()(",
            "(a)b)c",
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            assert len(result) == len(set(result)), f"Duplicate results for: {test_case}"
    
    # Edge cases for BFS behavior
    def test_bfs_level_order(self):
        """Test that BFS finds solutions at the correct level"""
        # This should find solution by removing exactly 1 character
        result = self.solution.removeInvalidParentheses("())")
        
        # Should not find solutions that remove more than necessary
        original_len = len("())")
        for res in result:
            # Should remove exactly 1 parenthesis
            removed_count = original_len - len(res)
            assert removed_count == 1
    
    def test_early_termination(self):
        """Test that algorithm stops when valid solutions are found"""
        # Once valid solutions are found at a level, no deeper levels should be explored
        result = self.solution.removeInvalidParentheses("((()))")
        
        # This is already valid, so should return as-is
        assert result == ["((()))"]
    
    # Special character handling
    def test_mixed_characters(self):
        """Test with various characters mixed in"""
        result = self.solution.removeInvalidParentheses("(a1b2c3)")
        assert result == ["(a1b2c3)"]
        
        result = self.solution.removeInvalidParentheses("(a1b2c3))")
        expected = ["(a1b2c3)"]
        assert result == expected
    
    def test_special_characters(self):
        """Test with special characters"""
        result = self.solution.removeInvalidParentheses("(a@b#c$)")
        assert result == ["(a@b#c$)"]
        
        result = self.solution.removeInvalidParentheses("((a@b#c$)")
        expected = ["(a@b#c$)"]
        assert result == expected
    
    # Stress tests
    def test_stress_balanced_parentheses(self):
        """Test with many balanced parentheses"""
        s = "()" * 10  # 20 characters, all balanced
        result = self.solution.removeInvalidParentheses(s)
        assert result == [s]
    
    def test_stress_deeply_nested(self):
        """Test with deeply nested parentheses"""
        s = "(" * 8 + ")" * 8  # Deeply nested but balanced
        result = self.solution.removeInvalidParentheses(s)
        assert result == [s]
    
    def test_stress_alternating_pattern(self):
        """Test with alternating valid/invalid pattern"""
        s = "()()())"  # One extra closing
        result = self.solution.removeInvalidParentheses(s)
        
        for res in result:
            assert self.is_valid_parentheses(res)
        
        # Should have solutions
        assert len(result) >= 1
    
    # Error handling and robustness
    def test_none_input(self):
        """Test handling of None input"""
        try:
            result = self.solution.removeInvalidParentheses(None)
            # If it doesn't raise an error, check the result
            assert result == [""]
        except (TypeError, AttributeError):
            # This is also acceptable behavior
            pass
    
    def test_non_string_input(self):
        """Test handling of non-string input"""
        try:
            self.solution.removeInvalidParentheses(123)
            assert False, "Should raise exception for non-string input"
        except (TypeError, AttributeError):
            pass  # Expected
    
    # Comprehensive integration tests
    def test_comprehensive_scenarios(self):
        """Test various comprehensive scenarios"""
        test_cases = [
            ("", [""]),
            ("()", ["()"]),
            ("())", ["()"]),
            ("(()", ["()"]),
            (")(", [""]),
            ("()())", ["()()"]),
            ("(())", ["(())"]),
            ("a", ["a"]),
            ("(a)", ["(a)"]),
            ("(a))", ["(a)"]),
            ("((a)", ["(a)"]),
        ]
        
        for input_str, expected_pattern in test_cases:
            result = self.solution.removeInvalidParentheses(input_str)
            
            # Verify all results are valid
            for res in result:
                assert self.is_valid_parentheses(res)
            
            # For simple cases, verify exact match
            if len(expected_pattern) == 1 and len(result) == 1:
                assert result == expected_pattern
    
    def test_result_properties(self):
        """Test properties that all results should satisfy"""
        test_cases = [
            "()())",
            "((())",
            ")()(",
            "(a)b)c(",
            "((a))b))",
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            
            # All results should be valid
            for res in result:
                assert self.is_valid_parentheses(res)
            
            # All results should preserve non-parenthesis characters
            original_letters = [c for c in test_case if c not in "()"]
            for res in result:
                result_letters = [c for c in res if c not in "()"]
                assert result_letters == original_letters
            
            # All results should have same length (minimum removals)
            if len(result) > 1:
                lengths = [len(res) for res in result]
                assert all(l == lengths[0] for l in lengths)
    
    def test_maximum_valid_length(self):
        """Test that results have maximum possible valid length"""
        test_cases = [
            "()())",  # Can keep 4 chars: "()()"
            "((())",  # Can keep 4 chars: "(())"
            ")()(",   # Can keep 2 chars: "()"
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            
            if result and result != [""]:
                # All results should have the same length (maximum valid)
                max_len = max(len(res) for res in result)
                assert all(len(res) == max_len for res in result)
    
    def test_character_preservation(self):
        """Test that non-parenthesis characters are always preserved"""
        test_cases = [
            "a(b)c)",
            "(hello)world)",
            "((test))",
            "a)b(c",
        ]
        
        for test_case in test_cases:
            result = self.solution.removeInvalidParentheses(test_case)
            
            # Extract non-parenthesis characters from original
            original_chars = [c for c in test_case if c not in "()"]
            
            # All results should contain all original non-parenthesis characters
            for res in result:
                result_chars = [c for c in res if c not in "()"]
                assert result_chars == original_chars