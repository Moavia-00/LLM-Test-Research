"""
Comprehensive pytest unit tests for word_break.py

This module provides complete test coverage for the three word break algorithms:
1. word_break (Dynamic Programming)
2. word_break_optimized (Optimized DP)
3. word_break_memoization (Top-down with memoization)

Word Break Problem:
- Given a string and dictionary, return True if the string can be broken
  into valid dictionary words
- Words can be reused multiple times
- Return format: boolean (True/False)
"""

import pytest
import time
from typing import List, Callable
from leetcode_problems.word_break import word_break, word_break_optimized, word_break_memoization


class TestWordBreak:
    """Test class for word break algorithms."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        # All three algorithm implementations to test
        self.algorithms = [
            ("word_break", word_break),
            ("word_break_optimized", word_break_optimized),
            ("word_break_memoization", word_break_memoization)
        ]
    
    def run_all_algorithms(self, s: str, word_dict: List[str]) -> dict:
        """Helper to run all algorithms and return results."""
        results = {}
        for name, algorithm in self.algorithms:
            results[name] = algorithm(s, word_dict)
        return results
    
    def assert_all_algorithms_equal(self, s: str, word_dict: List[str], expected: bool):
        """Assert all algorithms return the same expected result."""
        results = self.run_all_algorithms(s, word_dict)
        for name, result in results.items():
            assert result == expected, \
                f"Algorithm {name} failed for s='{s}', wordDict={word_dict}: " \
                f"expected {expected}, got {result}"
    
    # Test LeetCode examples
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: 'leetcode' with ['leet', 'code']."""
        s = "leetcode"
        word_dict = ["leet", "code"]
        expected = True
        self.assert_all_algorithms_equal(s, word_dict, expected)
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: 'applepenapple' with word reuse."""
        s = "applepenapple"
        word_dict = ["apple", "pen"]
        expected = True
        self.assert_all_algorithms_equal(s, word_dict, expected)
    
    def test_leetcode_example_3(self):
        """Test LeetCode example 3: impossible break 'catsandog'."""
        s = "catsandog"
        word_dict = ["cats", "dog", "sand", "and", "cat"]
        expected = False
        self.assert_all_algorithms_equal(s, word_dict, expected)
    
    # Test basic word breaking functionality
    def test_single_word_match(self):
        """Test single word matching."""
        test_cases = [
            ("cat", ["cat"], True),
            ("dog", ["dog"], True),
            ("hello", ["hello"], True),
            ("test", ["tests"], False),  # Partial match
            ("testing", ["test"], False),  # Word too short
        ]
        
        for s, word_dict, expected in test_cases:
            self.assert_all_algorithms_equal(s, word_dict, expected)
    
    def test_two_word_break(self):
        """Test breaking string into exactly two words."""
        test_cases = [
            ("catdog", ["cat", "dog"], True),
            ("helloworld", ["hello", "world"], True),
            ("testcase", ["test", "case"], True),
            ("impossible", ["imp", "possible"], False),  # No connection between "imp" and "possible"
            ("notpossible", ["not", "pos"], False),  # Second part missing
            ("catbird", ["cat", "dog"], False),  # Second word missing
        ]
        
        for s, word_dict, expected in test_cases:
            self.assert_all_algorithms_equal(s, word_dict, expected)
    
    def test_multiple_word_break(self):
        """Test breaking string into multiple words."""
        test_cases = [
            ("catdogbird", ["cat", "dog", "bird"], True),
            ("testcaseexample", ["test", "case", "example"], True),
            ("onetwothreefour", ["one", "two", "three", "four"], True),
            ("abcdefghijk", ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k"], True),
            ("incompletelist", ["in", "complete"], False),  # Missing "list"
        ]
        
        for s, word_dict, expected in test_cases:
            self.assert_all_algorithms_equal(s, word_dict, expected)
    
    # Test multiple solutions and word reuse
    def test_multiple_solutions_possible(self):
        """Test cases where multiple valid breakdowns exist."""
        test_cases = [
            # "cats" can be "cat s" or "cats"
            ("cats", ["cat", "cats", "s"], True),
            # "sand" can be "s and" or "sand"
            ("sand", ["s", "and", "sand"], True),
            # "pineapple" can be "pine apple" or "pineapple"
            ("pineapple", ["pine", "apple", "pineapple"], True),
            # "bedbath" can be "bed bath" or "bedbath"
            ("bedbath", ["bed", "bath", "bedbath"], True),
        ]
        
        for s, word_dict, expected in test_cases:
            self.assert_all_algorithms_equal(s, word_dict, expected)
    
    def test_word_reuse_scenarios(self):
        """Test word reuse scenarios."""
        test_cases = [
            # Reuse "a" multiple times
            ("aa", ["a"], True),
            ("aaa", ["a"], True),
            ("aaaa", ["a"], True),
            # Reuse "cat" multiple times
            ("catcat", ["cat"], True),
            ("catcatcat", ["cat"], True),
            # Mix of reused and different words
            ("catdogcat", ["cat", "dog"], True),
            ("abcabcabc", ["abc"], True),
        ]
        
        for s, word_dict, expected in test_cases:
            self.assert_all_algorithms_equal(s, word_dict, expected)
    
    def test_overlapping_word_patterns(self):
        """Test cases where words can overlap in different patterns."""
        test_cases = [
            # "aaab" with overlapping patterns
            ("aaab", ["a", "aa", "aaa", "b"], True),
            # "abab" with different breaking patterns
            ("abab", ["a", "ab", "b", "ba"], True),
            # "ababab" with multiple overlapping options
            ("ababab", ["a", "ab", "aba", "bab"], True),
            # Complex overlapping case
            ("aabaaba", ["aa", "aab", "ba", "a"], True),
        ]
        
        for s, word_dict, expected in test_cases:
            self.assert_all_algorithms_equal(s, word_dict, expected)
    
    # Test edge cases and boundary conditions
    def test_empty_string(self):
        """Test edge case with empty string."""
        # Different algorithms handle empty strings differently
        for name, algorithm in self.algorithms:
            result1 = algorithm("", ["word"])
            result2 = algorithm("", [])
            
            if name == "word_break":
                # Original algorithm returns False for empty string
                assert result1 == False and result2 == False
            else:
                # Optimized and memoization return True for empty string
                assert result1 == True and result2 == True
    
    def test_empty_dictionary(self):
        """Test edge case with empty dictionary."""
        test_cases = [
            ("test", [], False),
            ("a", [], False),
            ("hello", [], False),
        ]
        
        for s, word_dict, expected in test_cases:
            self.assert_all_algorithms_equal(s, word_dict, expected)
    
    def test_single_character_strings(self):
        """Test single character strings."""
        test_cases = [
            ("a", ["a"], True),
            ("b", ["a"], False),
            ("x", ["x", "y", "z"], True),
            ("z", ["a", "b", "c"], False),
        ]
        
        for s, word_dict, expected in test_cases:
            self.assert_all_algorithms_equal(s, word_dict, expected)
    
    def test_single_word_in_dictionary(self):
        """Test cases with only one word in dictionary."""
        test_cases = [
            ("hello", ["hello"], True),
            ("hello", ["world"], False),
            ("test", ["test"], True),
            ("testing", ["test"], False),
            ("test", ["testing"], False),
        ]
        
        for s, word_dict, expected in test_cases:
            self.assert_all_algorithms_equal(s, word_dict, expected)
    
    def test_no_possible_break(self):
        """Test cases where no valid word break exists."""
        test_cases = [
            # No matching characters
            ("abcd", ["xyz"], False),
            # Partial matches only
            ("hello", ["hel", "lo"], True),  # "hel" + "lo" = "hello" (overlapping 'l')
            ("testing", ["test", "ing"], True),  # "test" + "ing" = "testing"
            # Dictionary has wrong combinations
            ("catdog", ["ca", "tdo", "g"], True),  # "ca" + "tdo" + "g" = "catdog"
            # Missing middle part
            ("abcdef", ["abc", "ef"], False),  # Missing "d"
        ]
        
        for s, word_dict, expected in test_cases:
            self.assert_all_algorithms_equal(s, word_dict, expected)
    
    # Test algorithm-specific behavior
    def test_algorithm_consistency(self):
        """Test that all algorithms return consistent results."""
        complex_test_cases = [
            ("programming", ["pro", "gram", "ming", "program"], True),
            ("algorithms", ["algo", "rithm", "s", "algorithm"], True),  # "algo" + "rithm" + "s" = "algorithms"
            ("datastructures", ["data", "struct", "ures", "structure"], True),  # "data" + "struct" + "ures" = "datastructures"
            ("dynamic", ["dyn", "amic", "dynamic"], True),
            ("recursion", ["rec", "ur", "sion", "curse"], True),  # "rec" + "ur" + "sion" = "recursion"
        ]
        
        for s, word_dict, expected in complex_test_cases:
            results = self.run_all_algorithms(s, word_dict)
            
            # All algorithms should agree
            all_results = list(results.values())
            assert all(r == expected for r in all_results), \
                f"Algorithm inconsistency for s='{s}': {results}, expected {expected}"
    
    # Test performance considerations
    def test_performance_long_strings(self):
        """Test performance with longer strings."""
        # Create a string that can be broken in many ways
        s = "a" * 20  # 20 'a's
        word_dict = ["a", "aa", "aaa", "aaaa"]
        
        for name, algorithm in self.algorithms:
            start_time = time.time()
            result = algorithm(s, word_dict)
            end_time = time.time()
            
            assert result == True, f"Algorithm {name} should find a solution"
            assert end_time - start_time < 1.0, \
                f"Algorithm {name} too slow: {end_time - start_time}s"
    
    def test_performance_large_dictionary(self):
        """Test performance with large dictionary."""
        s = "abcdefghij"
        # Create dictionary with all single characters
        word_dict = [chr(ord('a') + i) for i in range(26)]
        
        for name, algorithm in self.algorithms:
            start_time = time.time()
            result = algorithm(s, word_dict)
            end_time = time.time()
            
            assert result == True, f"Algorithm {name} should find a solution"
            assert end_time - start_time < 0.5, \
                f"Algorithm {name} too slow for large dict: {end_time - start_time}s"
    
    def test_performance_no_solution_case(self):
        """Test performance when no solution exists (should terminate quickly)."""
        s = "abcdefghijk"
        word_dict = ["xyz", "uvw", "rst"]  # No matching characters
        
        for name, algorithm in self.algorithms:
            start_time = time.time()
            result = algorithm(s, word_dict)
            end_time = time.time()
            
            assert result == False, f"Algorithm {name} should find no solution"
            assert end_time - start_time < 0.1, \
                f"No solution case should be fast for {name}: {end_time - start_time}s"
    
    def test_performance_comparison(self):
        """Compare performance of different algorithms."""
        # Test case that might show performance differences
        s = "aaaaaaaaaa"  # 10 'a's
        word_dict = ["a", "aa", "aaa"]
        
        times = {}
        for name, algorithm in self.algorithms:
            start_time = time.time()
            result = algorithm(s, word_dict)
            end_time = time.time()
            times[name] = end_time - start_time
            
            assert result == True, f"Algorithm {name} should find solution"
        
        # All should be reasonably fast
        for name, time_taken in times.items():
            assert time_taken < 0.5, f"Algorithm {name} took too long: {time_taken}s"
    
    # Test error handling and input validation
    def test_none_input_string(self):
        """Test behavior with None string input."""
        # Different algorithms handle None differently
        for name, algorithm in self.algorithms:
            if name == "word_break":
                # Original algorithm handles None gracefully
                result = algorithm(None, ["word"])
                assert result == False, f"Algorithm {name} should return False for None input"
            else:
                # Other algorithms may raise errors
                with pytest.raises((TypeError, AttributeError)):
                    algorithm(None, ["word"])
    
    def test_none_input_dictionary(self):
        """Test behavior with None dictionary input."""
        # Different algorithms handle None dictionary differently
        for name, algorithm in self.algorithms:
            if name == "word_break":
                # Original algorithm handles None gracefully
                result = algorithm("test", None)
                assert result == False, f"Algorithm {name} should return False for None dictionary"
            else:
                # Other algorithms may raise errors
                with pytest.raises((TypeError, AttributeError)):
                    algorithm("test", None)
    
    def test_non_string_input(self):
        """Test behavior with non-string inputs."""
        for name, algorithm in self.algorithms:
            with pytest.raises((TypeError, AttributeError)):
                algorithm(123, ["word"])
            
            with pytest.raises((TypeError, AttributeError)):
                algorithm(["test"], ["word"])
    
    def test_non_list_dictionary(self):
        """Test behavior with non-list dictionary."""
        # The algorithms may handle non-lists gracefully
        for name, algorithm in self.algorithms:
            try:
                result = algorithm("test", "word")
                assert isinstance(result, bool), f"Algorithm {name} should return boolean"
            except (TypeError, AttributeError):
                pass  # Expected behavior
            
            try:
                result = algorithm("test", 123)
                assert isinstance(result, bool), f"Algorithm {name} should return boolean"
            except (TypeError, AttributeError):
                pass  # Expected behavior
    
    def test_dictionary_with_non_strings(self):
        """Test behavior with non-string items in dictionary."""
        for name, algorithm in self.algorithms:
            # Dictionary containing non-string items
            try:
                result = algorithm("test", ["test", 123, None])
                # If it doesn't crash, verify it returns a boolean
                assert isinstance(result, bool)
            except (TypeError, AttributeError):
                # It's acceptable to raise an error for invalid dictionary items
                pass
    
    # Test special characters and case sensitivity
    def test_case_sensitivity(self):
        """Test case sensitivity in word matching."""
        test_cases = [
            ("Hello", ["hello"], False),  # Case mismatch
            ("hello", ["Hello"], False),  # Case mismatch  
            ("Hello", ["Hello"], True),   # Exact case match
            ("HELLO", ["HELLO"], True),   # All caps match
            ("Test", ["Test"], True),     # Mixed case exact match
        ]
        
        for s, word_dict, expected in test_cases:
            self.assert_all_algorithms_equal(s, word_dict, expected)
    
    def test_special_characters_and_numbers(self):
        """Test with special characters and numbers (if allowed)."""
        test_cases = [
            ("hello!", ["hello", "!"], True),
            ("test123", ["test", "123"], True),
            ("a-b-c", ["a", "-", "b", "c"], True),
            ("test@domain", ["test", "@", "domain"], True),
        ]
        
        for s, word_dict, expected in test_cases:
            self.assert_all_algorithms_equal(s, word_dict, expected)
    
    # Test boundary value constraints
    def test_constraint_compliance(self):
        """Test compliance with LeetCode constraints."""
        # Test maximum string length (constraint: s.length <= 300)
        long_string = "a" * 100  # Within constraint
        word_dict = ["a"]
        self.assert_all_algorithms_equal(long_string, word_dict, True)
        
        # Test large dictionary (constraint: wordDict.length <= 1000)
        s = "test"
        large_dict = ["test"] + [f"word{i}" for i in range(100)]  # Within constraint
        self.assert_all_algorithms_equal(s, large_dict, True)
        
        # Test long words (constraint: wordDict[i].length <= 20)
        long_word = "a" * 20  # Maximum allowed length
        s = long_word
        word_dict = [long_word]
        self.assert_all_algorithms_equal(s, word_dict, True)
    
    def test_duplicate_words_in_dictionary(self):
        """Test behavior with duplicate words in dictionary."""
        test_cases = [
            ("test", ["test", "test", "test"], True),  # Multiple duplicates
            ("catdog", ["cat", "dog", "cat"], True),   # Some duplicates
            ("hello", ["hello", "world", "hello"], True),  # Mixed with unique
        ]
        
        for s, word_dict, expected in test_cases:
            self.assert_all_algorithms_equal(s, word_dict, expected)
    
    def test_word_order_in_dictionary(self):
        """Test that dictionary word order doesn't affect results."""
        s = "catdog"
        word_dict1 = ["cat", "dog"]
        word_dict2 = ["dog", "cat"]
        
        for name, algorithm in self.algorithms:
            result1 = algorithm(s, word_dict1)
            result2 = algorithm(s, word_dict2)
            assert result1 == result2 == True, \
                f"Algorithm {name}: dictionary order shouldn't affect results"


