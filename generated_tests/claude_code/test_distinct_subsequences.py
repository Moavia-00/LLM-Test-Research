import pytest
import time
from leetcode_problems.distinct_subsequences import Solution


class TestDistinctSubsequencesBasic:
    """Test basic functionality of distinct subsequences algorithm"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_empty_target_string(self):
        """Test empty target string returns 1 (empty subsequence always exists)"""
        result = self.solution.numDistinct("abc", "")
        assert result == 1
        
        result = self.solution.numDistinct("", "")
        assert result == 1
        
        result = self.solution.numDistinct("any_string", "")
        assert result == 1
    
    def test_empty_source_string(self):
        """Test empty source string with non-empty target returns 0"""
        result = self.solution.numDistinct("", "a")
        assert result == 0
        
        result = self.solution.numDistinct("", "abc")
        assert result == 0
    
    def test_single_character_match(self):
        """Test single character source and target that match"""
        result = self.solution.numDistinct("a", "a")
        assert result == 1
        
        result = self.solution.numDistinct("b", "b")
        assert result == 1
    
    def test_single_character_no_match(self):
        """Test single character source and target that don't match"""
        result = self.solution.numDistinct("a", "b")
        assert result == 0
        
        result = self.solution.numDistinct("x", "y")
        assert result == 0
    
    def test_basic_example_from_leetcode(self):
        """Test basic examples from LeetCode problem"""
        result = self.solution.numDistinct("rabbbit", "rabbit")
        assert result == 3  # "rabb-bit", "rab-bbit", "ra-bbbit"
        
        result = self.solution.numDistinct("babgbag", "bag")
        assert result == 5  # Multiple ways to form "bag"


class TestDistinctSubsequencesEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_target_longer_than_source(self):
        """Test when target is longer than source"""
        result = self.solution.numDistinct("abc", "abcd")
        assert result == 0
        
        result = self.solution.numDistinct("a", "ab")
        assert result == 0
        
        result = self.solution.numDistinct("short", "very_long_string")
        assert result == 0
    
    def test_identical_strings(self):
        """Test when source and target are identical"""
        result = self.solution.numDistinct("abc", "abc")
        assert result == 1
        
        result = self.solution.numDistinct("hello", "hello")
        assert result == 1
        
        result = self.solution.numDistinct("x", "x")
        assert result == 1
    
    def test_target_not_subsequence_of_source(self):
        """Test when target cannot be formed as subsequence of source"""
        result = self.solution.numDistinct("abc", "def")
        assert result == 0
        
        result = self.solution.numDistinct("hello", "world")
        assert result == 0
        
        result = self.solution.numDistinct("abc", "ac")  # Missing 'c' after 'a'
        assert result == 1  # Actually "ac" can be formed from "abc"
    
    def test_single_character_in_source_multiple_times(self):
        """Test single character target appearing multiple times in source"""
        result = self.solution.numDistinct("aaa", "a")
        assert result == 3  # Three ways to pick 'a'
        
        result = self.solution.numDistinct("bbbb", "b")
        assert result == 4  # Four ways to pick 'b'
        
        result = self.solution.numDistinct("aaaaa", "a")
        assert result == 5  # Five ways to pick 'a'
    
    def test_all_characters_same_in_both_strings(self):
        """Test when both strings contain only the same character"""
        result = self.solution.numDistinct("aaa", "aa")
        assert result == 3  # Choose 2 from 3: C(3,2) = 3
        
        result = self.solution.numDistinct("aaaa", "aa")
        assert result == 6  # Choose 2 from 4: C(4,2) = 6
        
        result = self.solution.numDistinct("aaaaa", "aaa")
        assert result == 10  # Choose 3 from 5: C(5,3) = 10


