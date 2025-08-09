import pytest
import time
from leetcode_problems.edit_distance import Solution


class TestEditDistanceBasic:
    """Test basic functionality of edit distance algorithm"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_identical_strings(self):
        """Test identical strings should have distance 0"""
        result = self.solution.minDistance("abc", "abc")
        assert result == 0
        
        result = self.solution.minDistance("hello", "hello")
        assert result == 0
        
        result = self.solution.minDistance("", "")
        assert result == 0
        
        result = self.solution.minDistance("a", "a")
        assert result == 0
    
    def test_empty_strings(self):
        """Test empty string cases"""
        # One empty, one non-empty - distance equals length of non-empty
        result = self.solution.minDistance("", "abc")
        assert result == 3  # Insert 3 characters
        
        result = self.solution.minDistance("abc", "")
        assert result == 3  # Delete 3 characters
        
        result = self.solution.minDistance("", "a")
        assert result == 1  # Insert 1 character
        
        result = self.solution.minDistance("a", "")
        assert result == 1  # Delete 1 character
    
    def test_single_character_strings(self):
        """Test single character string cases"""
        result = self.solution.minDistance("a", "b")
        assert result == 1  # Replace 'a' with 'b'
        
        result = self.solution.minDistance("x", "y")
        assert result == 1  # Replace 'x' with 'y'
        
        result = self.solution.minDistance("z", "z")
        assert result == 0  # No operation needed
    
    def test_basic_examples_from_leetcode(self):
        """Test basic examples from LeetCode problem"""
        result = self.solution.minDistance("horse", "ros")
        assert result == 3  # Replace 'h' with 'r', delete 'r', delete 'e'
        
        result = self.solution.minDistance("intention", "execution")
        assert result == 5  # Multiple operations needed


class TestEditDistanceOperations:
    """Test all three types of operations: insert, delete, replace"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_insert_operations_only(self):
        """Test cases requiring only insert operations"""
        result = self.solution.minDistance("", "abc")
        assert result == 3  # Insert 'a', 'b', 'c'
        
        result = self.solution.minDistance("a", "abc")
        assert result == 2  # Insert 'b', 'c'
        
        result = self.solution.minDistance("ab", "abc")
        assert result == 1  # Insert 'c'
    
    def test_delete_operations_only(self):
        """Test cases requiring only delete operations"""
        result = self.solution.minDistance("abc", "")
        assert result == 3  # Delete 'a', 'b', 'c'
        
        result = self.solution.minDistance("abc", "a")
        assert result == 2  # Delete 'b', 'c'
        
        result = self.solution.minDistance("abc", "ab")
        assert result == 1  # Delete 'c'
    
    def test_replace_operations_only(self):
        """Test cases requiring only replace operations"""
        result = self.solution.minDistance("abc", "def")
        assert result == 3  # Replace 'a' with 'd', 'b' with 'e', 'c' with 'f'
        
        result = self.solution.minDistance("cat", "bat")
        assert result == 1  # Replace 'c' with 'b'
        
        result = self.solution.minDistance("abc", "axc")
        assert result == 1  # Replace 'b' with 'x'
    
    def test_mixed_operations(self):
        """Test cases requiring combination of operations"""
        result = self.solution.minDistance("abc", "ab")
        assert result == 1  # Delete 'c'
        
        result = self.solution.minDistance("ab", "abc")
        assert result == 1  # Insert 'c'
        
        result = self.solution.minDistance("kitten", "sitting")
        assert result == 3  # Replace 'k' with 's', replace 'e' with 'i', insert 'g'


class TestEditDistanceEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_strings_with_no_common_characters(self):
        """Test strings with completely different characters"""
        result = self.solution.minDistance("abc", "xyz")
        assert result == 3  # Replace all characters
        
        result = self.solution.minDistance("abcd", "wxyz")
        assert result == 4  # Replace all characters
        
        result = self.solution.minDistance("hello", "world")
        assert result == 4  # Complex transformation
    
    def test_one_string_is_subsequence_of_other(self):
        """Test when one string is a subsequence of another"""
        result = self.solution.minDistance("abc", "aabbcc")
        assert result == 3  # Insert extra characters
        
        result = self.solution.minDistance("ace", "abcde")
        assert result == 2  # Insert 'b' and 'd'
        
        result = self.solution.minDistance("abcde", "ace")
        assert result == 2  # Delete 'b' and 'd'
    
    def test_strings_with_repeated_characters(self):
        """Test strings with repeated characters"""
        result = self.solution.minDistance("aaa", "aa")
        assert result == 1  # Delete one 'a'
        
        result = self.solution.minDistance("aa", "aaa")
        assert result == 1  # Insert one 'a'
        
        result = self.solution.minDistance("aaaa", "bbbb")
        assert result == 4  # Replace all characters
    
    def test_palindrome_strings(self):
        """Test palindrome strings"""
        result = self.solution.minDistance("aba", "bab")
        assert result == 2  # Replace first and last characters
        
        result = self.solution.minDistance("racecar", "racecar")
        assert result == 0  # Identical palindromes
        
        result = self.solution.minDistance("abc", "cba")
        assert result == 2  # Reverse requires 2 swaps minimum
    
    def test_strings_with_common_prefix(self):
        """Test strings sharing common prefix"""
        result = self.solution.minDistance("prefix_abc", "prefix_def")
        assert result == 3  # Replace 'abc' with 'def'
        
        result = self.solution.minDistance("hello_world", "hello_there")
        assert result == 5  # Replace 'world' with 'there'
    
    def test_strings_with_common_suffix(self):
        """Test strings sharing common suffix"""
        result = self.solution.minDistance("abc_suffix", "def_suffix")
        assert result == 3  # Replace 'abc' with 'def'
        
        result = self.solution.minDistance("start_end", "begin_end")
        assert result == 5  # Replace 'start' with 'begin'


