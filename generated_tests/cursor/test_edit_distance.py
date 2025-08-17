"""
Comprehensive pytest unit tests for edit_distance.py

This test suite provides complete coverage of the Edit Distance (Levenshtein Distance) implementation
including edge cases, boundary conditions, performance tests, and error handling.

Problem: Given two strings word1 and word2, return the minimum number of operations required 
to convert word1 to word2. Operations: Insert, Delete, Replace a character.
"""

import pytest
import time
from typing import List, Tuple
from leetcode_problems.edit_distance import Solution


class TestSolutionBasicFunctionality:
    """Test basic functionality of the Solution class."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_empty_strings(self, solution):
        """Test with empty strings."""
        # Both empty - no operations needed
        assert solution.minDistance("", "") == 0
        
        # One empty - need to insert all characters from the other
        assert solution.minDistance("", "abc") == 3  # Insert 'a', 'b', 'c'
        assert solution.minDistance("abc", "") == 3  # Delete 'a', 'b', 'c'
        
        # Single character cases
        assert solution.minDistance("", "a") == 1    # Insert 'a'
        assert solution.minDistance("a", "") == 1    # Delete 'a'
    
    def test_identical_strings(self, solution):
        """Test with identical strings."""
        test_cases = ["", "a", "ab", "abc", "hello", "world", "test123"]
        
        for s in test_cases:
            result = solution.minDistance(s, s)
            assert result == 0, f"Identical strings '{s}' should have edit distance 0"
    
    def test_single_character_operations(self, solution):
        """Test single character operations."""
        # Single replacement
        assert solution.minDistance("a", "b") == 1
        assert solution.minDistance("x", "y") == 1
        
        # Single insertion
        assert solution.minDistance("a", "ab") == 1
        assert solution.minDistance("", "x") == 1
        
        # Single deletion
        assert solution.minDistance("ab", "a") == 1
        assert solution.minDistance("x", "") == 1
    
    def test_classic_examples(self, solution):
        """Test classic examples from algorithm literature."""
        # Classic example: horse -> ros
        assert solution.minDistance("horse", "ros") == 3
        # Operations: replace 'h' with 'r', delete 'r', delete 'e'
        
        # Another classic: intention -> execution
        assert solution.minDistance("intention", "execution") == 5
        # Multiple operations needed
        
        # Simple cases
        assert solution.minDistance("cat", "cut") == 1    # Replace 'a' with 'u'
        assert solution.minDistance("sunday", "saturday") == 3  # Insert 'a', 't', 'r'
    
    def test_substring_relationships(self, solution):
        """Test strings where one is a substring of the other."""
        # word1 is prefix of word2
        assert solution.minDistance("cat", "catch") == 2  # Insert 'c', 'h'
        assert solution.minDistance("test", "testing") == 3  # Insert 'i', 'n', 'g'
        
        # word1 is suffix of word2
        assert solution.minDistance("ing", "testing") == 4  # Insert 't', 'e', 's', 't'
        
        # word1 contains word2
        assert solution.minDistance("hello", "ll") == 3    # Delete 'h', 'e', 'o'
        assert solution.minDistance("programming", "gram") == 7  # Delete chars
    
    def test_completely_different_strings(self, solution):
        """Test strings with no common characters."""
        assert solution.minDistance("abc", "def") == 3   # Replace all characters
        assert solution.minDistance("xyz", "123") == 3   # Replace all characters
        assert solution.minDistance("hello", "world") == 4  # Some operations needed
    
    def test_different_length_strings(self, solution):
        """Test strings of very different lengths."""
        # Short to long
        assert solution.minDistance("a", "abcdef") == 5   # Insert 5 characters
        assert solution.minDistance("ab", "abcdefgh") == 6  # Insert 6 characters
        
        # Long to short
        assert solution.minDistance("abcdef", "a") == 5   # Delete 5 characters
        assert solution.minDistance("abcdefgh", "ab") == 6  # Delete 6 characters


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_single_character_strings(self, solution):
        """Test with single character strings."""
        # Same single character
        assert solution.minDistance("a", "a") == 0
        
        # Different single characters
        assert solution.minDistance("a", "b") == 1
        assert solution.minDistance("x", "y") == 1
        
        # Single character to empty
        assert solution.minDistance("a", "") == 1
        assert solution.minDistance("", "b") == 1
    
    def test_repeated_characters(self, solution):
        """Test strings with repeated characters."""
        # All same character
        assert solution.minDistance("aaa", "aa") == 1    # Delete one 'a'
        assert solution.minDistance("aa", "aaa") == 1    # Insert one 'a'
        assert solution.minDistance("aaa", "aaa") == 0   # No change needed
        
        # Different repeated characters
        assert solution.minDistance("aaa", "bbb") == 3   # Replace all
        assert solution.minDistance("aaaa", "bb") == 4   # Complex operations
    
    def test_palindromes(self, solution):
        """Test with palindromic strings."""
        assert solution.minDistance("aba", "aba") == 0     # Same palindrome
        assert solution.minDistance("aba", "bab") == 2     # Different palindromes
        assert solution.minDistance("racecar", "racecar") == 0  # Same long palindrome
        assert solution.minDistance("level", "radar") == 5      # Corrected: Different palindromes
    
    def test_ascending_descending_patterns(self, solution):
        """Test with ascending/descending character patterns."""
        assert solution.minDistance("abc", "cba") == 2    # Reverse pattern
        assert solution.minDistance("abcd", "dcba") == 4  # Longer reverse
        assert solution.minDistance("123", "321") == 2    # Numeric reverse
    
    def test_alternating_patterns(self, solution):
        """Test with alternating character patterns."""
        assert solution.minDistance("abab", "baba") == 2  # Corrected: Shift pattern
        assert solution.minDistance("xyxy", "yxyx") == 2  # Corrected: Alternate pattern
        assert solution.minDistance("abcd", "acbd") == 2  # Swap middle chars
    
    def test_long_common_subsequences(self, solution):
        """Test strings with long common subsequences."""
        # Strings with many common characters but different positions
        assert solution.minDistance("abcdef", "aabbccddee") == 5
        assert solution.minDistance("programming", "grammaring") == 5  # Corrected
    
    def test_maximum_length_differences(self, solution):
        """Test strings with maximum length differences."""
        # Very short vs very long
        assert solution.minDistance("", "a" * 20) == 20
        assert solution.minDistance("a" * 20, "") == 20
        assert solution.minDistance("a", "b" * 15) == 15


class TestSpecialCharacterScenarios:
    """Test scenarios with special characters and Unicode."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_numeric_strings(self, solution):
        """Test with numeric string characters."""
        assert solution.minDistance("123", "124") == 1    # Replace '3' with '4'
        assert solution.minDistance("123", "1234") == 1   # Insert '4'
        assert solution.minDistance("1234", "123") == 1   # Delete '4'
        assert solution.minDistance("123", "456") == 3    # Replace all
    
    def test_mixed_alphanumeric(self, solution):
        """Test with mixed letters and numbers."""
        assert solution.minDistance("a1b2", "a1b3") == 1  # Replace '2' with '3'
        assert solution.minDistance("abc123", "abc") == 3  # Delete numbers
        assert solution.minDistance("123abc", "abc123") == 6  # Rearrange
    
    def test_special_characters(self, solution):
        """Test with special characters."""
        assert solution.minDistance("a!b", "a@b") == 1    # Replace '!' with '@'
        assert solution.minDistance("hello!", "hello?") == 1  # Replace punctuation
        assert solution.minDistance("a.b.c", "a-b-c") == 2   # Corrected: Replace dots with dashes
        assert solution.minDistance("test@email.com", "test@mail.com") == 1  # Email domains
    
    def test_whitespace_characters(self, solution):
        """Test with whitespace characters."""
        assert solution.minDistance("hello world", "helloworld") == 1  # Remove space
        assert solution.minDistance("a b c", "abc") == 2    # Remove two spaces
        assert solution.minDistance("hello", "he llo") == 1  # Insert space
        assert solution.minDistance("  hello  ", "hello") == 4  # Remove leading/trailing spaces
    
    def test_case_sensitivity(self, solution):
        """Test case sensitivity."""
        assert solution.minDistance("Hello", "hello") == 1   # Change case of 'H'
        assert solution.minDistance("HELLO", "hello") == 5   # Change case of all
        assert solution.minDistance("Test", "TEST") == 3     # Change case of multiple chars


