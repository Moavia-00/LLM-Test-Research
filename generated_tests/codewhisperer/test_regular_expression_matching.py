import pytest
import time
from leetcode_problems.regular_expression_matching import Solution


class TestRegularExpressionMatching:
    """Test suite for Solution.isMatch method"""
    
    def setup_method(self):
        """Setup test fixture"""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_exact_match(self):
        """Test exact string matching without special characters"""
        assert self.solution.isMatch("abc", "abc") == True
        assert self.solution.isMatch("hello", "hello") == True
        assert self.solution.isMatch("a", "a") == True
    
    def test_no_match(self):
        """Test strings that don't match"""
        assert self.solution.isMatch("abc", "def") == False
        assert self.solution.isMatch("hello", "world") == False
        assert self.solution.isMatch("a", "b") == False
    
    def test_empty_strings(self):
        """Test empty string cases"""
        assert self.solution.isMatch("", "") == True
        assert self.solution.isMatch("a", "") == False
        assert self.solution.isMatch("", "a") == False
    
    # Dot (.) character tests
    def test_dot_single_character(self):
        """Test dot matching single characters"""
        assert self.solution.isMatch("a", ".") == True
        assert self.solution.isMatch("b", ".") == True
        assert self.solution.isMatch("1", ".") == True
        assert self.solution.isMatch("@", ".") == True
    
    def test_dot_multiple_characters(self):
        """Test dot in patterns with multiple characters"""
        assert self.solution.isMatch("abc", "a.c") == True
        assert self.solution.isMatch("axc", "a.c") == True
        assert self.solution.isMatch("a1c", "a.c") == True
        assert self.solution.isMatch("ac", "a.c") == False  # Missing middle char
    
    def test_multiple_dots(self):
        """Test patterns with multiple dots"""
        assert self.solution.isMatch("abc", "...") == True
        assert self.solution.isMatch("123", "...") == True
        assert self.solution.isMatch("ab", "...") == False  # Too short
        assert self.solution.isMatch("abcd", "...") == False  # Too long
    
    def test_dot_empty_string(self):
        """Test dot with empty string"""
        assert self.solution.isMatch("", ".") == False
    
    # Star (*) character tests
    def test_star_zero_occurrences(self):
        """Test star matching zero occurrences"""
        assert self.solution.isMatch("ac", "a*c") == True   # 'a*' matches one 'a', then 'c'
        assert self.solution.isMatch("c", "a*c") == True    # Zero 'a's before 'c'
        assert self.solution.isMatch("bc", "a*bc") == True  # Zero 'a's before 'bc'
    
    def test_star_single_occurrence(self):
        """Test star matching single occurrence"""
        assert self.solution.isMatch("ac", "a*c") == True   # 'a*' matches one 'a', then 'c'
        assert self.solution.isMatch("abc", "ab*c") == True  # One 'b'
        assert self.solution.isMatch("ac", "ab*c") == True   # Zero 'b's
    
    def test_star_multiple_occurrences(self):
        """Test star matching multiple occurrences"""
        assert self.solution.isMatch("aac", "a*c") == True   # 'a*' matches 'aa', then 'c'
        assert self.solution.isMatch("aaac", "a*c") == True  # 'a*' matches 'aaa', then 'c'
        assert self.solution.isMatch("abbc", "ab*c") == True # Multiple 'b's
        assert self.solution.isMatch("abbbc", "ab*c") == True # Multiple 'b's
    
    def test_star_at_beginning(self):
        """Test star at the beginning of pattern"""
        assert self.solution.isMatch("abc", "a*abc") == True  # 'a*' matches one 'a', then 'abc'
        assert self.solution.isMatch("bc", "a*bc") == True    # Zero 'a's
        assert self.solution.isMatch("aabc", "a*abc") == True # 'a*' matches 'aa', then 'abc'
    
    def test_star_at_end(self):
        """Test star at the end of pattern"""
        assert self.solution.isMatch("ab", "ab*") == True   # One 'b'
        assert self.solution.isMatch("a", "ab*") == True    # Zero 'b's
        assert self.solution.isMatch("abbb", "ab*") == True # Multiple 'b's
    
    def test_multiple_stars(self):
        """Test patterns with multiple stars"""
        assert self.solution.isMatch("", "a*b*") == True    # Zero of both
        assert self.solution.isMatch("a", "a*b*") == True   # One 'a', zero 'b'
        assert self.solution.isMatch("b", "a*b*") == True   # Zero 'a', one 'b'
        assert self.solution.isMatch("ab", "a*b*") == True  # One of each
        assert self.solution.isMatch("aabb", "a*b*") == True # Multiple of each
    
    # Dot-star (.*) combination tests
    def test_dot_star_zero_chars(self):
        """Test .* matching zero characters"""
        assert self.solution.isMatch("", ".*") == True
        assert self.solution.isMatch("a", "a.*") == True
        assert self.solution.isMatch("a", ".*a") == True
    
    def test_dot_star_any_chars(self):
        """Test .* matching any characters"""
        assert self.solution.isMatch("abc", ".*") == True
        assert self.solution.isMatch("123", ".*") == True
        assert self.solution.isMatch("!@#", ".*") == True
    
    def test_dot_star_in_middle(self):
        """Test .* in middle of pattern"""
        assert self.solution.isMatch("abc", "a.*c") == True
        assert self.solution.isMatch("ac", "a.*c") == True
        assert self.solution.isMatch("a123c", "a.*c") == True
        assert self.solution.isMatch("axyzc", "a.*c") == True
    
    def test_multiple_dot_stars(self):
        """Test multiple .* in pattern"""
        assert self.solution.isMatch("abcdef", ".*.*") == True
        assert self.solution.isMatch("", ".*.*") == True
        assert self.solution.isMatch("a", ".*b.*") == False  # No 'b' present
        assert self.solution.isMatch("abc", ".*b.*") == True # 'b' present
    
    # Complex pattern tests
    def test_complex_pattern_1(self):
        """Test complex pattern with mixed operators"""
        assert self.solution.isMatch("mississippi", "mis*is*p*.") == False
        assert self.solution.isMatch("mississippi", "mis*is*ip*.") == True
    
    def test_complex_pattern_2(self):
        """Test another complex pattern"""
        assert self.solution.isMatch("ab", ".*c") == False
        assert self.solution.isMatch("abc", ".*c") == True
        assert self.solution.isMatch("abcd", ".*c") == False
    
    def test_alternating_chars_and_stars(self):
        """Test alternating characters and stars"""
        assert self.solution.isMatch("", "a*b*c*") == True
        assert self.solution.isMatch("abc", "a*b*c*") == True
        assert self.solution.isMatch("aabbcc", "a*b*c*") == True
        assert self.solution.isMatch("abcd", "a*b*c*") == False
    
    # Edge cases and boundary conditions
    def test_single_star_invalid(self):
        """Test invalid pattern starting with star"""
        # Note: According to problem constraints, this shouldn't happen
        # But test robustness
        try:
            result = self.solution.isMatch("a", "*")
            # If it doesn't crash, verify behavior
            assert isinstance(result, bool)
        except (IndexError, ValueError):
            # Expected for invalid pattern
            pass
    
    def test_pattern_longer_than_string(self):
        """Test pattern longer than string"""
        assert self.solution.isMatch("a", "abc") == False
        assert self.solution.isMatch("ab", "abcd") == False
        assert self.solution.isMatch("", "a") == False
    
    def test_string_longer_than_pattern(self):
        """Test string longer than pattern"""
        assert self.solution.isMatch("abc", "a") == False
        assert self.solution.isMatch("abcd", "ab") == False
        assert self.solution.isMatch("hello", "hi") == False
    
    def test_only_stars_pattern(self):
        """Test pattern with only star combinations"""
        assert self.solution.isMatch("", "a*") == True
        assert self.solution.isMatch("", "a*b*") == True
        assert self.solution.isMatch("", ".*") == True
        assert self.solution.isMatch("anything", ".*") == True
    
    def test_only_dots_pattern(self):
        """Test pattern with only dots"""
        assert self.solution.isMatch("abc", "...") == True
        assert self.solution.isMatch("ab", "...") == False
        assert self.solution.isMatch("abcd", "...") == False
    
    # Character boundary tests
    def test_special_characters(self):
        """Test with special characters (non-alphanumeric)"""
        assert self.solution.isMatch("@#$", "@#$") == True
        assert self.solution.isMatch("!@#", ".@.") == True
        assert self.solution.isMatch("123", "1.3") == True
        assert self.solution.isMatch("a-b", "a.b") == True
    
    def test_case_sensitivity(self):
        """Test case sensitivity"""
        assert self.solution.isMatch("A", "a") == False
        assert self.solution.isMatch("a", "A") == False
        assert self.solution.isMatch("ABC", "abc") == False
        assert self.solution.isMatch("A", ".") == True
    
    # Performance tests
    def test_performance_long_string(self):
        """Test performance with long strings"""
        long_string = "a" * 100
        pattern = "a*"
        
        start_time = time.time()
        result = self.solution.isMatch(long_string, pattern)
        end_time = time.time()
        
        assert result == True
        assert end_time - start_time < 0.1  # Should be fast
    
    def test_performance_complex_pattern(self):
        """Test performance with complex pattern"""
        string = "aaabbbccc"
        pattern = "a*b*c*"
        
        start_time = time.time()
        result = self.solution.isMatch(string, pattern)
        end_time = time.time()
        
        assert result == True
        assert end_time - start_time < 0.1
    
    def test_performance_worst_case(self):
        """Test performance worst case scenario"""
        # Pattern that could cause exponential backtracking in naive implementation
        string = "a" * 20 + "b"
        pattern = "a*a*a*a*a*a*a*a*a*a*b"
        
        start_time = time.time()
        result = self.solution.isMatch(string, pattern)
        end_time = time.time()
        
        assert result == True
        assert end_time - start_time < 1.0  # DP should handle this efficiently
    
    def test_performance_many_dots(self):
        """Test performance with many dots"""
        string = "abcdefghij"
        pattern = "." * 10
        
        start_time = time.time()
        result = self.solution.isMatch(string, pattern)
        end_time = time.time()
        
        assert result == True
        assert end_time - start_time < 0.1
    
    # Algorithm correctness tests
    def test_dp_table_initialization(self):
        """Test that DP table is correctly initialized"""
        # This is implicit in other tests, but verify basic cases
        assert self.solution.isMatch("", "") == True
        assert self.solution.isMatch("a", "") == False
        assert self.solution.isMatch("", "a") == False
        assert self.solution.isMatch("", "a*") == True
    
    def test_star_precedence(self):
        """Test that star applies to preceding character correctly"""
        assert self.solution.isMatch("aa", "a*") == True
        assert self.solution.isMatch("bb", "a*") == False  # Star applies to 'a', not 'b'
        assert self.solution.isMatch("ab", "a*b") == True
        assert self.solution.isMatch("aab", "a*b") == True
    
    def test_greedy_vs_non_greedy(self):
        """Test greedy vs non-greedy matching behavior"""
        # DP approach should handle this correctly
        assert self.solution.isMatch("aaa", "a*a") == True
        assert self.solution.isMatch("aaa", ".*a") == True
        assert self.solution.isMatch("aab", ".*b") == True
    
    # Regression tests for common bugs
    def test_star_zero_match_bug(self):
        """Test common bug where star doesn't handle zero matches"""
        assert self.solution.isMatch("b", "a*b") == True
        assert self.solution.isMatch("c", "a*b*c") == True
        assert self.solution.isMatch("ac", "a*b*c") == True
    
    def test_dot_star_greedy_bug(self):
        """Test common bug with .* being too greedy"""
        assert self.solution.isMatch("abcd", ".*d") == True
        assert self.solution.isMatch("abcd", ".*c") == False
        assert self.solution.isMatch("abcde", ".*de") == True
    
    def test_multiple_star_bug(self):
        """Test handling multiple consecutive star patterns"""
        assert self.solution.isMatch("", "a*b*") == True
        assert self.solution.isMatch("a", "a*b*") == True
        assert self.solution.isMatch("b", "a*b*") == True
        assert self.solution.isMatch("ab", "a*b*") == True
        assert self.solution.isMatch("c", "a*b*") == False
    
    def test_pattern_end_boundary(self):
        """Test boundary conditions at pattern end"""
        assert self.solution.isMatch("a", "a*") == True
        assert self.solution.isMatch("aa", "a*") == True
        assert self.solution.isMatch("", "a*") == True
        assert self.solution.isMatch("b", "a*") == False
    
    # Stress tests
    def test_stress_long_alternating(self):
        """Test with long alternating pattern"""
        string = "abab" * 10  # "abababab..."
        pattern = "(ab)*"  # Note: This uses *, not regex groups
        # Adjust for actual pattern syntax
        pattern = "a*b*" * 10
        
        start_time = time.time()
        result = self.solution.isMatch(string, pattern)
        end_time = time.time()
        
        # Should complete quickly regardless of result
        assert end_time - start_time < 0.5
    
    def test_stress_deep_nesting(self):
        """Test deeply nested star patterns"""
        string = "a" * 50
        pattern = "a*" * 25  # Many consecutive a* patterns
        
        start_time = time.time()
        result = self.solution.isMatch(string, pattern)
        end_time = time.time()
        
        assert result == True
        assert end_time - start_time < 0.5
    
    # Input validation tests
    def test_none_inputs(self):
        """Test handling of None inputs"""
        try:
            self.solution.isMatch(None, "a")
            assert False, "Should raise exception for None string"
        except (TypeError, AttributeError):
            pass  # Expected
        
        try:
            self.solution.isMatch("a", None)
            assert False, "Should raise exception for None pattern"
        except (TypeError, AttributeError):
            pass  # Expected
    
    def test_non_string_inputs(self):
        """Test handling of non-string inputs"""
        try:
            self.solution.isMatch(123, "a")
            assert False, "Should raise exception for non-string"
        except (TypeError, AttributeError):
            pass  # Expected
        
        try:
            self.solution.isMatch("a", 123)
            assert False, "Should raise exception for non-string pattern"
        except (TypeError, AttributeError):
            pass  # Expected
    
    # Comprehensive integration tests
    def test_leetcode_examples(self):
        """Test official LeetCode examples"""
        assert self.solution.isMatch("aa", "a") == False
        assert self.solution.isMatch("aa", "a*") == True
        assert self.solution.isMatch("ab", ".*") == True
        assert self.solution.isMatch("aab", "c*a*b") == True
        assert self.solution.isMatch("mississippi", "mis*is*p*.") == False
    
    def test_comprehensive_scenarios(self):
        """Test comprehensive real-world scenarios"""
        # Email-like patterns (simplified)
        assert self.solution.isMatch("a@b", ".*@.*") == True
        assert self.solution.isMatch("user123", ".*123") == True
        
        # File extension patterns
        assert self.solution.isMatch("file.txt", ".*txt") == True
        assert self.solution.isMatch("image.jpg", ".*jpg") == True
        assert self.solution.isMatch("doc.pdf", ".*txt") == False
        
        # Numeric patterns
        assert self.solution.isMatch("123", "1.*") == True
        assert self.solution.isMatch("456", ".*6") == True
        assert self.solution.isMatch("789", "7.9") == True