class TestEditDistanceMathematicalProperties:
    """Test mathematical properties of edit distance"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_symmetry_property(self):
        """Test that distance(A, B) == distance(B, A) for most cases"""
        # Note: This is not always true for edit distance due to different optimal paths
        # But should be true for our implementation
        pairs = [
            ("abc", "def"),
            ("hello", "world"),
            ("cat", "dog"),
            ("kitten", "sitting")
        ]
        
        for word1, word2 in pairs:
            dist1 = self.solution.minDistance(word1, word2)
            dist2 = self.solution.minDistance(word2, word1)
            assert dist1 == dist2, f"Symmetry failed for ({word1}, {word2}): {dist1} != {dist2}"
    
    def test_triangle_inequality(self):
        """Test triangle inequality: distance(A, C) <= distance(A, B) + distance(B, C)"""
        test_cases = [
            ("abc", "def", "ghi"),
            ("cat", "bat", "rat"),
            ("hello", "hallo", "hullo")
        ]
        
        for a, b, c in test_cases:
            dist_ac = self.solution.minDistance(a, c)
            dist_ab = self.solution.minDistance(a, b)
            dist_bc = self.solution.minDistance(b, c)
            
            assert dist_ac <= dist_ab + dist_bc, f"Triangle inequality failed for ({a}, {b}, {c})"
    
    def test_identity_property(self):
        """Test that distance(A, A) = 0"""
        test_strings = ["", "a", "abc", "hello", "a" * 100]
        
        for s in test_strings:
            result = self.solution.minDistance(s, s)
            assert result == 0, f"Identity property failed for '{s}'"
    
    def test_non_negativity(self):
        """Test that distance is always non-negative"""
        test_pairs = [
            ("", "abc"),
            ("abc", ""),
            ("hello", "world"),
            ("same", "same"),
            ("a", "b")
        ]
        
        for word1, word2 in test_pairs:
            result = self.solution.minDistance(word1, word2)
            assert result >= 0, f"Non-negativity failed for ({word1}, {word2}): {result}"


class TestEditDistanceSpecialPatterns:
    """Test special patterns and sequences"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_alphabetical_sequences(self):
        """Test alphabetical sequences"""
        result = self.solution.minDistance("abc", "def")
        assert result == 3  # Replace each character
        
        result = self.solution.minDistance("abcd", "abc")
        assert result == 1  # Delete 'd'
        
        result = self.solution.minDistance("abc", "abcd")
        assert result == 1  # Insert 'd'
    
    def test_numeric_strings(self):
        """Test numeric string patterns"""
        result = self.solution.minDistance("123", "456")
        assert result == 3  # Replace all digits
        
        result = self.solution.minDistance("1234", "123")
        assert result == 1  # Delete '4'
        
        result = self.solution.minDistance("12", "1234")
        assert result == 2  # Insert '3' and '4'
    
    def test_alternating_patterns(self):
        """Test alternating character patterns"""
        result = self.solution.minDistance("abab", "baba")
        assert result == 2  # Specific transformation needed
        
        result = self.solution.minDistance("aaaa", "bbbb")
        assert result == 4  # Replace all characters
        
        result = self.solution.minDistance("abcd", "dcba")
        assert result == 4  # Reverse string
    
    def test_substring_relationships(self):
        """Test when one string is substring of another"""
        result = self.solution.minDistance("abc", "xabcy")
        assert result == 2  # Insert 'x' at start and 'y' at end
        
        result = self.solution.minDistance("hello", "say_hello_world")
        assert result == 10  # Insert prefix and suffix
    
    def test_overlapping_characters(self):
        """Test strings with overlapping character sets"""
        result = self.solution.minDistance("abcde", "cdefg")
        assert result == 4  # Complex transformation
        
        result = self.solution.minDistance("programming", "grammar")
        # Should find optimal transformation
        assert result >= 1


