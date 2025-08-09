import pytest
from leetcode_problems.edit_distance import Solution


class TestMinDistance:
    """Test suite for the minDistance method with comprehensive coverage."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_empty_strings(self):
        """Test empty string cases."""
        assert self.solution.minDistance("", "") == 0  # No operations needed
        assert self.solution.minDistance("abc", "") == 3  # Delete all 3 characters
        assert self.solution.minDistance("", "abc") == 3  # Insert all 3 characters
    
    def test_identical_strings(self):
        """Test identical strings."""
        assert self.solution.minDistance("a", "a") == 0
        assert self.solution.minDistance("abc", "abc") == 0
        assert self.solution.minDistance("hello", "hello") == 0
        assert self.solution.minDistance("test123", "test123") == 0
    
    def test_single_character_operations(self):
        """Test single character operations."""
        # Single insertion
        assert self.solution.minDistance("", "a") == 1
        assert self.solution.minDistance("a", "ab") == 1
        assert self.solution.minDistance("bc", "abc") == 1
        
        # Single deletion
        assert self.solution.minDistance("a", "") == 1
        assert self.solution.minDistance("ab", "a") == 1
        assert self.solution.minDistance("abc", "bc") == 1
        
        # Single replacement
        assert self.solution.minDistance("a", "b") == 1
        assert self.solution.minDistance("cat", "bat") == 1
        assert self.solution.minDistance("abc", "abd") == 1
    
    def test_basic_transformations(self):
        """Test basic string transformations."""
        assert self.solution.minDistance("horse", "ros") == 3  # Classic example
        assert self.solution.minDistance("intention", "execution") == 5  # Classic example
        assert self.solution.minDistance("kitten", "sitting") == 3  # Classic example
    
    # Edge cases and boundary conditions
    def test_one_empty_string(self):
        """Test cases where one string is empty."""
        assert self.solution.minDistance("", "a") == 1
        assert self.solution.minDistance("", "abc") == 3
        assert self.solution.minDistance("", "hello") == 5
        assert self.solution.minDistance("a", "") == 1
        assert self.solution.minDistance("abc", "") == 3
        assert self.solution.minDistance("hello", "") == 5
    
    def test_single_character_strings(self):
        """Test single character string combinations."""
        assert self.solution.minDistance("a", "a") == 0  # Same character
        assert self.solution.minDistance("a", "b") == 1  # Different characters
        assert self.solution.minDistance("x", "y") == 1  # Different characters
    
    def test_completely_different_strings(self):
        """Test strings with no common characters."""
        assert self.solution.minDistance("abc", "xyz") == 3
        assert self.solution.minDistance("hello", "world") == 4
        assert self.solution.minDistance("123", "456") == 3
        assert self.solution.minDistance("abcd", "efgh") == 4
    
    def test_substring_relationships(self):
        """Test strings where one is a substring of another."""
        assert self.solution.minDistance("abc", "ab") == 1  # Delete last char
        assert self.solution.minDistance("ab", "abc") == 1  # Insert last char
        assert self.solution.minDistance("hello", "hell") == 1  # Delete last char
        assert self.solution.minDistance("test", "testing") == 3  # Insert 3 chars
    
    def test_prefix_suffix_operations(self):
        """Test operations on prefixes and suffixes."""
        assert self.solution.minDistance("abc", "xabc") == 1  # Insert prefix
        assert self.solution.minDistance("xabc", "abc") == 1  # Delete prefix
        assert self.solution.minDistance("abc", "abcx") == 1  # Insert suffix
        assert self.solution.minDistance("abcx", "abc") == 1  # Delete suffix
    
    def test_repeated_characters(self):
        """Test strings with repeated characters."""
        assert self.solution.minDistance("aaa", "aa") == 1  # Delete one 'a'
        assert self.solution.minDistance("aa", "aaa") == 1  # Insert one 'a'
        assert self.solution.minDistance("aaa", "bbb") == 3  # Replace all
        assert self.solution.minDistance("aaab", "bbba") == 4  # Complex transformation
    
    # Complex scenarios
    def test_interleaved_patterns(self):
        """Test complex interleaved patterns."""
        assert self.solution.minDistance("abab", "baba") == 2
        assert self.solution.minDistance("abcabc", "bcabca") == 2
        assert self.solution.minDistance("xyxy", "yxyx") == 2
    
    def test_palindrome_transformations(self):
        """Test palindrome-related transformations."""
        assert self.solution.minDistance("abc", "cba") == 2  # Reverse
        assert self.solution.minDistance("abcd", "dcba") == 4  # Reverse
        assert self.solution.minDistance("racecar", "racecar") == 0  # Same palindrome
        assert self.solution.minDistance("abc", "abccba") == 3  # Make palindrome
    
    def test_long_common_subsequences(self):
        """Test strings with long common subsequences."""
        assert self.solution.minDistance("abcdef", "aXbYcZdef") == 3  # Insert X, Y, Z
        assert self.solution.minDistance("programming", "program") == 4  # Delete "ming"
        assert self.solution.minDistance("algorithm", "logarithm") == 3  # More complex transformation
    
    def test_mixed_operations_required(self):
        """Test cases requiring mix of insert, delete, replace."""
        assert self.solution.minDistance("sunday", "saturday") == 3  # Insert "at", replace "n" with "r"
        assert self.solution.minDistance("exponential", "polynomial") == 6
        assert self.solution.minDistance("distance", "difference") == 5
    
    # Performance and stress tests
    def test_long_identical_strings(self):
        """Test performance with long identical strings."""
        long_string = "a" * 100
        assert self.solution.minDistance(long_string, long_string) == 0
    
    def test_long_completely_different_strings(self):
        """Test performance with long completely different strings."""
        string1 = "a" * 50
        string2 = "b" * 50
        assert self.solution.minDistance(string1, string2) == 50
    
    def test_performance_with_repeated_patterns(self):
        """Test performance with repeated patterns."""
        pattern1 = "abc" * 20  # 60 characters
        pattern2 = "def" * 20  # 60 characters
        result = self.solution.minDistance(pattern1, pattern2)
        assert result == 60  # All replacements
    
    def test_large_input_handling(self):
        """Test that algorithm handles reasonably large inputs efficiently."""
        # Test with moderately large strings
        string1 = "hello" * 30  # 150 characters
        string2 = "world" * 30  # 150 characters
        result = self.solution.minDistance(string1, string2)
        assert result > 0  # Should complete without timeout
    
    # Specific algorithm logic tests
    def test_dp_initialization(self):
        """Test DP array initialization logic."""
        # Test base cases: empty string transformations
        assert self.solution.minDistance("", "") == 0   # Both empty
        assert self.solution.minDistance("a", "") == 1   # Delete 'a'
        assert self.solution.minDistance("", "a") == 1   # Insert 'a'
        assert self.solution.minDistance("ab", "") == 2  # Delete 'a' and 'b'
        assert self.solution.minDistance("", "ab") == 2  # Insert 'a' and 'b'
    
    def test_character_matching_logic(self):
        """Test character matching in DP recurrence."""
        # When characters match, no operation needed
        assert self.solution.minDistance("a", "a") == 0
        assert self.solution.minDistance("ab", "ab") == 0
        
        # When characters don't match, need operation
        assert self.solution.minDistance("a", "b") == 1
        assert self.solution.minDistance("ab", "ac") == 1
    
    def test_dp_recurrence_relation(self):
        """Test the DP recurrence relation branches."""
        # Test all three operations: insert, delete, replace
        assert self.solution.minDistance("a", "ab") == 1   # Insert
        assert self.solution.minDistance("ab", "a") == 1   # Delete
        assert self.solution.minDistance("a", "b") == 1    # Replace
        
        # Test minimum selection
        assert self.solution.minDistance("abc", "def") == 3  # All replacements
    
    def test_boundary_conditions(self):
        """Test boundary conditions for array access."""
        # Test edge cases that might cause index errors
        assert self.solution.minDistance("a", "a") == 0
        assert self.solution.minDistance("ab", "ab") == 0
        assert self.solution.minDistance("abc", "abc") == 0
    
    # Specific transformation patterns
    def test_insertion_only_transformations(self):
        """Test transformations requiring only insertions."""
        assert self.solution.minDistance("", "abc") == 3
        assert self.solution.minDistance("a", "abc") == 2
        assert self.solution.minDistance("ab", "abc") == 1
        assert self.solution.minDistance("ac", "abc") == 1
    
    def test_deletion_only_transformations(self):
        """Test transformations requiring only deletions."""
        assert self.solution.minDistance("abc", "") == 3
        assert self.solution.minDistance("abc", "a") == 2
        assert self.solution.minDistance("abc", "ab") == 1
        assert self.solution.minDistance("abc", "ac") == 1
    
    def test_replacement_only_transformations(self):
        """Test transformations requiring only replacements."""
        assert self.solution.minDistance("abc", "def") == 3
        assert self.solution.minDistance("abc", "aef") == 2
        assert self.solution.minDistance("abc", "abf") == 1
        assert self.solution.minDistance("abc", "dbc") == 1
    
    # Edge cases for specific scenarios
    def test_alternating_characters(self):
        """Test alternating character patterns."""
        assert self.solution.minDistance("abab", "baba") == 2
        assert self.solution.minDistance("xyxy", "yxyx") == 2
        assert self.solution.minDistance("1010", "0101") == 2  # Insert '0' at start, delete last '0'
    
    def test_reverse_strings(self):
        """Test string reversal scenarios."""
        assert self.solution.minDistance("abc", "cba") == 2
        assert self.solution.minDistance("abcd", "dcba") == 4
        assert self.solution.minDistance("12345", "54321") == 4
    
    def test_case_sensitivity(self):
        """Test case-sensitive comparisons."""
        assert self.solution.minDistance("abc", "ABC") == 3
        assert self.solution.minDistance("Hello", "hello") == 1
        assert self.solution.minDistance("TEST", "test") == 4
    
    # Regression tests for known patterns
    def test_leetcode_examples(self):
        """Test known LeetCode examples."""
        assert self.solution.minDistance("horse", "ros") == 3
        assert self.solution.minDistance("intention", "execution") == 5
    
    def test_classic_edit_distance_examples(self):
        """Test classic edit distance examples from literature."""
        assert self.solution.minDistance("kitten", "sitting") == 3
        assert self.solution.minDistance("saturday", "sunday") == 3
        assert self.solution.minDistance("gumbo", "gambol") == 2
    
    def test_symmetric_property(self):
        """Test that edit distance is not necessarily symmetric."""
        # Note: Edit distance IS symmetric, so these should be equal
        assert self.solution.minDistance("abc", "def") == self.solution.minDistance("def", "abc")
        assert self.solution.minDistance("hello", "world") == self.solution.minDistance("world", "hello")
        assert self.solution.minDistance("test", "best") == self.solution.minDistance("best", "test")
    
    # Error handling and robustness
    def test_special_characters(self):
        """Test with special characters."""
        assert self.solution.minDistance("a.b", "a-b") == 1
        assert self.solution.minDistance("hello!", "hello?") == 1
        assert self.solution.minDistance("a b c", "abc") == 2  # Remove spaces
        assert self.solution.minDistance("@#$", "!%^") == 3
    
    def test_numeric_strings(self):
        """Test with numeric strings."""
        assert self.solution.minDistance("123", "124") == 1
        assert self.solution.minDistance("1000", "2000") == 1
        assert self.solution.minDistance("12345", "54321") == 4
    
    def test_unicode_characters(self):
        """Test with unicode characters."""
        assert self.solution.minDistance("αβγ", "αβδ") == 1
        assert self.solution.minDistance("café", "cafe") == 1
        assert self.solution.minDistance("naïve", "naive") == 1
    
    # Comprehensive edge case matrix
    def test_comprehensive_edge_cases(self):
        """Comprehensive test of various edge case combinations."""
        test_cases = [
            ("", "", 0),
            ("a", "", 1),
            ("", "a", 1),
            ("a", "a", 0),
            ("a", "b", 1),
            ("ab", "a", 1),
            ("a", "ab", 1),
            ("ab", "ba", 2),
            ("abc", "ab", 1),
            ("ab", "abc", 1),
            ("abc", "def", 3),
            ("same", "same", 0),
        ]
        
        for word1, word2, expected in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result == expected, f"Failed for word1='{word1}', word2='{word2}': expected {expected}, got {result}"
    
    def test_triangle_inequality(self):
        """Test triangle inequality property of edit distance."""
        # For any three strings A, B, C: distance(A,C) <= distance(A,B) + distance(B,C)
        strings = ["abc", "def", "ghi"]
        for i in range(len(strings)):
            for j in range(len(strings)):
                for k in range(len(strings)):
                    if i != j != k:
                        dist_ik = self.solution.minDistance(strings[i], strings[k])
                        dist_ij = self.solution.minDistance(strings[i], strings[j])
                        dist_jk = self.solution.minDistance(strings[j], strings[k])
                        assert dist_ik <= dist_ij + dist_jk, f"Triangle inequality violated for {strings[i]}, {strings[j]}, {strings[k]}"


# Performance benchmark tests
class TestPerformance:
    """Performance tests for the minDistance algorithm."""
    
    def setup_method(self):
        self.solution = Solution()
    
    @pytest.mark.performance
    def test_large_string_performance(self):
        """Test performance with large strings."""
        import time
        
        # Test with moderately large strings
        string1 = "a" * 100 + "b" * 100
        string2 = "b" * 100 + "a" * 100
        
        start_time = time.time()
        result = self.solution.minDistance(string1, string2)
        end_time = time.time()
        
        # Should complete quickly (under 1 second)
        assert end_time - start_time < 1.0
        assert result > 0
    
    @pytest.mark.performance
    def test_worst_case_performance(self):
        """Test worst-case performance scenario."""
        import time
        
        # Worst case: completely different strings
        string1 = "a" * 150
        string2 = "b" * 150
        
        start_time = time.time()
        result = self.solution.minDistance(string1, string2)
        end_time = time.time()
        
        assert end_time - start_time < 2.0
        assert result == 150  # All replacements
    
    @pytest.mark.performance
    def test_complex_pattern_performance(self):
        """Test performance with complex patterns."""
        import time
        
        # Complex alternating pattern
        string1 = "ab" * 75  # 150 characters
        string2 = "ba" * 75  # 150 characters
        
        start_time = time.time()
        result = self.solution.minDistance(string1, string2)
        end_time = time.time()
        
        assert end_time - start_time < 2.0
        assert result > 0


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])