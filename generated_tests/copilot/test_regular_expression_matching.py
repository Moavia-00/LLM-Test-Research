import pytest
import time
from leetcode_problems.regular_expression_matching import Solution


class TestRegularExpressionMatching:
    """Comprehensive test suite for LeetCode Problem 10: Regular Expression Matching"""
    
    def setup_method(self):
        """Setup method to initialize Solution instance for each test"""
        self.solution = Solution()
    
    # ==================== BASIC FUNCTIONALITY TESTS ====================
    
    def test_exact_string_match(self):
        """Test exact string matching without special characters"""
        assert self.solution.isMatch("abc", "abc") is True
        assert self.solution.isMatch("hello", "hello") is True
        assert self.solution.isMatch("test", "test") is True
    
    def test_no_match_different_strings(self):
        """Test strings that don't match"""
        assert self.solution.isMatch("abc", "def") is False
        assert self.solution.isMatch("hello", "world") is False
        assert self.solution.isMatch("test", "testing") is False
        assert self.solution.isMatch("testing", "test") is False
    
    # ==================== DOT (.) CHARACTER TESTS ====================
    
    def test_single_dot_character_matching(self):
        """Test single dot character matches any character"""
        assert self.solution.isMatch("a", ".") is True
        assert self.solution.isMatch("b", ".") is True
        assert self.solution.isMatch("1", ".") is True
        assert self.solution.isMatch("#", ".") is True
        assert self.solution.isMatch(" ", ".") is True
    
    def test_multiple_dot_characters(self):
        """Test multiple dot characters in pattern"""
        assert self.solution.isMatch("ab", "..") is True
        assert self.solution.isMatch("xy", "..") is True
        assert self.solution.isMatch("12", "..") is True
        assert self.solution.isMatch("abc", "...") is True
        assert self.solution.isMatch("test", "....") is True
    
    def test_mixed_dot_and_literal_characters(self):
        """Test patterns mixing dots and literal characters"""
        assert self.solution.isMatch("abc", "a.c") is True
        assert self.solution.isMatch("adc", "a.c") is True
        assert self.solution.isMatch("axc", "a.c") is True
        assert self.solution.isMatch("ac", "a.c") is False
        assert self.solution.isMatch("abcd", "a.c") is False
    
    def test_dot_character_length_mismatch(self):
        """Test dot character with length mismatches"""
        assert self.solution.isMatch("", ".") is False
        assert self.solution.isMatch("ab", ".") is False
        assert self.solution.isMatch("a", "..") is False
    
    # ==================== STAR (*) CHARACTER TESTS ====================
    
    def test_star_zero_occurrences(self):
        """Test star matching zero occurrences of preceding character"""
        assert self.solution.isMatch("", "a*") is True
        assert self.solution.isMatch("b", "a*b") is True
        assert self.solution.isMatch("bc", "a*bc") is True
        assert self.solution.isMatch("xyz", "a*xyz") is True
    
    def test_star_single_occurrence(self):
        """Test star matching single occurrence of preceding character"""
        assert self.solution.isMatch("a", "a*") is True
        assert self.solution.isMatch("ab", "a*b") is True
        assert self.solution.isMatch("abc", "a*bc") is True
    
    def test_star_multiple_occurrences(self):
        """Test star matching multiple occurrences of preceding character"""
        assert self.solution.isMatch("aa", "a*") is True
        assert self.solution.isMatch("aaa", "a*") is True
        assert self.solution.isMatch("aaaa", "a*") is True
        assert self.solution.isMatch("aab", "a*b") is True
        assert self.solution.isMatch("aaabc", "a*bc") is True
    
    def test_star_with_different_characters(self):
        """Test star with various characters"""
        assert self.solution.isMatch("bbb", "b*") is True
        assert self.solution.isMatch("", "x*") is True
        assert self.solution.isMatch("xxx", "x*") is True
        assert self.solution.isMatch("xyyyy", "xy*") is True
    
    def test_multiple_star_patterns(self):
        """Test patterns with multiple star operations"""
        assert self.solution.isMatch("", "a*b*") is True
        assert self.solution.isMatch("a", "a*b*") is True
        assert self.solution.isMatch("b", "a*b*") is True
        assert self.solution.isMatch("ab", "a*b*") is True
        assert self.solution.isMatch("aab", "a*b*") is True
        assert self.solution.isMatch("abb", "a*b*") is True
        assert self.solution.isMatch("aabb", "a*b*") is True
    
    # ==================== DOT-STAR (.*) COMBINATION TESTS ====================
    
    def test_dot_star_matches_anything(self):
        """Test .* pattern matches any string"""
        assert self.solution.isMatch("", ".*") is True
        assert self.solution.isMatch("a", ".*") is True
        assert self.solution.isMatch("abc", ".*") is True
        assert self.solution.isMatch("123", ".*") is True
        assert self.solution.isMatch("hello world", ".*") is True
    
    def test_dot_star_with_prefix_suffix(self):
        """Test .* with prefix and suffix patterns"""
        assert self.solution.isMatch("abc", "a.*c") is True
        assert self.solution.isMatch("ac", "a.*c") is True
        assert self.solution.isMatch("axyzc", "a.*c") is True
        assert self.solution.isMatch("bc", "a.*c") is False
        assert self.solution.isMatch("ab", "a.*c") is False
    
    def test_multiple_dot_star_patterns(self):
        """Test multiple .* patterns in sequence"""
        assert self.solution.isMatch("", ".*.*") is True
        assert self.solution.isMatch("abc", ".*.*") is True
        assert self.solution.isMatch("test", ".*.*.*") is True
    
    # ==================== EDGE CASES AND BOUNDARY CONDITIONS ====================
    
    def test_empty_string_and_pattern(self):
        """Test empty string and pattern combinations"""
        assert self.solution.isMatch("", "") is True
        assert self.solution.isMatch("a", "") is False
        assert self.solution.isMatch("", "a") is False
    
    def test_empty_string_with_star_patterns(self):
        """Test empty string with patterns containing stars"""
        assert self.solution.isMatch("", "a*") is True
        assert self.solution.isMatch("", "a*b*") is True
        assert self.solution.isMatch("", ".*") is True
        assert self.solution.isMatch("", "a*b*c*") is True
    
    def test_single_character_inputs(self):
        """Test single character string and pattern combinations"""
        assert self.solution.isMatch("a", "a") is True
        assert self.solution.isMatch("a", "b") is False
        assert self.solution.isMatch("a", ".") is True
        assert self.solution.isMatch("a", "a*") is True
        assert self.solution.isMatch("a", ".*") is True
    
    def test_pattern_longer_than_string(self):
        """Test cases where pattern is longer than string"""
        assert self.solution.isMatch("a", "ab") is False
        assert self.solution.isMatch("a", "a.") is False
        assert self.solution.isMatch("", "a") is False
        assert self.solution.isMatch("ab", "abc") is False
    
    def test_string_longer_than_pattern_base(self):
        """Test cases where string is longer than pattern (without stars)"""
        assert self.solution.isMatch("ab", "a") is False
        assert self.solution.isMatch("abc", "ab") is False
        assert self.solution.isMatch("test", "tes") is False
    
    # ==================== COMPLEX PATTERN TESTS ====================
    
    def test_complex_alternating_patterns(self):
        """Test complex patterns with alternating characters and operators"""
        assert self.solution.isMatch("aab", "c*a*b") is True
        assert self.solution.isMatch("mississippi", "mis*is*p*.") is False
        assert self.solution.isMatch("mississippi", "mis*is*ip*.") is True
    
    def test_nested_star_patterns(self):
        """Test patterns with nested star operations"""
        assert self.solution.isMatch("ab", ".*c*") is True
        assert self.solution.isMatch("aaa", "a*a") is True
        assert self.solution.isMatch("aaa", "ab*a*c*a") is True
    
    def test_consecutive_stars(self):
        """Test patterns with consecutive star operations"""
        assert self.solution.isMatch("abcd", "a*b*c*d*") is True
        assert self.solution.isMatch("", "a*b*c*d*") is True
        assert self.solution.isMatch("ad", "a*b*c*d*") is True
        assert self.solution.isMatch("abbbcccd", "a*b*c*d*") is True
    
    # ==================== LEETCODE EXAMPLE CASES ====================
    
    def test_leetcode_example_1(self):
        """Test LeetCode Example 1: s = 'aa', p = 'a'"""
        assert self.solution.isMatch("aa", "a") is False
    
    def test_leetcode_example_2(self):
        """Test LeetCode Example 2: s = 'aa', p = 'a*'"""
        assert self.solution.isMatch("aa", "a*") is True
    
    def test_leetcode_example_3(self):
        """Test LeetCode Example 3: s = 'ab', p = '.*'"""
        assert self.solution.isMatch("ab", ".*") is True
    
    def test_leetcode_example_4(self):
        """Test LeetCode Example 4: s = 'aab', p = 'c*a*b'"""
        assert self.solution.isMatch("aab", "c*a*b") is True
    
    def test_leetcode_example_5(self):
        """Test LeetCode Example 5: s = 'mississippi', p = 'mis*is*p*.'"""
        assert self.solution.isMatch("mississippi", "mis*is*p*.") is False
    
    # ==================== STRESS TESTS AND PERFORMANCE ====================
    
    def test_long_string_with_simple_pattern(self):
        """Test performance with long strings and simple patterns"""
        long_string = "a" * 100
        assert self.solution.isMatch(long_string, "a*") is True
        assert self.solution.isMatch(long_string, "b*") is False
        assert self.solution.isMatch(long_string, ".*") is True
    
    def test_long_pattern_with_simple_string(self):
        """Test performance with long patterns and simple strings"""
        long_pattern = "a*" * 50
        assert self.solution.isMatch("", long_pattern) is True
        assert self.solution.isMatch("a", long_pattern) is True
        assert self.solution.isMatch("aaa", long_pattern) is True
    
    def test_performance_worst_case(self):
        """Test performance with potentially expensive inputs"""
        # Pattern that could cause exponential behavior in naive implementations
        start_time = time.time()
        result = self.solution.isMatch("aaaaaaaaab", "a*a*a*a*a*a*a*a*a*c")
        end_time = time.time()
        
        assert result is False
        # Should complete within reasonable time (less than 1 second)
        assert (end_time - start_time) < 1.0
    
    # ==================== SPECIAL CHARACTER TESTS ====================
    
    def test_numeric_characters(self):
        """Test patterns and strings with numeric characters"""
        assert self.solution.isMatch("123", "123") is True
        assert self.solution.isMatch("123", "1.3") is True
        assert self.solution.isMatch("123", "1.*") is True
        assert self.solution.isMatch("111", "1*") is True
        assert self.solution.isMatch("", "0*") is True
    
    def test_special_ascii_characters(self):
        """Test patterns with special ASCII characters"""
        assert self.solution.isMatch("a-b", "a-b") is True
        assert self.solution.isMatch("a_b", "a_b") is True
        assert self.solution.isMatch("a b", "a b") is True
        assert self.solution.isMatch("a@b", "a@b") is True
    
    # ==================== ERROR BOUNDARY TESTS ====================
    
    def test_pattern_starting_with_star(self):
        """Test patterns starting with star (edge case)"""
        # Note: In valid regex, * should not be the first character
        # But we test the implementation's behavior
        try:
            result = self.solution.isMatch("a", "*")
            # If implementation handles this case, verify behavior
            assert isinstance(result, bool)
        except (IndexError, ValueError):
            # If implementation raises exception, that's also acceptable
            pass
    
    def test_malformed_patterns(self):
        """Test various malformed pattern edge cases"""
        # Test consecutive stars (not standard regex but test implementation)
        try:
            result = self.solution.isMatch("a", "a**")
            assert isinstance(result, bool)
        except (IndexError, ValueError):
            pass
    
    # ==================== PARAMETRIZED TESTS ====================
    
    @pytest.mark.parametrize("string,pattern,expected", [
        # Basic matches
        ("", "", True),
        ("a", "a", True),
        ("ab", "ab", True),
        
        # Star patterns
        ("", "a*", True),
        ("a", "a*", True),
        ("aa", "a*", True),
        ("", ".*", True),
        ("anything", ".*", True),
        
        # Dot patterns
        ("a", ".", True),
        ("ab", "..", True),
        ("abc", "a.c", True),
        
        # Complex combinations
        ("aab", "c*a*b", True),
        ("ab", ".*c", False),
        ("ac", "ab*c", True),
        ("abc", "ab*c", True),
        ("abbc", "ab*c", True),
        
        # Non-matches
        ("a", "b", False),
        ("ab", "a", False),
        ("a", "ab", False),
        ("mississippi", "mis*is*p*.", False),
    ])
    def test_parametrized_cases(self, string, pattern, expected):
        """Parametrized test covering various input combinations"""
        assert self.solution.isMatch(string, pattern) is expected
    
    # ==================== PROPERTY-BASED TESTS ====================
    
    def test_empty_pattern_property(self):
        """Property: empty pattern only matches empty string"""
        test_strings = ["", "a", "ab", "abc", "123", "!@#"]
        for s in test_strings:
            result = self.solution.isMatch(s, "")
            expected = (s == "")
            assert result is expected, f"Failed for string '{s}' with empty pattern"
    
    def test_dot_star_property(self):
        """Property: .* pattern should match any string"""
        test_strings = ["", "a", "ab", "abc", "123", "hello world", "!@#$%"]
        for s in test_strings:
            assert self.solution.isMatch(s, ".*") is True, f"Failed for string '{s}' with .* pattern"
    
    def test_exact_match_property(self):
        """Property: exact patterns should only match identical strings"""
        test_cases = ["a", "ab", "abc", "hello", "test123"]
        for pattern in test_cases:
            # Should match itself
            assert self.solution.isMatch(pattern, pattern) is True
            
            # Should not match different strings
            for other in test_cases:
                if other != pattern:
                    assert self.solution.isMatch(other, pattern) is False
    
    # ==================== COVERAGE COMPLETION TESTS ====================
    
    def test_all_dp_matrix_paths(self):
        """Ensure all code paths in the DP matrix are covered"""
        # Test the else clause (no match case)
        assert self.solution.isMatch("a", "b") is False
        assert self.solution.isMatch("ab", "ac") is False
        
        # Test star pattern with character match
        assert self.solution.isMatch("aa", "a*") is True
        
        # Test star pattern with dot match
        assert self.solution.isMatch("ab", ".*") is True
        
        # Test star pattern zero match scenario
        assert self.solution.isMatch("b", "a*b") is True


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