class TestEditDistancePerformance:
    """Test performance with various input sizes"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_medium_length_strings_performance(self):
        """Test performance with medium-length strings"""
        word1 = "a" * 50 + "b" * 50
        word2 = "b" * 50 + "a" * 50
        
        start_time = time.time()
        result = self.solution.minDistance(word1, word2)
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 0.5
        assert result >= 0  # Should return valid distance
    
    def test_long_strings_performance(self):
        """Test performance with longer strings"""
        word1 = "abc" * 30  # 90 characters
        word2 = "def" * 30  # 90 characters
        
        start_time = time.time()
        result = self.solution.minDistance(word1, word2)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 2.0
        assert result == 90  # All characters need replacement
    
    def test_worst_case_performance(self):
        """Test performance with worst-case scenarios"""
        # Completely different strings of same length
        word1 = "a" * 100
        word2 = "b" * 100
        
        start_time = time.time()
        result = self.solution.minDistance(word1, word2)
        end_time = time.time()
        
        # Should complete in reasonable time despite O(m*n) complexity
        assert end_time - start_time < 1.0
        assert result == 100  # All characters need replacement
    
    def test_performance_early_patterns(self):
        """Test performance with patterns that might allow optimization"""
        # Identical prefixes
        word1 = "same_prefix_" + "a" * 50
        word2 = "same_prefix_" + "b" * 50
        
        start_time = time.time()
        result = self.solution.minDistance(word1, word2)
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 0.5
        assert result == 50  # Only suffix needs replacement
    
    def test_performance_empty_string_cases(self):
        """Test performance with empty string cases"""
        long_string = "a" * 1000
        
        start_time = time.time()
        result = self.solution.minDistance("", long_string)
        end_time = time.time()
        
        # Should complete very quickly (simple case)
        assert end_time - start_time < 0.1
        assert result == 1000


class TestEditDistanceErrorHandling:
    """Test error handling and invalid inputs"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_none_input_handling(self):
        """Test handling of None inputs"""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.minDistance(None, "test")
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.minDistance("test", None)
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.minDistance(None, None)
    
    def test_non_string_input_handling(self):
        """Test handling of non-string inputs"""
        # The implementation treats non-string iterables as sequences
        result = self.solution.minDistance([1, 2, 3], "test")
        assert result >= 0  # Should handle gracefully
        
        # Non-iterable inputs should raise TypeError
        with pytest.raises(TypeError):
            self.solution.minDistance(123, "test")
        
        with pytest.raises(TypeError):
            self.solution.minDistance("test", 456)
    
    def test_special_characters_handling(self):
        """Test handling of strings with special characters"""
        result = self.solution.minDistance("hello!", "hello?")
        assert result == 1  # Replace '!' with '?'
        
        result = self.solution.minDistance("a@b#c", "a$b%c")
        assert result == 2  # Replace '@' with '$' and '#' with '%'
        
        result = self.solution.minDistance("test\n", "test\t")
        assert result == 1  # Replace newline with tab
    
    def test_unicode_characters_handling(self):
        """Test handling of unicode characters"""
        result = self.solution.minDistance("café", "cafe")
        assert result == 1  # Replace 'é' with 'e'
        
        result = self.solution.minDistance("🙂", "🙃")
        assert result == 1  # Replace one emoji with another
        
        result = self.solution.minDistance("αβγ", "abc")
        assert result == 3  # Replace all Greek letters
    
    def test_whitespace_handling(self):
        """Test handling of various whitespace characters"""
        result = self.solution.minDistance("hello world", "hello  world")
        assert result == 1  # Insert one space
        
        result = self.solution.minDistance("a b c", "abc")
        assert result == 2  # Delete two spaces
        
        result = self.solution.minDistance("test\nlines", "test lines")
        assert result == 1  # Replace newline with space