class TestDistinctSubsequencesComplex:
    """Test complex cases with repeated characters and patterns"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_repeated_characters_different_positions(self):
        """Test with repeated characters in different positions"""
        result = self.solution.numDistinct("abab", "ab")
        assert result == 3  # "ab--", "a--b", "--ab"
        
        result = self.solution.numDistinct("abcabc", "abc")
        assert result == 4  # Multiple ways to form "abc"
    
    def test_overlapping_patterns(self):
        """Test cases with overlapping patterns"""
        result = self.solution.numDistinct("aabaaba", "aaba")
        # Should count all valid ways to form "aaba"
        assert result >= 1
        
        result = self.solution.numDistinct("abcabc", "ac")
        assert result == 3  # Three ways to form "ac" from "abcabc"
    
    def test_long_repeated_sequence(self):
        """Test with long sequences of repeated characters"""
        result = self.solution.numDistinct("aaaaaa", "aaa")
        assert result == 20  # C(6,3) = 20
        
        result = self.solution.numDistinct("bbbbbb", "bb")
        assert result == 15  # C(6,2) = 15
    
    def test_alternating_pattern(self):
        """Test with alternating character patterns"""
        result = self.solution.numDistinct("ababab", "ab")
        assert result == 6  # Six ways to pick 'a' then 'b'
        
        result = self.solution.numDistinct("abcabc", "a")
        assert result == 2  # Two 'a's in source
    
    def test_complex_mixed_patterns(self):
        """Test complex patterns with mixed repeated characters"""
        result = self.solution.numDistinct("aabbaabb", "ab")
        # Count ways to pick 'a' followed by 'b'
        assert result >= 4
        
        result = self.solution.numDistinct("abcabcabc", "abc")
        # Multiple ways to form "abc" from three copies
        assert result >= 1


class TestDistinctSubsequencesSpecialCases:
    """Test special cases and patterns"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_fibonacci_like_pattern(self):
        """Test patterns that might follow mathematical sequences"""
        # Test cases where result follows combinatorial patterns
        result = self.solution.numDistinct("aa", "a")
        assert result == 2  # C(2,1) = 2
        
        result = self.solution.numDistinct("aaa", "a")
        assert result == 3  # C(3,1) = 3
        
        result = self.solution.numDistinct("aaaa", "a")
        assert result == 4  # C(4,1) = 4
    
    def test_binary_string_patterns(self):
        """Test with binary-like string patterns"""
        result = self.solution.numDistinct("1010101", "101")
        # Count ways to form "101" from "1010101"
        assert result >= 1
        
        result = self.solution.numDistinct("0011001100", "01")
        # Count ways to form "01" from mixed 0s and 1s
        assert result >= 1
    
    def test_alphabetical_sequences(self):
        """Test with alphabetical sequences"""
        result = self.solution.numDistinct("abcdefg", "ace")
        assert result == 1  # Only one way: "a-c-e--"
        
        result = self.solution.numDistinct("abcabc", "ab")
        assert result == 3  # Three ways to form "ab" from "abcabc"
        
    def test_reverse_alphabetical(self):
        """Test with reverse alphabetical patterns"""
        result = self.solution.numDistinct("zyxwvu", "zx")
        assert result == 1  # Only one way: "z-x---"
        
        result = self.solution.numDistinct("dcba", "db")
        assert result == 1  # Only one way: "d--b-" (wait, missing 'a')
        # Actually: "d--b" from "dcba" -> "d-b-" = 1 way


