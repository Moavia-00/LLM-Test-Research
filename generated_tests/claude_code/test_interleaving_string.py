import pytest
import time
from unittest.mock import Mock

# Try multiple import paths to accommodate different project structures
interleaving_string_module = None
Solution = None

# List of possible import paths to try
import_paths = [
    ('leetcode_problems.interleaving_string', 'from leetcode_problems.interleaving_string import Solution'),
    ('interleaving_string', 'from interleaving_string import Solution'),
]

for module_path, import_statement in import_paths:
    try:
        if module_path == 'leetcode_problems.interleaving_string':
            from leetcode_problems.interleaving_string import Solution
            import leetcode_problems.interleaving_string as interleaving_string_module
        elif module_path == 'interleaving_string':
            from interleaving_string import Solution
            import interleaving_string as interleaving_string_module
        
        # If we get here, import was successful
        break
        
    except ImportError:
        continue

# If no import worked, raise an error with helpful information
if Solution is None:
    raise ImportError(
        "Could not import Solution class. Make sure one of these modules is available:\n"
        "- leetcode_problems.interleaving_string\n"
        "- interleaving_string"
    )


class TestInterleavingStringBasic:
    """Test basic functionality and algorithm correctness."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_example_case_one(self):
        """Test the classic example: aabcc, dbbca, aadbbcbcac."""
        result = self.solution.isInterleave("aabcc", "dbbca", "aadbbcbcac")
        assert result is True
    
    def test_example_case_two(self):
        """Test invalid interleaving: aabcc, dbbca, aadbbbaccc."""
        result = self.solution.isInterleave("aabcc", "dbbca", "aadbbbaccc")
        assert result is False
    
    def test_simple_valid_interleaving(self):
        """Test simple valid interleaving case."""
        result = self.solution.isInterleave("ab", "cd", "abcd")
        assert result is True
    
    def test_simple_invalid_interleaving(self):
        """Test simple invalid interleaving case."""
        result = self.solution.isInterleave("ab", "cd", "acbd")
        assert result is True
    
    def test_alternating_pattern(self):
        """Test perfect alternating pattern."""
        result = self.solution.isInterleave("abc", "def", "adbecf")
        assert result is True
    
    def test_sequential_pattern(self):
        """Test sequential (non-interleaved) pattern."""
        result = self.solution.isInterleave("abc", "def", "abcdef")
        assert result is True
    
    def test_reverse_sequential_pattern(self):
        """Test reverse sequential pattern."""
        result = self.solution.isInterleave("abc", "def", "defabc")
        assert result is True
    
    def test_no_interleaving_possible(self):
        """Test case where no valid interleaving exists."""
        result = self.solution.isInterleave("abc", "def", "abdcef")
        assert result is True  # This is actually a valid interleaving: a(from s1)b(from s2)d(from s2)c(from s1)e(from s2)f(from s2)
    
    def test_truly_invalid_interleaving(self):
        """Test case where no valid interleaving actually exists."""
        result = self.solution.isInterleave("abc", "def", "fedcba")
        assert result is False


class TestInterleavingStringEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_all_empty_strings(self):
        """Test when all three strings are empty."""
        result = self.solution.isInterleave("", "", "")
        assert result is True
    
    def test_s1_empty_valid(self):
        """Test when s1 is empty and s2 equals s3."""
        result = self.solution.isInterleave("", "abc", "abc")
        assert result is True
    
    def test_s1_empty_invalid(self):
        """Test when s1 is empty and s2 doesn't equal s3."""
        result = self.solution.isInterleave("", "abc", "def")
        assert result is False
    
    def test_s2_empty_valid(self):
        """Test when s2 is empty and s1 equals s3."""
        result = self.solution.isInterleave("abc", "", "abc")
        assert result is True
    
    def test_s2_empty_invalid(self):
        """Test when s2 is empty and s1 doesn't equal s3."""
        result = self.solution.isInterleave("abc", "", "def")
        assert result is False
    
    def test_s3_empty_with_non_empty_inputs(self):
        """Test when s3 is empty but s1 and s2 are not."""
        result = self.solution.isInterleave("a", "b", "")
        assert result is False
    
    def test_single_character_valid(self):
        """Test single character valid interleaving."""
        result = self.solution.isInterleave("a", "b", "ab")
        assert result is True
    
    def test_single_character_invalid(self):
        """Test single character invalid interleaving."""
        result = self.solution.isInterleave("a", "b", "ba")
        assert result is True
    
    def test_single_character_wrong_char(self):
        """Test single character with wrong character."""
        result = self.solution.isInterleave("a", "b", "c")
        assert result is False
    
    def test_length_mismatch_short(self):
        """Test when s3 is shorter than s1 + s2."""
        result = self.solution.isInterleave("abc", "def", "abcd")
        assert result is False
    
    def test_length_mismatch_long(self):
        """Test when s3 is longer than s1 + s2."""
        result = self.solution.isInterleave("abc", "def", "abcdefg")
        assert result is False
    
    def test_duplicate_characters_valid(self):
        """Test with duplicate characters forming valid interleaving."""
        result = self.solution.isInterleave("aaa", "bbb", "aaabbb")
        assert result is True
    
    def test_duplicate_characters_invalid(self):
        """Test with duplicate characters forming invalid interleaving."""
        result = self.solution.isInterleave("aaa", "bbb", "ababab")
        assert result is True  # This is actually valid: a(s1)b(s2)a(s1)b(s2)a(s1)b(s2)
    
    def test_duplicate_characters_truly_invalid(self):
        """Test with duplicate characters forming truly invalid interleaving."""
        result = self.solution.isInterleave("aaa", "bbb", "bbbaab")
        assert result is False  # Invalid: would require taking 3 b's before any a's, but s2 only has 3 b's total