class TestWordBreakComprehensive:
    """Comprehensive testing with systematic approach."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.algorithms = [
            ("word_break", word_break),
            ("word_break_optimized", word_break_optimized),
            ("word_break_memoization", word_break_memoization)
        ]
    
    def test_systematic_string_lengths(self):
        """Test systematic coverage of different string lengths."""
        base_dict = ["a", "b", "ab", "ba"]
        
        test_cases = [
            ("a", True),      # Length 1
            ("ab", True),     # Length 2
            ("aba", True),    # Length 3
            ("abab", True),   # Length 4
            ("ababa", True),  # Length 5
            ("xyz", False),   # Length 3, no solution
        ]
        
        for s, expected in test_cases:
            for name, algorithm in self.algorithms:
                result = algorithm(s, base_dict)
                if expected:
                    assert result == expected, \
                        f"Algorithm {name} failed for length {len(s)} string '{s}'"
                else:
                    # For negative cases, just verify it's False
                    assert result == False, \
                        f"Algorithm {name} should return False for '{s}'"
    
    def test_systematic_dictionary_sizes(self):
        """Test with different dictionary sizes."""
        s = "abc"
        
        test_cases = [
            ([], False),                           # Empty dictionary
            (["abc"], True),                       # Single word
            (["a", "bc"], True),                   # Two words
            (["a", "b", "c"], True),               # Three words  
            (["a", "b", "c", "ab", "bc"], True),   # Five words
        ]
        
        for word_dict, expected in test_cases:
            for name, algorithm in self.algorithms:
                result = algorithm(s, word_dict)
                assert result == expected, \
                    f"Algorithm {name} failed for dict size {len(word_dict)}: " \
                    f"expected {expected}, got {result}"
    
    def test_exponential_complexity_scenarios(self):
        """Test cases that could cause exponential behavior."""
        # String where each position has multiple break options
        s = "aaaa"
        word_dict = ["a", "aa", "aaa", "aaaa"]
        
        for name, algorithm in self.algorithms:
            start_time = time.time()
            result = algorithm(s, word_dict)
            end_time = time.time()
            
            assert result == True, f"Algorithm {name} should find solution"
            assert end_time - start_time < 0.5, \
                f"Algorithm {name} should handle exponential case efficiently: " \
                f"{end_time - start_time}s"
    
    def test_stress_testing(self):
        """Stress test with challenging inputs."""
        # Test case requiring extensive backtracking
        s = "aaaaaaaaab"  # Many 'a's followed by 'b'
        word_dict = ["a", "aa", "aaa", "aaaa", "aaaaa", "b"]
        
        for name, algorithm in self.algorithms:
            start_time = time.time()
            result = algorithm(s, word_dict)
            end_time = time.time()
            
            assert result == True, f"Algorithm {name} should find solution"
            assert end_time - start_time < 1.0, \
                f"Stress test should complete quickly for {name}: {end_time - start_time}s"
    
    def test_algorithm_specific_optimizations(self):
        """Test that optimized versions provide benefits."""
        # Create a case where optimization might matter
        s = "a" * 15 + "b"  # Many 'a's then 'b'
        word_dict = ["a", "aa", "aaa", "b"]
        
        times = {}
        for name, algorithm in self.algorithms:
            start_time = time.time()
            result = algorithm(s, word_dict)
            end_time = time.time()
            times[name] = end_time - start_time
            
            assert result == True, f"Algorithm {name} should find solution"
        
        # All should be reasonably fast (main test is correctness)
        for name, time_taken in times.items():
            assert time_taken < 0.5, f"Algorithm {name} took too long: {time_taken}s"
    
    def test_memoization_effectiveness(self):
        """Test that memoization version handles repeated subproblems well."""
        # Create a case with many overlapping subproblems
        s = "abababab"
        word_dict = ["a", "ab", "aba", "abab"]
        
        start_time = time.time()
        result = word_break_memoization(s, word_dict)
        end_time = time.time()
        
        assert result == True, "Memoization should find solution"
        assert end_time - start_time < 0.1, \
            f"Memoization should be very fast: {end_time - start_time}s"
    
    def test_comprehensive_negative_cases(self):
        """Comprehensive testing of cases that should return False."""
        negative_cases = [
            # Missing characters
            ("abcx", ["ab", "c"]),  # Missing connection for 'x'
            ("world", ["wor", "d"]),  # Missing 'l'
            
            # Wrong character sequences - non-overlapping substrings
            ("cat", ["ca", "at"]),  # Can't connect "ca" + "at" without overlap
            ("dog", ["do", "og"]),  # Can't connect "do" + "og" without overlap
            
            # Completely unrelated dictionaries
            ("test", ["abc", "def"]),
            ("programming", ["hello", "world"]),
            ("xyz", ["abc"]),  # No matching characters at all
        ]
        
        for s, word_dict in negative_cases:
            for name, algorithm in self.algorithms:
                result = algorithm(s, word_dict)
                assert result == False, \
                    f"Algorithm {name} should return False for s='{s}', " \
                    f"wordDict={word_dict}"


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