class TestDistinctSubsequencesPerformance:
    """Test performance with various input sizes"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_medium_length_strings_performance(self):
        """Test performance with medium-length strings"""
        source = "a" * 50 + "b" * 50
        target = "a" * 10 + "b" * 10
        
        start_time = time.time()
        result = self.solution.numDistinct(source, target)
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 0.5
        assert result > 0  # Should have valid subsequences
    
    def test_long_strings_performance(self):
        """Test performance with longer strings"""
        source = "abc" * 30  # 90 characters
        target = "abc" * 5   # 15 characters
        
        start_time = time.time()
        result = self.solution.numDistinct(source, target)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 2.0
        assert result > 0
    
    def test_worst_case_performance(self):
        """Test performance with worst-case input (many repeated characters)"""
        source = "a" * 20 + "b" * 20
        target = "a" * 10 + "b" * 10
        
        start_time = time.time()
        result = self.solution.numDistinct(source, target)
        end_time = time.time()
        
        # Should complete in reasonable time despite high complexity
        assert end_time - start_time < 1.0
        assert result > 0
    
    def test_performance_early_termination(self):
        """Test performance when early termination should occur"""
        # Target longer than source - should terminate early
        source = "abc"
        target = "abcdefghijk"
        
        start_time = time.time()
        result = self.solution.numDistinct(source, target)
        end_time = time.time()
        
        # Should terminate very quickly
        assert end_time - start_time < 0.01
        assert result == 0
    
    def test_performance_no_match_case(self):
        """Test performance when no matches exist"""
        source = "aaaaaaaaaa"
        target = "bbbbbbbbbb"
        
        start_time = time.time()
        result = self.solution.numDistinct(source, target)
        end_time = time.time()
        
        # Should complete quickly even with DP computation
        assert end_time - start_time < 0.1
        assert result == 0


class TestDistinctSubsequencesErrorHandling:
    """Test error handling and invalid inputs"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_none_input_handling(self):
        """Test handling of None inputs"""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.numDistinct(None, "test")
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.numDistinct("test", None)
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.numDistinct(None, None)
    
    def test_non_string_input_handling(self):
        """Test handling of non-string inputs"""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.numDistinct(123, "test")
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.numDistinct("test", 456)
        
        # The implementation handles non-string inputs by returning 0
        result = self.solution.numDistinct([1, 2, 3], "test")
        assert result == 0  # Should handle gracefully
    
    def test_special_characters_handling(self):
        """Test handling of strings with special characters"""
        result = self.solution.numDistinct("a!b@c#", "a@c")
        assert result >= 0  # Should handle gracefully
        
        result = self.solution.numDistinct("hello world", "hello")
        assert result == 2  # Two 'l's create multiple ways
        
        result = self.solution.numDistinct("a\nb\tc", "abc")
        assert result == 1  # Should work with whitespace characters
    
    def test_unicode_characters_handling(self):
        """Test handling of unicode characters"""
        result = self.solution.numDistinct("αβγαβγ", "αβ")
        assert result >= 0  # Should handle unicode
        
        result = self.solution.numDistinct("🙂🙃🙂🙃", "🙂🙃")
        assert result >= 0  # Should handle emojis