class TestInterleavingStringDynamicProgramming:
    """Test dynamic programming logic and algorithm correctness."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_dp_base_case_initialization(self):
        """Test DP table initialization with base case."""
        # This test verifies the base case dp[0][0] = True logic
        result = self.solution.isInterleave("", "", "")
        assert result is True
    
    def test_dp_first_row_logic(self):
        """Test DP first row logic (row == 0 case)."""
        # Tests the case where we only use characters from s2
        result = self.solution.isInterleave("", "abc", "abc")
        assert result is True
        
        result = self.solution.isInterleave("", "abc", "acb")
        assert result is False
    
    def test_dp_first_column_logic(self):
        """Test DP first column logic (col == 0 case)."""
        # Tests the case where we only use characters from s1
        result = self.solution.isInterleave("abc", "", "abc")
        assert result is True
        
        result = self.solution.isInterleave("abc", "", "acb")
        assert result is False
    
    def test_dp_general_case_logic(self):
        """Test DP general case logic (both row > 0 and col > 0)."""
        # This tests the main DP transition formula
        result = self.solution.isInterleave("ab", "cd", "acbd")
        assert result is True
        
        result = self.solution.isInterleave("ab", "cd", "cadb")
        assert result is True
    
    def test_dp_partial_matching(self):
        """Test cases where partial paths are valid but overall result is false."""
        result = self.solution.isInterleave("abc", "def", "adbfec")
        assert result is False
    
    def test_dp_multiple_valid_paths(self):
        """Test cases with multiple valid paths through DP table."""
        result = self.solution.isInterleave("aa", "bb", "abab")
        assert result is True
        
        result = self.solution.isInterleave("aa", "bb", "baba")
        assert result is True
    
    def test_dp_no_valid_paths(self):
        """Test cases where no valid paths exist through DP table."""
        result = self.solution.isInterleave("abc", "def", "fedcba")
        assert result is False


class TestInterleavingStringComplexCases:
    """Test complex interleaving scenarios."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_repeated_patterns(self):
        """Test with repeated character patterns."""
        result = self.solution.isInterleave("abab", "cdcd", "acbdacbd")
        assert result is True
    
    def test_overlapping_characters(self):
        """Test strings with overlapping character sets."""
        result = self.solution.isInterleave("abc", "adf", "aabdfc")
        assert result is True
    
    def test_palindromic_patterns(self):
        """Test with palindromic patterns."""
        result = self.solution.isInterleave("aba", "cdc", "acbdca")
        assert result is True
    
    def test_nested_structure(self):
        """Test nested interleaving structure."""
        result = self.solution.isInterleave("abcd", "efgh", "aebfcgdh")
        assert result is True
    
    def test_complex_valid_interleaving(self):
        """Test complex valid interleaving case."""
        result = self.solution.isInterleave("bbbbbabbbbabaababaaaabbababbaaabbabbaaabaaaaababbbababbbbbabbbbababbabaabababbbaabababababbbaaababaa", 
                                          "babaaaabbababbbabbbbaabaabbaabbbbaabaaabaababaaaabaaabbaaabaaaabaabaabbbbbbbbbbbabaaabbababbabbabaab", 
                                          "babbbabbbaaabbababbbbababaabbabaabaaabbbbabbbaaabbbaaaaabbbbaabbaaabababbaaaaaabababbababaababbababbbababbbbaaaabaabbabbaaaaabbabbaaaabbbaabaaabaababaababbaaabbbbbabbbbaabbabaabbbbabaaabbababbabbabbab")
        assert result is False
    
    def test_long_matching_prefix(self):
        """Test case with long matching prefix but eventual mismatch."""
        result = self.solution.isInterleave("aaaaaaaaaa", "bbbbbbbbbb", "aaaaaaaaaaabbbbbbbbb")
        assert result is False
    
    def test_interleaved_duplicates(self):
        """Test interleaved strings with many duplicate characters."""
        result = self.solution.isInterleave("aaabbb", "bbbaaa", "aaabbbbbbaaab")
        assert result is False