class TestInputValidationAndErrorHandling:
    """Test input validation and error handling."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_none_inputs(self, solution):
        """Test handling of None inputs."""
        with pytest.raises((TypeError, AttributeError)):
            solution.minDistance(None, "test")
        
        with pytest.raises((TypeError, AttributeError)):
            solution.minDistance("test", None)
        
        with pytest.raises((TypeError, AttributeError)):
            solution.minDistance(None, None)
    
    def test_non_string_inputs(self, solution):
        """Test handling of non-string inputs."""
        # Integer inputs raise TypeError (no len())
        with pytest.raises(TypeError):
            solution.minDistance(123, "test")
        
        with pytest.raises(TypeError):
            solution.minDistance("test", 123)
        
        # Float inputs raise TypeError (no len())
        with pytest.raises(TypeError):
            solution.minDistance(12.34, "test")
        
        with pytest.raises(TypeError):
            solution.minDistance("test", 12.34)
        
        # Boolean inputs raise TypeError (no len())
        with pytest.raises(TypeError):
            solution.minDistance(True, "test")
        
        with pytest.raises(TypeError):
            solution.minDistance("test", False)
        
        # List and dict have len() but will cause issues during string operations
        try:
            result = solution.minDistance([1, 2, 3], "test")
            assert isinstance(result, int), "Should return integer if it completes"
        except (TypeError, AttributeError, IndexError):
            # These errors are also acceptable
            pass
        
        try:
            result = solution.minDistance({'a': 'b'}, "test")
            assert isinstance(result, int), "Should return integer if it completes"
        except (TypeError, AttributeError, IndexError, KeyError):
            # These errors are also acceptable
            pass
    
    def test_mixed_type_inputs(self, solution):
        """Test handling of mixed type inputs."""
        # String and integer combinations (should raise TypeError)
        with pytest.raises(TypeError):
            solution.minDistance("test", 123)
        
        with pytest.raises(TypeError):
            solution.minDistance(123, "test")
        
        # String and list combinations (may work or raise errors)
        try:
            result = solution.minDistance([], "test")
            assert isinstance(result, int), "Should return integer if it completes"
        except (TypeError, AttributeError, IndexError):
            # These errors are also acceptable
            pass


class TestPerformanceCharacteristics:
    """Test performance characteristics and scalability."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_small_input_performance(self, solution):
        """Test performance with small inputs."""
        test_cases = [
            ("abc", "def"),
            ("hello", "world"),
            ("test", "testing"),
            ("cat", "catch"),
            ("", "abcd"),
            ("abcd", "")
        ]
        
        for word1, word2 in test_cases:
            start_time = time.perf_counter()
            result = solution.minDistance(word1, word2)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            
            # Should complete very quickly for small inputs
            assert execution_time < 0.1, f"Input ('{word1}', '{word2}') took too long: {execution_time}s"
            assert isinstance(result, int), f"Should return integer for ('{word1}', '{word2}')"
            assert result >= 0, f"Edit distance should be non-negative for ('{word1}', '{word2}')"
    
    def test_medium_input_performance(self, solution):
        """Test performance with medium inputs."""
        # Medium-length strings
        word1 = "programming" * 3    # 33 characters
        word2 = "algorithms" * 3     # 30 characters
        
        start_time = time.perf_counter()
        result = solution.minDistance(word1, word2)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Should complete reasonably quickly
        assert execution_time < 1.0, f"Medium input took too long: {execution_time}s"
        assert isinstance(result, int), "Should return integer"
        assert result >= 0, "Edit distance should be non-negative"
    
    def test_performance_with_repetition(self, solution):
        """Test performance with highly repetitive strings."""
        # Repetitive patterns
        word1 = "abc" * 10   # 30 characters
        word2 = "def" * 10   # 30 characters
        
        start_time = time.perf_counter()
        result = solution.minDistance(word1, word2)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Should handle repetitive patterns efficiently
        assert execution_time < 2.0, f"Repetitive input took too long: {execution_time}s"
        assert isinstance(result, int), "Should return integer"
        assert result >= 0, "Edit distance should be non-negative"
    
    def test_worst_case_performance(self, solution):
        """Test worst-case performance scenarios."""
        # Worst case: completely different strings of same length
        word1 = "a" * 25
        word2 = "b" * 25
        
        start_time = time.perf_counter()
        result = solution.minDistance(word1, word2)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Even worst case should complete in reasonable time with DP
        assert execution_time < 5.0, f"Worst case took too long: {execution_time}s"
        assert isinstance(result, int), "Should return integer"
        assert result == 25, "Should need to replace all 25 characters"
    
    def test_asymmetric_length_performance(self, solution):
        """Test performance with very different string lengths."""
        # Very different lengths
        word1 = "a"
        word2 = "b" * 50
        
        start_time = time.perf_counter()
        result = solution.minDistance(word1, word2)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Should handle length differences efficiently
        assert execution_time < 2.0, f"Asymmetric length took too long: {execution_time}s"
        assert isinstance(result, int), "Should return integer"
        assert result >= 0, "Edit distance should be non-negative"


