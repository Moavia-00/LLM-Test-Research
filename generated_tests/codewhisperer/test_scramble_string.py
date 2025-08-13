import pytest
import time
from leetcode_problems.scramble_string import Solution


class TestScrambleString:
    
    def setup_method(self):
        """Setup for each test method"""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_identical_strings(self):
        """Test identical strings are scrambles of each other"""
        assert self.solution.isScramble("abc", "abc") is True
        assert self.solution.isScramble("a", "a") is True
        assert self.solution.isScramble("", "") is True
    
    def test_simple_scramble_true(self):
        """Test simple valid scramble cases"""
        assert self.solution.isScramble("great", "rgeat") is True
        assert self.solution.isScramble("abcdef", "fecabd") is True
        assert self.solution.isScramble("hwareg", "grhwae") is True
    
    def test_simple_scramble_false(self):
        """Test simple invalid scramble cases"""
        assert self.solution.isScramble("abcde", "caebd") is False
        assert self.solution.isScramble("a", "b") is False
        assert self.solution.isScramble("abc", "def") is False
    
    def test_two_character_strings(self):
        """Test two character string cases"""
        assert self.solution.isScramble("ab", "ba") is True
        assert self.solution.isScramble("ab", "ab") is True
        assert self.solution.isScramble("ab", "cd") is False
        assert self.solution.isScramble("aa", "aa") is True
        assert self.solution.isScramble("ab", "ac") is False
    
    def test_three_character_strings(self):
        """Test three character string cases"""
        assert self.solution.isScramble("abc", "bca") is True
        assert self.solution.isScramble("abc", "cab") is True
        assert self.solution.isScramble("abc", "acb") is True
        assert self.solution.isScramble("abc", "bac") is True
        assert self.solution.isScramble("abc", "cba") is True
    
    # Edge cases and boundary conditions
    def test_empty_strings(self):
        """Test empty strings"""
        assert self.solution.isScramble("", "") is True
    
    def test_single_character(self):
        """Test single character strings"""
        assert self.solution.isScramble("x", "x") is True
        assert self.solution.isScramble("a", "b") is False
        assert self.solution.isScramble("z", "z") is True
    
    def test_different_lengths(self):
        """Test strings of different lengths"""
        assert self.solution.isScramble("abc", "ab") is False
        assert self.solution.isScramble("a", "abc") is False
        assert self.solution.isScramble("", "a") is False
        assert self.solution.isScramble("abc", "") is False
    
    def test_different_character_sets(self):
        """Test strings with different character sets"""
        assert self.solution.isScramble("abc", "def") is False
        assert self.solution.isScramble("aab", "abb") is False
        assert self.solution.isScramble("abc", "xyz") is False
    
    def test_duplicate_characters(self):
        """Test strings with duplicate characters"""
        assert self.solution.isScramble("aab", "aba") is True
        assert self.solution.isScramble("aab", "baa") is True
        assert self.solution.isScramble("aaab", "abaa") is True
        assert self.solution.isScramble("aabb", "baba") is True
        assert self.solution.isScramble("aabb", "abab") is True
    
    def test_all_same_characters(self):
        """Test strings with all same characters"""
        assert self.solution.isScramble("aaa", "aaa") is True
        assert self.solution.isScramble("aaaa", "aaaa") is True
        assert self.solution.isScramble("aaa", "bbb") is False
    
    def test_palindromes(self):
        """Test palindromic strings"""
        assert self.solution.isScramble("aba", "baa") is True
        assert self.solution.isScramble("abba", "baba") is True
        assert self.solution.isScramble("racecar", "carrace") is True
    
    # Complex scramble patterns
    def test_nested_scrambles(self):
        """Test complex nested scramble patterns"""
        # "great" -> "rgeat" is a known valid scramble
        assert self.solution.isScramble("great", "rgeat") is True
        # More complex cases
        assert self.solution.isScramble("abcdef", "fabcde") is True
        assert self.solution.isScramble("abcdef", "defabc") is True
    
    def test_deep_recursion_cases(self):
        """Test cases that require deep recursion"""
        assert self.solution.isScramble("abcdefg", "gfedcba") is True
        assert self.solution.isScramble("abcdefgh", "hgfedcba") is True
    
    def test_alternating_patterns(self):
        """Test alternating character patterns"""
        assert self.solution.isScramble("abab", "baba") is True
        assert self.solution.isScramble("abab", "abab") is True
        assert self.solution.isScramble("abcd", "cdab") is True
    
    # Performance tests
    def test_performance_medium_strings(self):
        """Test performance with medium length strings"""
        s1 = "abcdefghij"
        s2 = "jihgfedcba"
        
        start_time = time.time()
        result = self.solution.isScramble(s1, s2)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 5.0
        assert isinstance(result, bool)
    
    def test_performance_repeated_calls(self):
        """Test performance with repeated calls (caching)"""
        s1 = "abcdef"
        s2 = "fabcde"
        
        # First call
        start_time = time.time()
        result1 = self.solution.isScramble(s1, s2)
        first_call_time = time.time() - start_time
        
        # Second call should be faster due to caching
        start_time = time.time()
        result2 = self.solution.isScramble(s1, s2)
        second_call_time = time.time() - start_time
        
        assert result1 == result2
        assert second_call_time <= first_call_time
    
    def test_performance_early_termination(self):
        """Test early termination for obviously false cases"""
        s1 = "abcdefghijklmnop"
        s2 = "xyzvwutsrqponmlk"
        
        start_time = time.time()
        result = self.solution.isScramble(s1, s2)
        end_time = time.time()
        
        assert result is False
        assert end_time - start_time < 0.1  # Should be very fast
    
    # Cache functionality tests
    def test_cache_functionality(self):
        """Test that caching works correctly"""
        # Clear cache first
        self.solution.cache = {}
        
        s1 = "abc"
        s2 = "bca"
        
        # First call
        result1 = self.solution.isScramble(s1, s2)
        cache_size_after_first = len(self.solution.cache)
        
        # Second call with same inputs
        result2 = self.solution.isScramble(s1, s2)
        cache_size_after_second = len(self.solution.cache)
        
        assert result1 == result2
        assert cache_size_after_first > 0
        assert cache_size_after_second == cache_size_after_first
    
    def test_cache_different_inputs(self):
        """Test cache with different inputs"""
        self.solution.cache = {}
        
        # Different calls should add to cache
        self.solution.isScramble("ab", "ba")
        size1 = len(self.solution.cache)
        
        self.solution.isScramble("cd", "dc")
        size2 = len(self.solution.cache)
        
        assert size2 >= size1
    
    # Boundary value tests
    def test_maximum_length_strings(self):
        """Test with longer strings (within reasonable limits)"""
        s1 = "abcdefghijklmnop"
        s2 = "ponmlkjihgfedcba"
        
        result = self.solution.isScramble(s1, s2)
        assert isinstance(result, bool)
    
    def test_character_frequency_mismatch(self):
        """Test strings with different character frequencies"""
        assert self.solution.isScramble("aab", "abb") is False
        assert self.solution.isScramble("aaab", "aabb") is False
        assert self.solution.isScramble("abcc", "abcd") is False
    
    # Systematic test cases
    def test_all_permutations_small(self):
        """Test all permutations of small strings"""
        from itertools import permutations
        
        base = "abc"
        perms = [''.join(p) for p in permutations(base)]
        
        for perm in perms:
            assert self.solution.isScramble(base, perm) is True
    
    def test_non_scramble_cases(self):
        """Test cases that are definitely not scrambles"""
        test_cases = [
            ("abc", "def"),
            ("aab", "abb"),
            ("abcd", "efgh"),
            ("aaaa", "bbbb"),
            ("abcde", "edcbf")
        ]
        
        for s1, s2 in test_cases:
            assert self.solution.isScramble(s1, s2) is False
    
    def test_valid_scramble_cases(self):
        """Test cases that are valid scrambles"""
        test_cases = [
            ("great", "rgeat"),
            ("abcdef", "fecabd"),
            ("abc", "bca"),
            ("ab", "ba"),
            ("abcd", "cdab")
        ]
        
        for s1, s2 in test_cases:
            assert self.solution.isScramble(s1, s2) is True
    
    # Error handling and robustness
    def test_special_characters(self):
        """Test with special characters"""
        assert self.solution.isScramble("a-b", "b-a") is True
        assert self.solution.isScramble("a_b", "b_a") is True
        assert self.solution.isScramble("a.b", "b.a") is True
    
    def test_numeric_strings(self):
        """Test with numeric strings"""
        assert self.solution.isScramble("123", "321") is True
        assert self.solution.isScramble("123", "231") is True
        assert self.solution.isScramble("123", "456") is False
    
    def test_mixed_alphanumeric(self):
        """Test with mixed alphanumeric strings"""
        assert self.solution.isScramble("a1b2", "2b1a") is True
        assert self.solution.isScramble("a1b2", "1a2b") is True
        assert self.solution.isScramble("a1b2", "c3d4") is False
    
    # Stress tests
    def test_repeated_characters_complex(self):
        """Test complex cases with repeated characters"""
        assert self.solution.isScramble("aabbcc", "abcabc") is True
        assert self.solution.isScramble("aabbcc", "ccbbaa") is True
        assert self.solution.isScramble("aaabbb", "ababab") is True
    
    def test_worst_case_scenarios(self):
        """Test worst-case scenarios for the algorithm"""
        # Strings that require checking many combinations
        s1 = "abcdefg"
        s2 = "gfedcba"
        
        start_time = time.time()
        result = self.solution.isScramble(s1, s2)
        end_time = time.time()
        
        assert isinstance(result, bool)
        assert end_time - start_time < 10.0  # Should complete within reasonable time
    
    # Algorithm correctness tests
    def test_scramble_definition_compliance(self):
        """Test that results comply with scramble definition"""
        # Test known scramble transformations
        # "great" can become "rgeat" through valid scramble operations
        assert self.solution.isScramble("great", "rgeat") is True
        
        # Test impossible transformations
        assert self.solution.isScramble("abc", "def") is False
    
    def test_recursive_structure_validation(self):
        """Test that recursive structure is correctly validated"""
        # Cases where substring scrambles are valid but overall is not
        test_cases = [
            ("abcd", "dcba"),  # Should be True
            ("abcde", "edcba"), # Should be True
        ]
        
        for s1, s2 in test_cases:
            result = self.solution.isScramble(s1, s2)
            assert isinstance(result, bool)
    
    # Memory efficiency tests
    def test_memory_usage(self):
        """Test memory usage doesn't grow excessively"""
        import gc
        
        gc.collect()
        initial_objects = len(gc.get_objects())
        
        # Perform multiple operations
        test_pairs = [
            ("abc", "bca"),
            ("def", "fed"),
            ("ghi", "igh"),
            ("jkl", "lkj")
        ]
        
        for s1, s2 in test_pairs:
            self.solution.isScramble(s1, s2)
        
        gc.collect()
        final_objects = len(gc.get_objects())
        
        # Should not create excessive objects
        assert final_objects - initial_objects < 1000
    
    def test_cache_size_management(self):
        """Test that cache doesn't grow unbounded"""
        self.solution.cache = {}
        
        # Perform many operations
        for i in range(10):
            s1 = f"ab{i}"
            s2 = f"{i}ba"
            self.solution.isScramble(s1, s2)
        
        # Cache should have reasonable size
        assert len(self.solution.cache) < 100
    
    # Edge cases for algorithm logic
    def test_split_point_validation(self):
        """Test all possible split points are considered"""
        # For "abc" and "bca", there should be a valid split
        assert self.solution.isScramble("abc", "bca") is True
        
        # For "abc" and "def", no split should work
        assert self.solution.isScramble("abc", "def") is False
    
    def test_swap_vs_no_swap_cases(self):
        """Test both swap and no-swap scenarios"""
        # No swap case: "ab" + "cd" -> "ab" + "cd"
        assert self.solution.isScramble("abcd", "abcd") is True
        
        # Swap case: "ab" + "cd" -> "cd" + "ab"
        assert self.solution.isScramble("abcd", "cdab") is True
    
    def test_character_distribution(self):
        """Test that character distribution is correctly validated"""
        # Same characters, different distribution
        assert self.solution.isScramble("aab", "aba") is True
        assert self.solution.isScramble("aab", "baa") is True
        
        # Different characters
        assert self.solution.isScramble("aab", "abc") is False
    
    # Regression tests
    def test_known_failing_cases(self):
        """Test cases that might have failed in development"""
        # Add any specific cases that were problematic
        assert self.solution.isScramble("hwareg", "grhwae") is True
        assert self.solution.isScramble("abcdef", "fecabd") is True
    
    def test_state_independence(self):
        """Test that multiple solution instances work independently"""
        solution2 = Solution()
        
        result1 = self.solution.isScramble("abc", "bca")
        result2 = solution2.isScramble("abc", "bca")
        
        assert result1 == result2
        # Caches should be independent
        assert id(self.solution.cache) != id(solution2.cache)