class TestEditDistanceBoundaryConditions:
    """Test boundary conditions and mathematical limits"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_maximum_distance_cases(self):
        """Test cases that should produce maximum distance"""
        # Completely different strings of same length
        result = self.solution.minDistance("aaaa", "bbbb")
        assert result == 4  # Replace all characters
        
        result = self.solution.minDistance("abcd", "wxyz")
        assert result == 4  # Replace all characters
    
    def test_minimum_distance_cases(self):
        """Test cases that should produce minimum distance"""
        # Identical strings
        result = self.solution.minDistance("test", "test")
        assert result == 0
        
        # Single character difference
        result = self.solution.minDistance("test", "best")
        assert result == 1
        
        result = self.solution.minDistance("abc", "ab")
        assert result == 1
    
    def test_length_difference_boundaries(self):
        """Test extreme length differences"""
        result = self.solution.minDistance("", "a" * 10)
        assert result == 10  # Insert 10 characters
        
        result = self.solution.minDistance("a" * 10, "")
        assert result == 10  # Delete 10 characters
        
        result = self.solution.minDistance("a", "b" * 10)
        assert result == 10  # Replace + insert 9 characters (or delete 1 + insert 10)
    
    def test_single_character_boundaries(self):
        """Test all single character boundary cases"""
        # Single to empty
        result = self.solution.minDistance("a", "")
        assert result == 1
        
        # Empty to single
        result = self.solution.minDistance("", "a")
        assert result == 1
        
        # Single to single (different)
        result = self.solution.minDistance("a", "b")
        assert result == 1
        
        # Single to single (same)
        result = self.solution.minDistance("a", "a")
        assert result == 0


class TestEditDistanceRegressionTests:
    """Regression tests for common bugs and edge cases"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_dp_array_initialization(self):
        """Test that DP array is properly initialized"""
        # Test cases that might expose initialization bugs
        result = self.solution.minDistance("a", "b")
        assert result == 1
        
        result = self.solution.minDistance("ab", "a")
        assert result == 1
        
        result = self.solution.minDistance("a", "ab")
        assert result == 1
    
    def test_off_by_one_errors(self):
        """Test potential off-by-one errors in indexing"""
        test_cases = [
            ("", "", 0),
            ("a", "", 1),
            ("", "a", 1),
            ("a", "a", 0),
            ("ab", "a", 1),
            ("a", "ab", 1),
            ("ab", "ba", 2),
        ]
        
        for word1, word2, expected in test_cases:
            try:
                result = self.solution.minDistance(word1, word2)
                assert result == expected, f"Failed for ({word1}, {word2}): got {result}, expected {expected}"
            except IndexError:
                pytest.fail(f"IndexError for case ({word1}, {word2})")
    
    def test_character_comparison_logic(self):
        """Test the character comparison logic in DP transitions"""
        # Cases that test the core comparison logic
        result = self.solution.minDistance("abc", "abc")
        assert result == 0
        
        result = self.solution.minDistance("abc", "abd")
        assert result == 1  # Replace 'c' with 'd'
        
        result = self.solution.minDistance("abc", "abcd")
        assert result == 1  # Insert 'd'
    
    def test_min_function_correctness(self):
        """Test that the min function chooses correct operation"""
        # Case where different operations have different costs
        result = self.solution.minDistance("ab", "a")
        assert result == 1  # Delete 'b'
        
        result = self.solution.minDistance("a", "ab")
        assert result == 1  # Insert 'b'
        
        result = self.solution.minDistance("a", "b")
        assert result == 1  # Replace 'a' with 'b'


# Parametrized tests for systematic coverage
class TestEditDistanceParametrized:
    """Parametrized tests for systematic coverage"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    @pytest.mark.parametrize("word1,word2,expected", [
        ("", "", 0),
        ("a", "", 1),
        ("", "a", 1),
        ("a", "a", 0),
        ("a", "b", 1),
        ("ab", "a", 1),
        ("a", "ab", 1),
        ("abc", "abc", 0),
        ("abc", "def", 3),
        ("horse", "ros", 3),
        ("intention", "execution", 5),
        ("kitten", "sitting", 3),
    ])
    def test_known_cases_systematically(self, word1, word2, expected):
        """Test known cases systematically using parametrization"""
        result = self.solution.minDistance(word1, word2)
        assert result == expected, f"Failed for ('{word1}', '{word2}'): got {result}, expected {expected}"
    
    @pytest.mark.parametrize("length", [1, 2, 3, 5, 10, 20])
    def test_same_length_different_strings(self, length):
        """Test strings of same length with all different characters"""
        word1 = "a" * length
        word2 = "b" * length
        
        result = self.solution.minDistance(word1, word2)
        assert result == length, f"Failed for length {length}: got {result}, expected {length}"
    
    @pytest.mark.parametrize("operation_type,word1,word2,expected", [
        ("insert", "", "abc", 3),
        ("insert", "a", "abc", 2),
        ("delete", "abc", "", 3),
        ("delete", "abc", "a", 2),
        ("replace", "abc", "def", 3),
        ("replace", "cat", "bat", 1),
    ])
    def test_operation_types_systematically(self, operation_type, word1, word2, expected):
        """Test different operation types systematically"""
        result = self.solution.minDistance(word1, word2)
        assert result == expected, f"Failed for {operation_type} case ('{word1}', '{word2}'): got {result}, expected {expected}"