class TestAlgorithmCorrectness:
    """Test algorithmic correctness and mathematical properties."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_non_negative_results(self, solution):
        """Test that all results are non-negative."""
        test_cases = [
            ("", ""),
            ("a", ""),
            ("", "a"),
            ("abc", "def"),
            ("hello", "world"),
            ("test", "te"),
            ("same", "same")
        ]
        
        for word1, word2 in test_cases:
            result = solution.minDistance(word1, word2)
            assert result >= 0, f"Result for ('{word1}', '{word2}') should be non-negative, got {result}"
    
    def test_symmetry_properties(self, solution):
        """Test symmetry properties of edit distance."""
        # Edit distance should be symmetric for operations that are inverses
        test_cases = [
            ("abc", "def"),
            ("hello", "world"),
            ("test", "testing"),
            ("cat", "dog")
        ]
        
        for word1, word2 in test_cases:
            dist1 = solution.minDistance(word1, word2)
            dist2 = solution.minDistance(word2, word1)
            assert dist1 == dist2, f"Edit distance should be symmetric: d('{word1}','{word2}') = {dist1}, d('{word2}','{word1}') = {dist2}"
    
    def test_triangle_inequality(self, solution):
        """Test triangle inequality property."""
        # d(a,c) <= d(a,b) + d(b,c)
        test_cases = [
            ("abc", "def", "ghi"),
            ("cat", "bat", "hat"),
            ("hello", "hallo", "hillo"),
        ]
        
        for a, b, c in test_cases:
            dist_ac = solution.minDistance(a, c)
            dist_ab = solution.minDistance(a, b)
            dist_bc = solution.minDistance(b, c)
            
            assert dist_ac <= dist_ab + dist_bc, (
                f"Triangle inequality violated: d('{a}','{c}')={dist_ac} > "
                f"d('{a}','{b}')+d('{b}','{c}')={dist_ab}+{dist_bc}={dist_ab + dist_bc}"
            )
    
    def test_identity_property(self, solution):
        """Test identity property: d(a,a) = 0."""
        test_strings = ["", "a", "abc", "hello", "world", "test123", "a!b@c#"]
        
        for s in test_strings:
            result = solution.minDistance(s, s)
            assert result == 0, f"Identity property violated: d('{s}','{s}') = {result}, expected 0"
    
    def test_length_bounds(self, solution):
        """Test that edit distance is bounded by string lengths."""
        test_cases = [
            ("abc", "def"),
            ("hello", ""),
            ("", "world"),
            ("test", "testing"),
            ("short", "verylongstring")
        ]
        
        for word1, word2 in test_cases:
            result = solution.minDistance(word1, word2)
            max_len = max(len(word1), len(word2))
            
            assert result <= max_len, (
                f"Edit distance {result} exceeds maximum possible {max_len} "
                f"for strings '{word1}' and '{word2}'"
            )
    
    def test_correctness_with_manual_verification(self, solution):
        """Test correctness by manual verification of known cases."""
        manual_cases = {
            ("", ""): 0,
            ("a", ""): 1,
            ("", "a"): 1,
            ("a", "a"): 0,
            ("a", "b"): 1,
            ("ab", "a"): 1,
            ("a", "ab"): 1,
            ("abc", "def"): 3,
            ("cat", "cut"): 1,
            ("kitten", "sitting"): 3,
            ("horse", "ros"): 3,
            ("intention", "execution"): 5,
            ("sunday", "saturday"): 3
        }
        
        for (word1, word2), expected in manual_cases.items():
            result = solution.minDistance(word1, word2)
            assert result == expected, (
                f"Manual verification failed for ('{word1}', '{word2}'): "
                f"expected {expected}, got {result}"
            )


class TestDynamicProgrammingBehavior:
    """Test the dynamic programming behavior specifically."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_dp_base_cases(self, solution):
        """Test that DP base cases are handled correctly."""
        # Base case: one string is empty
        assert solution.minDistance("", "") == 0
        assert solution.minDistance("abc", "") == 3
        assert solution.minDistance("", "abc") == 3
        
        # Base case: single character strings
        assert solution.minDistance("a", "a") == 0
        assert solution.minDistance("a", "b") == 1
    
    def test_dp_optimal_substructure(self, solution):
        """Test that optimal substructure property holds."""
        # The algorithm should build up solutions from smaller subproblems
        # We can verify this by checking that solutions are consistent
        
        word1, word2 = "test", "tent"
        result = solution.minDistance(word1, word2)
        
        # Should find the minimum edit distance
        assert result == 1, "Should find optimal solution for 'test' -> 'tent'"
    
    def test_dp_overlapping_subproblems(self, solution):
        """Test behavior with overlapping subproblems."""
        # Strings that would have many overlapping subproblems in naive recursion
        word1 = "abcdef"
        word2 = "abcxyz"
        
        result = solution.minDistance(word1, word2)
        
        # Should efficiently solve without exponential time
        assert isinstance(result, int), "Should return integer result"
        assert result >= 0, "Should return valid edit distance"


