import pytest
from leetcode_problems.longest_common_prefix import (
    longest_common_prefix,
    longest_common_prefix_horizontal,
    longest_common_prefix_divide_conquer,
    longest_common_prefix_trie
)


class TestLongestCommonPrefix:
    """Test suite for longest common prefix algorithms"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.algorithms = [
            ("vertical", longest_common_prefix),
            ("horizontal", longest_common_prefix_horizontal),
            ("divide_conquer", longest_common_prefix_divide_conquer),
            ("trie", longest_common_prefix_trie)
        ]
    
    # Basic functionality tests
    def test_empty_list(self):
        """Test empty list returns empty string"""
        for name, func in self.algorithms:
            result = func([])
            assert result == "", f"Failed for {name} algorithm"
    
    def test_single_string(self):
        """Test single string returns itself"""
        test_cases = ["", "a", "hello", "test123"]
        
        for test_str in test_cases:
            for name, func in self.algorithms:
                result = func([test_str])
                assert result == test_str, f"Failed for {name} algorithm with '{test_str}'"
    
    def test_two_identical_strings(self):
        """Test two identical strings return the full string"""
        test_cases = [
            ["hello", "hello"],
            ["", ""],
            ["a", "a"],
            ["test", "test"]
        ]
        
        for strs in test_cases:
            expected = strs[0]
            for name, func in self.algorithms:
                result = func(strs)
                assert result == expected, f"Failed for {name} algorithm with {strs}"
    
    def test_no_common_prefix(self):
        """Test strings with no common prefix return empty string"""
        test_cases = [
            ["dog", "racecar", "car"],
            ["abc", "def", "ghi"],
            ["x", "y", "z"],
            ["hello", "world"],
            ["a", "b", "c", "d"]
        ]
        
        for strs in test_cases:
            for name, func in self.algorithms:
                result = func(strs)
                assert result == "", f"Failed for {name} algorithm with {strs}"
    
    def test_common_prefix_exists(self):
        """Test strings with common prefix"""
        test_cases = [
            (["flower", "flow", "flight"], "fl"),
            (["interspecies", "interstellar", "interstate"], "inters"),
            (["prefix", "preface", "prepare"], "pre"),
            (["test", "testing", "tester"], "test"),
            (["a", "aa", "aaa"], "a")
        ]
        
        for strs, expected in test_cases:
            for name, func in self.algorithms:
                result = func(strs)
                assert result == expected, f"Failed for {name} algorithm with {strs}, expected '{expected}', got '{result}'"
    
    # Edge cases and boundary conditions
    def test_empty_strings_in_list(self):
        """Test list containing empty strings"""
        test_cases = [
            ["", "hello"],
            ["hello", ""],
            ["", "", ""],
            ["test", "", "testing"],
            ["", "a", "ab"]
        ]
        
        for strs in test_cases:
            for name, func in self.algorithms:
                result = func(strs)
                assert result == "", f"Failed for {name} algorithm with {strs}"
    
    def test_one_string_is_prefix_of_others(self):
        """Test when one string is a prefix of all others"""
        test_cases = [
            (["a", "ab", "abc"], "a"),
            (["test", "testing", "tester", "tests"], "test"),
            (["pre", "prefix", "preface", "prepare"], "pre"),
            (["x", "xy", "xyz", "xyza"], "x")
        ]
        
        for strs, expected in test_cases:
            for name, func in self.algorithms:
                result = func(strs)
                assert result == expected, f"Failed for {name} algorithm with {strs}"
    
    def test_all_strings_identical(self):
        """Test when all strings are identical"""
        test_cases = [
            ["hello", "hello", "hello"],
            ["a", "a", "a", "a"],
            ["test", "test"],
            ["", "", "", ""]
        ]
        
        for strs in test_cases:
            expected = strs[0]
            for name, func in self.algorithms:
                result = func(strs)
                assert result == expected, f"Failed for {name} algorithm with {strs}"
    
    def test_single_character_strings(self):
        """Test with single character strings"""
        test_cases = [
            (["a", "a", "a"], "a"),
            (["a", "b", "c"], ""),
            (["x", "x"], "x"),
            (["z", "y", "x"], "")
        ]
        
        for strs, expected in test_cases:
            for name, func in self.algorithms:
                result = func(strs)
                assert result == expected, f"Failed for {name} algorithm with {strs}"
    
    def test_very_long_strings(self):
        """Test with very long strings"""
        long_prefix = "a" * 100
        test_cases = [
            ([long_prefix + "x", long_prefix + "y", long_prefix + "z"], long_prefix),
            ([long_prefix, long_prefix + "suffix"], long_prefix),
            (["b" * 200, "c" * 200], "")
        ]
        
        for strs, expected in test_cases:
            for name, func in self.algorithms:
                result = func(strs)
                assert result == expected, f"Failed for {name} algorithm with long strings"
    
    def test_maximum_constraint_strings(self):
        """Test with maximum number of strings (200)"""
        # Create 200 strings with common prefix "test"
        strs = [f"test{i}" for i in range(200)]
        expected = "test"
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm with 200 strings"
    
    def test_maximum_length_strings(self):
        """Test with maximum length strings (200 chars)"""
        base = "a" * 200
        strs = [base, base + "x", base + "y"]
        expected = base
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm with max length strings"
    
    # Performance considerations
    def test_performance_many_strings_short_prefix(self):
        """Test performance with many strings and short common prefix"""
        strs = [f"ab{i}" for i in range(100)]
        expected = "ab"
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm with many strings"
    
    def test_performance_few_strings_long_prefix(self):
        """Test performance with few strings and long common prefix"""
        long_prefix = "prefix" * 20  # 120 characters
        strs = [long_prefix + "1", long_prefix + "2", long_prefix + "3"]
        expected = long_prefix
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm with long prefix"
    
    def test_early_termination_no_prefix(self):
        """Test early termination when no prefix exists"""
        strs = ["apple", "banana", "cherry", "date"]
        expected = ""
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm with no prefix"
    
    def test_early_termination_short_string(self):
        """Test early termination with very short first string"""
        strs = ["a", "abcdefghijklmnop", "abcdefghijklmnopqrstuvwxyz"]
        expected = "a"
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm with short first string"
    
    # Algorithm consistency tests
    def test_all_algorithms_consistency(self):
        """Test that all algorithms return the same results"""
        test_cases = [
            [],
            [""],
            ["hello"],
            ["hello", "hello"],
            ["flower", "flow", "flight"],
            ["dog", "racecar", "car"],
            ["interspecies", "interstellar", "interstate"],
            ["", "hello", "world"],
            ["a", "ab", "abc"],
            ["test", "testing", "tester", "tests"],
            ["x", "y", "z"],
            ["same", "same", "same", "same"]
        ]
        
        for strs in test_cases:
            results = []
            for name, func in self.algorithms:
                result = func(strs)
                results.append((name, result))
            
            # Check all results are the same
            first_result = results[0][1]
            for name, result in results[1:]:
                assert result == first_result, f"Inconsistent results for {strs}: {results}"
    
    # Specific edge cases for different algorithms
    def test_horizontal_algorithm_edge_cases(self):
        """Test specific edge cases for horizontal scanning algorithm"""
        # Test case where prefix gets progressively shorter
        strs = ["abcdef", "abc", "ab", "a"]
        result = longest_common_prefix_horizontal(strs)
        assert result == "a"
        
        # Test case with immediate mismatch
        strs = ["hello", "world"]
        result = longest_common_prefix_horizontal(strs)
        assert result == ""
    
    def test_divide_conquer_edge_cases(self):
        """Test specific edge cases for divide and conquer algorithm"""
        # Test with odd number of strings
        strs = ["abc", "ab", "a"]
        result = longest_common_prefix_divide_conquer(strs)
        assert result == "a"
        
        # Test with even number of strings
        strs = ["test", "testing", "tester", "tests"]
        result = longest_common_prefix_divide_conquer(strs)
        assert result == "test"
    
    def test_trie_algorithm_edge_cases(self):
        """Test specific edge cases for trie algorithm"""
        # Test with branching at root
        strs = ["abc", "def"]
        result = longest_common_prefix_trie(strs)
        assert result == ""
        
        # Test with early termination due to end marker
        strs = ["test", "testing"]
        result = longest_common_prefix_trie(strs)
        assert result == "test"
    
    # Character-specific tests
    def test_alphabetical_order_strings(self):
        """Test with strings in alphabetical order"""
        strs = ["apple", "application", "apply"]
        expected = "appl"
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm"
    
    def test_reverse_alphabetical_order(self):
        """Test with strings in reverse alphabetical order"""
        strs = ["zebra", "zero", "zen"]
        expected = "ze"
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm"
    
    def test_mixed_case_sensitivity(self):
        """Test case sensitivity (all should be lowercase per constraints)"""
        strs = ["hello", "help", "hero"]
        expected = "he"
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm"
    
    # Boundary value tests
    def test_minimum_constraint_values(self):
        """Test minimum constraint values"""
        # Minimum: 1 string of length 0
        strs = [""]
        expected = ""
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm"
    
    def test_maximum_constraint_values(self):
        """Test maximum constraint values"""
        # Maximum: 200 strings of length 200 each
        base_str = "a" * 200
        strs = [base_str] * 200
        expected = base_str
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm with max constraints"
    
    # Stress tests
    def test_stress_no_common_prefix_large(self):
        """Stress test with large input and no common prefix"""
        strs = [chr(ord('a') + i) * 50 for i in range(26)]  # 26 strings of different chars
        expected = ""
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm in stress test"
    
    def test_stress_full_common_prefix_large(self):
        """Stress test with large input and full common prefix"""
        base = "common" * 30  # 180 characters
        strs = [base] * 100
        expected = base
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm in stress test"
    
    # Error handling and robustness
    def test_string_with_repeated_characters(self):
        """Test strings with repeated characters"""
        strs = ["aaaa", "aabb", "aacc"]
        expected = "aa"
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm"
    
    def test_gradual_divergence(self):
        """Test strings that diverge gradually"""
        strs = ["abcdefg", "abcdxyz", "abcpqrs"]
        expected = "abc"
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm"
    
    def test_immediate_divergence(self):
        """Test strings that diverge immediately"""
        strs = ["apple", "banana", "cherry"]
        expected = ""
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm"
    
    # Special pattern tests
    def test_nested_prefixes(self):
        """Test with nested prefix patterns"""
        strs = ["a", "ab", "abc", "abcd", "abcde"]
        expected = "a"
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm"
    
    def test_common_suffix_no_prefix(self):
        """Test strings with common suffix but no prefix"""
        strs = ["testing", "running", "jumping"]
        expected = ""
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm"
    
    def test_palindromic_strings(self):
        """Test with palindromic strings"""
        strs = ["racecar", "radar", "level"]
        expected = ""
        
        for name, func in self.algorithms:
            result = func(strs)
            assert result == expected, f"Failed for {name} algorithm"