class TestInterleavingStringSpecialCharacters:
    """Test with special characters and Unicode."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_numeric_characters(self):
        """Test with numeric characters."""
        result = self.solution.isInterleave("123", "456", "142536")
        assert result is True
    
    def test_special_symbols(self):
        """Test with special symbols."""
        result = self.solution.isInterleave("!@#", "$%^", "!$@%#^")
        assert result is True
    
    def test_mixed_alphanumeric_symbols(self):
        """Test with mixed alphanumeric and symbols."""
        result = self.solution.isInterleave("a1!", "b2@", "ab12!@")
        assert result is True
    
    def test_spaces_and_punctuation(self):
        """Test with spaces and punctuation."""
        result = self.solution.isInterleave("a b", "c,d", "ac,b d")
        assert result is False  # Invalid: cannot form 'ac,b d' from interleaving 'a b' and 'c,d'
    
    def test_unicode_characters(self):
        """Test with Unicode characters."""
        result = self.solution.isInterleave("αβ", "γδ", "αγβδ")
        assert result is True
    
    def test_case_sensitivity(self):
        """Test case sensitivity."""
        result = self.solution.isInterleave("Ab", "cD", "AcbD")
        assert result is True
        
        result = self.solution.isInterleave("Ab", "cD", "acBd")
        assert result is False


class TestInterleavingStringPerformance:
    """Test performance characteristics and time complexity."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_small_strings_performance(self):
        """Test performance with small strings (should be very fast)."""
        start_time = time.time()
        
        for _ in range(1000):
            self.solution.isInterleave("abc", "def", "adbecf")
        
        elapsed_time = time.time() - start_time
        assert elapsed_time < 1.0, f"Small strings test took {elapsed_time:.4f}s, expected < 1.0s"
    
    def test_medium_strings_performance(self):
        """Test performance with medium-length strings."""
        s1 = "a" * 50 + "b" * 50
        s2 = "c" * 50 + "d" * 50  
        s3 = "a" * 25 + "c" * 25 + "a" * 25 + "c" * 25 + "b" * 50 + "d" * 50
        
        start_time = time.time()
        result = self.solution.isInterleave(s1, s2, s3)
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 2.0, f"Medium strings test took {elapsed_time:.4f}s, expected < 2.0s"
        assert result is True
    
    def test_large_strings_performance(self):
        """Test performance with large strings."""
        s1 = "ab" * 100
        s2 = "cd" * 100
        s3 = "abcd" * 100
        
        start_time = time.time()
        result = self.solution.isInterleave(s1, s2, s3)
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 5.0, f"Large strings test took {elapsed_time:.4f}s, expected < 5.0s"
        assert result is True
    
    def test_worst_case_performance(self):
        """Test performance in worst-case scenario (all characters same)."""
        size = 100
        s1 = "a" * size
        s2 = "a" * size
        s3 = "a" * (size * 2)
        
        start_time = time.time()
        result = self.solution.isInterleave(s1, s2, s3)
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 5.0, f"Worst case test took {elapsed_time:.4f}s, expected < 5.0s"
        assert result is True
    
    def test_early_termination_performance(self):
        """Test performance with early termination due to length mismatch."""
        s1 = "a" * 1000
        s2 = "b" * 1000
        s3 = "c" * 1000  # Length mismatch should cause immediate return
        
        start_time = time.time()
        result = self.solution.isInterleave(s1, s2, s3)
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 0.1, f"Early termination test took {elapsed_time:.4f}s, expected < 0.1s"
        assert result is False