class TestRegressionAndStabilityTests:
    """Regression tests to catch potential future bugs."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_known_correct_results(self, solution):
        """Test against known correct results to prevent regression."""
        known_cases = {
            ("", ""): 0,
            ("a", ""): 1,
            ("", "a"): 1,
            ("a", "a"): 0,
            ("ab", "a"): 1,
            ("a", "ab"): 1,
            ("abc", "def"): 3,
            ("horse", "ros"): 3,
            ("intention", "execution"): 5,
            ("kitten", "sitting"): 3,
            ("sunday", "saturday"): 3,
            ("cat", "cut"): 1,
            ("hello", "hallo"): 1
        }
        
        for (word1, word2), expected in known_cases.items():
            result = solution.minDistance(word1, word2)
            assert result == expected, (
                f"Regression: ('{word1}', '{word2}') expected {expected}, got {result}"
            )
    
    def test_stability_across_multiple_calls(self, solution):
        """Test that multiple calls return consistent results."""
        test_cases = [
            ("horse", "ros"),
            ("intention", "execution"),
            ("kitten", "sitting"),
            ("sunday", "saturday")
        ]
        
        for word1, word2 in test_cases:
            # Call function multiple times
            results = [solution.minDistance(word1, word2) for _ in range(5)]
            
            # All results should be identical
            first_result = results[0]
            for i, result in enumerate(results[1:], 1):
                assert result == first_result, (
                    f"Inconsistent result on call {i+1} for ('{word1}', '{word2}')"
                )
    
    def test_complex_realistic_scenarios(self, solution):
        """Test with complex realistic scenarios."""
        # DNA sequences
        dna_cases = [
            ("ATCGATCG", "ATGCATCG"),  # Single substitution
            ("AAATTTCCC", "AAATTCCC"),  # Single deletion
            ("ACGTACGT", "ACGTAACGT"),  # Single insertion
        ]
        
        for word1, word2 in dna_cases:
            result = solution.minDistance(word1, word2)
            assert isinstance(result, int) and result >= 0, (
                f"DNA case ('{word1}', '{word2}') should return valid result"
            )
        
        # Common word transformations
        word_cases = [
            ("color", "colour"),      # British vs American spelling
            ("organize", "organise"), # -ize vs -ise
            ("theater", "theatre"),   # Alternative spellings
        ]
        
        for word1, word2 in word_cases:
            result = solution.minDistance(word1, word2)
            assert isinstance(result, int) and result >= 0, (
                f"Word case ('{word1}', '{word2}') should return valid result"
            )
    
    def test_boundary_conditions_comprehensive(self, solution):
        """Test comprehensive boundary conditions."""
        # Various boundary scenarios
        boundary_cases = [
            ("", ""),           # Both empty
            ("a", ""),          # One empty
            ("", "a"),          # Other empty
            ("a", "a"),         # Single identical
            ("a", "b"),         # Single different
            ("ab", "ba"),       # Two char reversal
            ("abc", "cba"),     # Three char reversal
        ]
        
        for word1, word2 in boundary_cases:
            result = solution.minDistance(word1, word2)
            assert isinstance(result, int) and result >= 0, (
                f"Boundary case ('{word1}', '{word2}') should return valid result"
            )


if __name__ == "__main__":
    # Run tests if script is executed directly
    pytest.main([__file__, "-v", "--tb=short"])