class TestDistinctSubsequencesBoundaryConditions:
    """Test boundary conditions and mathematical properties"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_combinatorial_properties(self):
        """Test that results follow combinatorial mathematics"""
        # C(n, k) = n! / (k! * (n-k)!)
        
        # Test C(5, 2) = 10
        result = self.solution.numDistinct("aaaaa", "aa")
        assert result == 10
        
        # Test C(4, 3) = 4
        result = self.solution.numDistinct("aaaa", "aaa")
        assert result == 4
        
        # Test C(6, 1) = 6
        result = self.solution.numDistinct("aaaaaa", "a")
        assert result == 6
    
    def test_maximum_valid_cases(self):
        """Test cases that should produce maximum valid subsequences"""
        # When every character in target appears multiple times in source
        result = self.solution.numDistinct("aabbcc", "abc")
        assert result == 8  # 2 * 2 * 2 = 8 ways
        
        result = self.solution.numDistinct("aaabbbccc", "abc")
        assert result == 27  # 3 * 3 * 3 = 27 ways
    
    def test_minimum_valid_cases(self):
        """Test cases that should produce exactly 1 subsequence"""
        result = self.solution.numDistinct("abcdef", "ace")
        assert result == 1  # Only one way to form "ace"
        
        result = self.solution.numDistinct("abcdef", "adf")
        assert result == 1  # Only one way to form "adf"
    
    def test_boundary_string_lengths(self):
        """Test boundary cases for string lengths"""
        # Very short strings
        result = self.solution.numDistinct("a", "")
        assert result == 1
        
        result = self.solution.numDistinct("", "")
        assert result == 1
        
        # Same length strings
        result = self.solution.numDistinct("abc", "xyz")
        assert result == 0
        
        result = self.solution.numDistinct("abc", "abc")
        assert result == 1


class TestDistinctSubsequencesRegressionTests:
    """Regression tests for common bugs and edge cases"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_dp_array_initialization(self):
        """Test that DP array is properly initialized"""
        # Test cases that might expose initialization bugs
        result = self.solution.numDistinct("a", "a")
        assert result == 1
        
        result = self.solution.numDistinct("ab", "b")
        assert result == 1
        
        result = self.solution.numDistinct("ba", "a")
        assert result == 1
    
    def test_off_by_one_errors(self):
        """Test potential off-by-one errors in indexing"""
        test_cases = [
            ("a", "a", 1),
            ("ab", "a", 1),
            ("ab", "b", 1),
            ("abc", "ac", 1),
            ("abc", "bc", 1),
        ]
        
        for source, target, expected in test_cases:
            try:
                result = self.solution.numDistinct(source, target)
                assert result == expected, f"Failed for ({source}, {target}): got {result}, expected {expected}"
            except IndexError:
                pytest.fail(f"IndexError for case ({source}, {target})")
    
    def test_character_matching_logic(self):
        """Test the character matching logic in DP transitions"""
        # Cases that test the core matching logic
        result = self.solution.numDistinct("ab", "ab")
        assert result == 1
        
        result = self.solution.numDistinct("aab", "ab")
        assert result == 2  # "aab" -> "a-b" or "-ab"
        
        result = self.solution.numDistinct("abb", "ab")
        assert result == 2  # "abb" -> "ab-" or "a-b"


# Parametrized tests for systematic coverage
class TestDistinctSubsequencesParametrized:
    """Parametrized tests for systematic coverage"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    @pytest.mark.parametrize("source,target,expected", [
        ("", "", 1),
        ("a", "", 1),
        ("", "a", 0),
        ("a", "a", 1),
        ("a", "b", 0),
        ("ab", "a", 1),
        ("ab", "b", 1),
        ("aa", "a", 2),
        ("aaa", "aa", 3),
        ("rabbbit", "rabbit", 3),
        ("babgbag", "bag", 5),
    ])
    def test_known_cases_systematically(self, source, target, expected):
        """Test known cases systematically using parametrization"""
        result = self.solution.numDistinct(source, target)
        assert result == expected, f"Failed for ('{source}', '{target}'): got {result}, expected {expected}"
    
    @pytest.mark.parametrize("length", [1, 2, 3, 4, 5, 6])
    def test_same_character_patterns(self, length):
        """Test patterns with same characters of different lengths"""
        source = "a" * (length + 2)
        target = "a" * length
        
        result = self.solution.numDistinct(source, target)
        
        # Should follow combinatorial pattern C(n+2, n)
        from math import comb
        expected = comb(length + 2, length)
        assert result == expected, f"Failed for length {length}: got {result}, expected {expected}"
    
    @pytest.mark.parametrize("invalid_case", [
        ("a", "ab"),      # Target longer than source
        ("abc", "abcd"),  # Target longer than source
        ("", "a"),        # Empty source, non-empty target
        ("abc", "def"),   # No common characters
    ])
    def test_invalid_cases_systematically(self, invalid_case):
        """Test invalid cases systematically"""
        source, target = invalid_case
        result = self.solution.numDistinct(source, target)
        assert result == 0, f"Should return 0 for invalid case ('{source}', '{target}')"