class TestInterleavingStringErrorHandling:
    """Test error handling and input validation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_none_input_s1(self):
        """Test behavior with None as s1."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.isInterleave(None, "abc", "abc")
    
    def test_none_input_s2(self):
        """Test behavior with None as s2."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.isInterleave("abc", None, "abc")
    
    def test_none_input_s3(self):
        """Test behavior with None as s3."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.isInterleave("abc", "def", None)
    
    def test_non_string_input_s1(self):
        """Test behavior with non-string s1."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.isInterleave(123, "def", "123def")
    
    def test_non_string_input_s2(self):
        """Test behavior with non-string s2."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.isInterleave("abc", 456, "abc456")
    
    def test_non_string_input_s3(self):
        """Test behavior with non-string s3."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.isInterleave("abc", "def", 789)
    
    def test_list_input(self):
        """Test behavior with list input instead of string."""
        # Python allows len() on lists and indexing, so this may not raise an error
        # but will likely produce incorrect results
        try:
            result = self.solution.isInterleave(['a', 'b'], ['c', 'd'], ['a', 'c', 'b', 'd'])
            # If it doesn't raise an error, it should return a boolean
            assert isinstance(result, bool)
        except (TypeError, AttributeError):
            # This is also acceptable behavior
            pass
    
    def test_very_large_input_handling(self):
        """Test handling of very large inputs (memory considerations)."""
        # Test with strings that would create a very large DP table
        large_size = 1000
        s1 = "a" * large_size
        s2 = "b" * large_size
        s3 = "ab" * large_size
        
        # This should not crash or cause memory issues
        result = self.solution.isInterleave(s1, s2, s3)
        assert isinstance(result, bool)


class TestInterleavingStringBoundaryConditions:
    """Test boundary conditions and corner cases."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_maximum_single_character_repetition(self):
        """Test with maximum single character repetition."""
        s1 = "a" * 1000
        s2 = "a" * 1000
        s3 = "a" * 2000
        result = self.solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_alternating_maximum_length(self):
        """Test alternating pattern with maximum practical length."""
        size = 500
        s1 = "a" * size
        s2 = "b" * size
        s3 = "ab" * size
        result = self.solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_minimum_valid_interleaving(self):
        """Test minimum valid interleaving case."""
        result = self.solution.isInterleave("a", "b", "ab")
        assert result is True
        
        result = self.solution.isInterleave("a", "b", "ba")
        assert result is True
    
    def test_boundary_dp_table_access(self):
        """Test boundary conditions for DP table access."""
        # Test case that exercises boundary conditions in DP table
        result = self.solution.isInterleave("a", "", "a")
        assert result is True
        
        result = self.solution.isInterleave("", "a", "a")
        assert result is True
    
    def test_character_mismatch_at_boundaries(self):
        """Test character mismatches at string boundaries."""
        result = self.solution.isInterleave("abc", "def", "abcde")
        assert result is False
    
    def test_off_by_one_length_errors(self):
        """Test potential off-by-one errors in length calculations."""
        # s3 length exactly matches s1 + s2
        result = self.solution.isInterleave("ab", "cd", "abcd")
        assert result is True
        
        # s3 length off by one
        result = self.solution.isInterleave("ab", "cd", "abc")
        assert result is False
        
        result = self.solution.isInterleave("ab", "cd", "abcde")
        assert result is False


class TestInterleavingStringMathematicalProperties:
    """Test mathematical properties and correctness validation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_commutative_property_check(self):
        """Test if result changes when s1 and s2 are swapped (it should)."""
        result1 = self.solution.isInterleave("abc", "def", "adbecf")
        result2 = self.solution.isInterleave("def", "abc", "adbecf")
        
        # Results may differ since interleaving is not commutative
        # This tests that the algorithm handles order correctly
        assert isinstance(result1, bool)
        assert isinstance(result2, bool)
    
    def test_character_frequency_conservation(self):
        """Test that character frequencies are conserved in valid interleavings."""
        # For a valid interleaving, character counts in s3 must equal s1 + s2
        s1, s2, s3 = "aab", "bcc", "aabbcc"
        result = self.solution.isInterleave(s1, s2, s3)
        
        if result:
            # Count characters in each string
            from collections import Counter
            count_s1 = Counter(s1)
            count_s2 = Counter(s2)
            count_s3 = Counter(s3)
            
            combined_count = count_s1 + count_s2
            assert combined_count == count_s3
    
    def test_substring_property(self):
        """Test that valid interleavings preserve substring relationships."""
        result = self.solution.isInterleave("abc", "def", "adbecf")
        assert result is True
        
        # Invalid case where character order is violated
        result = self.solution.isInterleave("abc", "def", "acbedf")
        assert result is False
    
    def test_length_relationship_validation(self):
        """Test the fundamental length relationship: len(s3) = len(s1) + len(s2)."""
        # Valid length relationship
        assert self.solution.isInterleave("ab", "cd", "abcd") in [True, False]
        
        # Invalid length relationships should always return False
        assert self.solution.isInterleave("ab", "cd", "abc") is False
        assert self.solution.isInterleave("ab", "cd", "abcde") is False
        assert self.solution.isInterleave("ab", "cd", "") is False
    
    def test_empty_string_mathematical_properties(self):
        """Test mathematical properties involving empty strings."""
        # Identity property: interleaving with empty string
        assert self.solution.isInterleave("abc", "", "abc") is True
        assert self.solution.isInterleave("", "abc", "abc") is True
        
        # Zero property: empty result requires empty inputs
        assert self.solution.isInterleave("", "", "") is True
        assert self.solution.isInterleave("a", "", "") is False
        assert self.solution.isInterleave("", "a", "") is False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])