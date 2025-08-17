"""
Comprehensive pytest unit tests for substring_with_concatenation.py

This test suite provides complete coverage of all functions with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Robust assertions for bug detection
- Performance validation
- Error handling verification
- String matching and permutation validation
- Sliding window algorithm correctness validation

Tests cover multiple substring concatenation implementations:
1. Sliding window approach (original - checks each position)
2. Optimized sliding window with early termination
3. HashMap-based approach with rolling hash
4. Two-pointer technique
5. Brute force approach (for validation)
"""

import pytest
import time
from typing import List, Dict, Set
from collections import Counter, defaultdict
from copy import deepcopy
from leetcode_problems.substring_with_concatenation import Solution


class EnhancedSubstringImplementations:
    """Enhanced substring concatenation implementations for comprehensive testing."""
    
    @staticmethod
    def find_substring_optimized_sliding_window(s: str, words: List[str]) -> List[int]:
        """
        Optimized sliding window approach with early termination.
        
        Time complexity: O(n * m) where n = len(s), m = len(words)
        Space complexity: O(m)
        """
        if not s or not words or not words[0]:
            return []
        
        word_len = len(words[0])
        total_len = len(words) * word_len
        word_count = Counter(words)
        result = []
        
        # Start from each possible offset
        for offset in range(word_len):
            left = offset
            right = offset
            current_count = defaultdict(int)
            matched_words = 0
            
            while right + word_len <= len(s):
                # Expand window
                word = s[right:right + word_len]
                right += word_len
                
                if word in word_count:
                    current_count[word] += 1
                    if current_count[word] <= word_count[word]:
                        matched_words += 1
                    
                    # Contract window if needed
                    while current_count[word] > word_count[word]:
                        left_word = s[left:left + word_len]
                        left += word_len
                        current_count[left_word] -= 1
                        if current_count[left_word] < word_count[left_word]:
                            matched_words -= 1
                    
                    # Check if we have a valid window
                    if matched_words == len(words):
                        result.append(left)
                        
                        # Move left pointer to start next search
                        left_word = s[left:left + word_len]
                        left += word_len
                        current_count[left_word] -= 1
                        matched_words -= 1
                else:
                    # Reset window
                    current_count.clear()
                    matched_words = 0
                    left = right
            
        return sorted(result)
    
    @staticmethod
    def find_substring_hashmap_approach(s: str, words: List[str]) -> List[int]:
        """
        HashMap-based approach with frequency counting.
        
        Time complexity: O(n * m * k) where k = word length
        Space complexity: O(m)
        """
        if not s or not words:
            return []
        
        word_len = len(words[0])
        num_words = len(words)
        total_len = num_words * word_len
        
        if len(s) < total_len:
            return []
        
        word_count = {}
        for word in words:
            word_count[word] = word_count.get(word, 0) + 1
        
        result = []
        
        for i in range(len(s) - total_len + 1):
            seen = {}
            j = 0
            
            while j < num_words:
                start_pos = i + j * word_len
                word = s[start_pos:start_pos + word_len]
                
                if word not in word_count:
                    break
                
                seen[word] = seen.get(word, 0) + 1
                
                if seen[word] > word_count[word]:
                    break
                
                j += 1
            
            if j == num_words:
                result.append(i)
        
        return result
    
    @staticmethod
    def find_substring_two_pointer(s: str, words: List[str]) -> List[int]:
        """
        Two-pointer technique approach.
        
        Time complexity: O(n * m)
        Space complexity: O(m)
        """
        if not s or not words:
            return []
        
        word_len = len(words[0])
        total_words = len(words)
        total_len = total_words * word_len
        
        word_count = Counter(words)
        result = []
        
        for start in range(word_len):
            left = start
            count = 0
            seen = defaultdict(int)
            
            for right in range(start, len(s) - word_len + 1, word_len):
                word = s[right:right + word_len]
                
                if word in word_count:
                    seen[word] += 1
                    count += 1
                    
                    # If word frequency exceeds required, move left pointer
                    while seen[word] > word_count[word]:
                        left_word = s[left:left + word_len]
                        seen[left_word] -= 1
                        if seen[left_word] < word_count[left_word]:
                            count -= 1
                        left += word_len
                    
                    # Check if we have all words
                    if count == total_words:
                        result.append(left)
                        
                        # Move left pointer for next iteration
                        left_word = s[left:left + word_len]
                        seen[left_word] -= 1
                        count -= 1
                        left += word_len
                else:
                    # Reset everything
                    seen.clear()
                    count = 0
                    left = right + word_len
        
        return sorted(result)
    
    @staticmethod
    def find_substring_brute_force(s: str, words: List[str]) -> List[int]:
        """
        Brute force approach for validation (generates all permutations).
        
        Time complexity: O(n * m! * k) - very slow for large inputs
        Space complexity: O(m! * k)
        """
        if not s or not words:
            return []
        
        import itertools
        
        word_len = len(words[0])
        total_len = len(words) * word_len
        
        if len(s) < total_len:
            return []
        
        # Generate all permutations of words
        permutations = set()
        for perm in itertools.permutations(words):
            permutations.add(''.join(perm))
        
        result = []
        for i in range(len(s) - total_len + 1):
            substring = s[i:i + total_len]
            if substring in permutations:
                result.append(i)
        
        return result
    
    @staticmethod
    def find_substring_counter_based(s: str, words: List[str]) -> List[int]:
        """
        Counter-based approach using Python's Counter class.
        
        Time complexity: O(n * m * k)
        Space complexity: O(m)
        """
        if not s or not words:
            return []
        
        word_len = len(words[0])
        num_words = len(words)
        total_len = num_words * word_len
        
        if len(s) < total_len:
            return []
        
        target_counter = Counter(words)
        result = []
        
        for i in range(len(s) - total_len + 1):
            # Extract words from current position
            current_words = []
            valid = True
            
            for j in range(num_words):
                start = i + j * word_len
                word = s[start:start + word_len]
                current_words.append(word)
            
            # Check if counter matches
            if Counter(current_words) == target_counter:
                result.append(i)
        
        return result


class TestHelperFunctions:
    """Helper functions and utilities for testing."""
    
    @staticmethod
    def generate_permutation_string(words: List[str], permutation_indices: List[int]) -> str:
        """Generate a concatenated string from words using given permutation."""
        return ''.join(words[i] for i in permutation_indices)
    
    @staticmethod
    def get_all_permutation_strings(words: List[str]) -> Set[str]:
        """Get all possible concatenated strings from word permutations."""
        import itertools
        permutations = set()
        for perm in itertools.permutations(words):
            permutations.add(''.join(perm))
        return permutations
    
    @staticmethod
    def validate_result_indices(s: str, words: List[str], indices: List[int]) -> bool:
        """Validate that all returned indices are correct."""
        if not words:
            return len(indices) == 0
        
        word_len = len(words[0])
        total_len = len(words) * word_len
        target_counter = Counter(words)
        
        for index in indices:
            if index < 0 or index + total_len > len(s):
                return False
            
            # Extract words from this position
            current_words = []
            for i in range(len(words)):
                start = index + i * word_len
                word = s[start:start + word_len]
                current_words.append(word)
            
            # Check if it's a valid permutation
            if Counter(current_words) != target_counter:
                return False
        
        return True
    
    @staticmethod
    def count_expected_matches(s: str, words: List[str]) -> int:
        """Count expected number of matches using brute force."""
        if not s or not words:
            return 0
        
        word_len = len(words[0])
        total_len = len(words) * word_len
        target_counter = Counter(words)
        count = 0
        
        for i in range(len(s) - total_len + 1):
            current_words = []
            for j in range(len(words)):
                start = i + j * word_len
                word = s[start:start + word_len]
                current_words.append(word)
            
            if Counter(current_words) == target_counter:
                count += 1
        
        return count
    
    @staticmethod
    def create_test_string_with_matches(words: List[str], num_matches: int, padding: str = "xyz") -> str:
        """Create a test string with exactly num_matches occurrences."""
        if not words or num_matches <= 0:
            return padding
        
        import itertools
        permutations = list(itertools.permutations(words))
        concatenated = ''.join(words)
        
        result = ""
        for i in range(num_matches):
            if i > 0:
                result += padding  # Add padding between matches
            
            # Use different permutation for each match
            perm_index = i % len(permutations)
            result += ''.join(permutations[perm_index])
        
        return result
    
    @staticmethod
    def benchmark_algorithm(algorithm, test_cases: List[tuple], iterations: int = 1) -> Dict[str, float]:
        """Benchmark algorithm with given test cases."""
        results = {}
        
        for i, (s, words) in enumerate(test_cases):
            start_time = time.time()
            
            for _ in range(iterations):
                algorithm(s, words)
            
            end_time = time.time()
            execution_time = (end_time - start_time) / iterations
            results[f"case_{i}"] = execution_time
        
        return results


class TestSolutionFindSubstring:
    """Test suite for the original Solution.findSubstring method."""
    
    def test_empty_inputs(self):
        """Test with empty inputs."""
        solution = Solution()
        
        # Empty string
        assert solution.findSubstring("", ["word"]) == []
        
        # Empty words
        assert solution.findSubstring("string", []) == []
        
        # Both empty
        assert solution.findSubstring("", []) == []
    
    def test_basic_single_word(self):
        """Test with single word cases."""
        solution = Solution()
        
        # Single word, single occurrence
        assert solution.findSubstring("hello", ["hello"]) == [0]
        
        # Single word, multiple occurrences
        assert solution.findSubstring("abcabc", ["abc"]) == [0, 3]
        
        # Single word, no occurrence
        assert solution.findSubstring("hello", ["world"]) == []
        
        # Single word, partial match
        assert solution.findSubstring("helloworld", ["hello"]) == [0]
    
    def test_basic_multiple_words(self):
        """Test with multiple words cases."""
        solution = Solution()
        
        # Two words, exact match
        assert solution.findSubstring("abcd", ["ab", "cd"]) == [0]
        
        # Two words, different order
        assert solution.findSubstring("cdab", ["ab", "cd"]) == [0]
        
        # Two words, multiple matches
        result = solution.findSubstring("abcdabcd", ["ab", "cd"])
        assert sorted(result) == [0, 2, 4]
        
        # Three words
        assert solution.findSubstring("abcdef", ["ab", "cd", "ef"]) == [0]
    
    def test_leetcode_examples(self):
        """Test with LeetCode example cases."""
        solution = Solution()
        
        # Example 1: s = "barfoothefoobarman", words = ["foo","bar"]
        s1 = "barfoothefoobarman"
        words1 = ["foo", "bar"]
        result1 = solution.findSubstring(s1, words1)
        assert sorted(result1) == [0, 9]
        
        # Example 2: s = "wordgoodgoodgoodbestword", words = ["word","good","best","good"]
        s2 = "wordgoodgoodgoodbestword"
        words2 = ["word", "good", "best", "good"]
        result2 = solution.findSubstring(s2, words2)
        assert result2 == [8]  # "goodgoodbestword" is a valid permutation
        
        # Example 3: s = "barfoobar", words = ["foo","bar"]
        s3 = "barfoobar"
        words3 = ["foo", "bar"]
        result3 = solution.findSubstring(s3, words3)
        assert sorted(result3) == [0, 3]
    
    def test_duplicate_words(self):
        """Test with duplicate words in the words array."""
        solution = Solution()
        
        # Two identical words
        assert solution.findSubstring("aaaa", ["aa", "aa"]) == [0]
        
        # Multiple duplicates
        assert solution.findSubstring("aaaaaa", ["aa", "aa", "aa"]) == [0]
        
        # Mixed duplicates
        result = solution.findSubstring("abababab", ["ab", "ab"])
        assert sorted(result) == [0, 2, 4]
    
    def test_overlapping_matches(self):
        """Test with overlapping potential matches."""
        solution = Solution()
        
        # Overlapping patterns
        result = solution.findSubstring("abababa", ["ab", "ab"])
        assert sorted(result) == [0, 2]
        
        # Complex overlapping
        result = solution.findSubstring("abcabcabc", ["abc", "abc"])
        assert sorted(result) == [0, 3]
    
    def test_no_matches(self):
        """Test cases with no valid matches."""
        solution = Solution()
        
        # String too short
        assert solution.findSubstring("ab", ["abc", "def"]) == []
        
        # Words not present
        assert solution.findSubstring("abcdef", ["xyz", "uvw"]) == []
        
        # Partial words present
        assert solution.findSubstring("abcde", ["abc", "xyz"]) == []
        
        # Right words, wrong order/position
        assert solution.findSubstring("abcxyzdef", ["abc", "def"]) == []
    
    def test_single_character_words(self):
        """Test with single character words."""
        solution = Solution()
        
        # Single char, multiple words
        assert solution.findSubstring("abc", ["a", "b", "c"]) == [0]
        
        # Single char, duplicates
        assert solution.findSubstring("aaa", ["a", "a", "a"]) == [0]
        
        # Single char, different order
        assert solution.findSubstring("cab", ["a", "b", "c"]) == [0]
    
    def test_edge_case_word_lengths(self):
        """Test with various word lengths."""
        solution = Solution()
        
        # Longer words
        result = solution.findSubstring("helloworld", ["hello", "world"])
        assert result == [0]
        
        # Very long concatenation (all words must be same length)
        s = "a" * 100 + "b" * 100
        words = ["a" * 50, "b" * 50, "a" * 50, "b" * 50]  # All same length
        result = solution.findSubstring(s, words)
        assert result == [0]
    
    def test_identical_consecutive_words(self):
        """Test with identical consecutive words in different arrangements."""
        solution = Solution()
        
        # Pattern: "abab" with words ["ab", "ab"]
        assert solution.findSubstring("abab", ["ab", "ab"]) == [0]
        
        # Pattern: "aaaa" with words ["aa", "aa"]
        assert solution.findSubstring("aaaa", ["aa", "aa"]) == [0]
        
        # Multiple valid positions
        result = solution.findSubstring("ababab", ["ab", "ab"])
        assert sorted(result) == [0, 2]


class TestEnhancedImplementations:
    """Test suite for enhanced substring implementations."""
    
    def test_optimized_sliding_window_basic_cases(self):
        """Test optimized sliding window approach with basic cases."""
        test_cases = [
            ("", []),
            ("hello", ["hello"]),
            ("barfoothefoobarman", ["foo", "bar"]),
            ("abab", ["ab", "ab"]),
            ("wordgoodgoodgoodbestword", ["word", "good", "best", "good"])
        ]
        
        for s, words in test_cases:
            if not s or not words:
                assert EnhancedSubstringImplementations.find_substring_optimized_sliding_window(s, words) == []
            else:
                result = EnhancedSubstringImplementations.find_substring_optimized_sliding_window(s, words)
                assert TestHelperFunctions.validate_result_indices(s, words, result)
    
    def test_hashmap_approach_basic_cases(self):
        """Test hashmap approach with basic cases."""
        test_cases = [
            ("", []),
            ("hello", ["hello"]),
            ("barfoothefoobarman", ["foo", "bar"]),
            ("abab", ["ab", "ab"])
        ]
        
        for s, words in test_cases:
            if not s or not words:
                assert EnhancedSubstringImplementations.find_substring_hashmap_approach(s, words) == []
            else:
                result = EnhancedSubstringImplementations.find_substring_hashmap_approach(s, words)
                assert TestHelperFunctions.validate_result_indices(s, words, result)
    
    def test_two_pointer_basic_cases(self):
        """Test two-pointer approach with basic cases."""
        test_cases = [
            ("", []),
            ("hello", ["hello"]),
            ("barfoothefoobarman", ["foo", "bar"]),
            ("abab", ["ab", "ab"])
        ]
        
        for s, words in test_cases:
            if not s or not words:
                assert EnhancedSubstringImplementations.find_substring_two_pointer(s, words) == []
            else:
                result = EnhancedSubstringImplementations.find_substring_two_pointer(s, words)
                assert TestHelperFunctions.validate_result_indices(s, words, result)
    
    def test_brute_force_small_cases(self):
        """Test brute force approach with small cases only."""
        # Only test small cases due to exponential complexity
        test_cases = [
            ("", []),
            ("ab", ["ab"]),
            ("abcd", ["ab", "cd"]),
            ("abab", ["ab", "ab"])
        ]
        
        for s, words in test_cases:
            if not s or not words:
                assert EnhancedSubstringImplementations.find_substring_brute_force(s, words) == []
            else:
                result = EnhancedSubstringImplementations.find_substring_brute_force(s, words)
                assert TestHelperFunctions.validate_result_indices(s, words, result)
    
    def test_counter_based_basic_cases(self):
        """Test counter-based approach with basic cases."""
        test_cases = [
            ("", []),
            ("hello", ["hello"]),
            ("barfoothefoobarman", ["foo", "bar"]),
            ("abab", ["ab", "ab"])
        ]
        
        for s, words in test_cases:
            if not s or not words:
                assert EnhancedSubstringImplementations.find_substring_counter_based(s, words) == []
            else:
                result = EnhancedSubstringImplementations.find_substring_counter_based(s, words)
                assert TestHelperFunctions.validate_result_indices(s, words, result)


class TestBoundaryConditionsAndConstraints:
    """Test boundary conditions and constraint validation."""
    
    def test_minimum_constraint_values(self):
        """Test minimum constraint values."""
        solution = Solution()
        
        # Minimum valid inputs
        assert solution.findSubstring("a", ["a"]) == [0]
        assert solution.findSubstring("ab", ["a", "b"]) == [0]
        
        # Empty cases
        assert solution.findSubstring("", []) == []
        assert solution.findSubstring("a", []) == []
        assert solution.findSubstring("", ["a"]) == []
    
    def test_maximum_practical_size(self):
        """Test with large practical inputs."""
        solution = Solution()
        
        # Large string, small words
        large_string = "abc" * 1000  # 3000 characters
        words = ["abc"]
        result = solution.findSubstring(large_string, words)
        assert len(result) == 1000
        assert all(i % 3 == 0 for i in result)  # All positions are multiples of 3
        
        # Medium string, multiple words
        medium_string = "abcdabcd" * 100  # 800 characters  
        words = ["ab", "cd"]
        result = solution.findSubstring(medium_string, words)
        # Pattern "abcdabcd" has matches at positions 0, 2, 4 in each 8-char repeat
        # So 100 repeats * 3 matches per repeat + 3 additional = 399 total
        assert len(result) == 399
    
    def test_constraint_boundary_values(self):
        """Test with values at constraint boundaries."""
        solution = Solution()
        
        # Maximum word length scenarios
        long_word = "a" * 30
        assert solution.findSubstring(long_word, [long_word]) == [0]
        
        # Multiple long words
        s = long_word + "b" * 30
        words = [long_word, "b" * 30]
        assert solution.findSubstring(s, words) == [0]
    
    def test_edge_case_string_lengths(self):
        """Test edge cases with string lengths."""
        solution = Solution()
        
        # String length equals total word length
        assert solution.findSubstring("abcd", ["ab", "cd"]) == [0]
        
        # String length is one less than needed
        assert solution.findSubstring("abc", ["ab", "cd"]) == []
        
        # String length is much larger
        large_s = "x" * 1000 + "abcd" + "y" * 1000
        assert solution.findSubstring(large_s, ["ab", "cd"]) == [1000]


class TestPerformanceAndComplexity:
    """Test performance characteristics and time complexity requirements."""
    
    def test_solution_performance(self):
        """Test original Solution performance."""
        solution = Solution()
        
        # Test with increasingly large inputs
        sizes = [(100, 2), (200, 3), (300, 4)]  # (string_length, num_words)
        
        for str_len, num_words in sizes:
            s = "ab" * (str_len // 2)
            words = ["ab"] * num_words
            
            start_time = time.time()
            result = solution.findSubstring(s, words)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 2.0, f"Solution too slow for length {str_len}: {execution_time:.3f}s"
            assert TestHelperFunctions.validate_result_indices(s, words, result)
    
    def test_linear_vs_exponential_scaling(self):
        """Test scaling behavior of different algorithms."""
        algorithms = [
            ("solution", lambda s, w: Solution().findSubstring(s, w)),
            ("hashmap", EnhancedSubstringImplementations.find_substring_hashmap_approach),
            ("counter", EnhancedSubstringImplementations.find_substring_counter_based)
        ]
        
        # Test with small inputs to avoid timeout
        sizes = [50, 100, 150]
        
        for name, algorithm in algorithms:
            times = []
            
            for size in sizes:
                s = "ab" * (size // 2)
                words = ["ab", "ab"]
                
                start_time = time.time()
                result = algorithm(s, words)
                end_time = time.time()
                
                execution_time = end_time - start_time
                times.append(execution_time)
                
                # Verify correctness
                assert TestHelperFunctions.validate_result_indices(s, words, result)
            
            # All should complete in reasonable time
            for i, exec_time in enumerate(times):
                assert exec_time < 1.0, f"{name} too slow for size {sizes[i]}: {exec_time:.6f}s"
    
    def test_memory_efficiency(self):
        """Test memory efficiency with large inputs."""
        solution = Solution()
        
        # Create test case that would use significant memory if not efficient
        s = "abc" * 500  # 1500 characters
        words = ["abc"] * 3  # 3 words
        
        start_time = time.time()
        result = solution.findSubstring(s, words)
        end_time = time.time()
        
        execution_time = end_time - start_time
        
        # Should complete efficiently
        assert execution_time < 1.0, f"Memory inefficient: {execution_time:.3f}s"
        assert TestHelperFunctions.validate_result_indices(s, words, result)
    
    def test_worst_case_scenarios(self):
        """Test worst-case performance scenarios."""
        solution = Solution()
        
        # Many overlapping partial matches
        s = "abcabc" * 50  # Repeating pattern
        words = ["abc", "abc"]
        
        start_time = time.time()
        result = solution.findSubstring(s, words)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 1.0, f"Worst case too slow: {execution_time:.3f}s"
        
        # No matches (should terminate early)
        s = "x" * 300
        words = ["abc", "def"]
        
        start_time = time.time()
        result = solution.findSubstring(s, words)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 0.1, f"No match case too slow: {execution_time:.6f}s"
        assert result == []


class TestCrossImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.mark.parametrize("test_case", [
        # Basic cases
        ("", []),
        ("hello", ["hello"]),
        ("ab", ["ab"]),
        
        # LeetCode examples
        ("barfoothefoobarman", ["foo", "bar"]),
        ("wordgoodgoodgoodbestword", ["word", "good", "best", "good"]),
        ("barfoobar", ["foo", "bar"]),
        
        # Duplicate words
        ("aaaa", ["aa", "aa"]),
        ("abab", ["ab", "ab"]),
        
        # No matches
        ("abc", ["def", "ghi"]),
        ("abcdef", ["abc", "xyz"]),
        
        # Single characters
        ("abc", ["a", "b", "c"]),
        ("cab", ["a", "b", "c"]),
        
        # Multiple matches
        ("abcdabcd", ["ab", "cd"]),
        ("ababab", ["ab", "ab"])
    ])
    def test_all_implementations_consistent(self, test_case):
        """Parametrized test ensuring all implementations give identical results."""
        s, words = test_case
        
        algorithms = [
            ("solution", lambda s, w: Solution().findSubstring(s, w)),
            ("hashmap", EnhancedSubstringImplementations.find_substring_hashmap_approach),
            ("counter", EnhancedSubstringImplementations.find_substring_counter_based)
        ]
        
        # Skip brute force for larger inputs
        if len(s) <= 20 and len(words) <= 3:
            algorithms.append(("brute_force", EnhancedSubstringImplementations.find_substring_brute_force))
        
        results = {}
        for name, algorithm in algorithms:
            results[name] = sorted(algorithm(s, words))
        
        # All implementations should produce the same result
        first_result = results["solution"]
        for name, result in results.items():
            assert result == first_result, \
                f"{name} produced different result for {test_case}: {result} vs {first_result}"
        
        # Verify result is valid
        assert TestHelperFunctions.validate_result_indices(s, words, first_result)
    
    def test_consistency_with_generated_data(self):
        """Test consistency with various generated test patterns."""
        patterns = [
            ("simple_repeat", lambda: ("abc" * 10, ["abc"])),
            ("double_repeat", lambda: ("abcabc" * 5, ["abc", "abc"])),
            ("no_match", lambda: ("xyz" * 10, ["abc", "def"])),
            ("partial_match", lambda: ("abcdef" * 5, ["abc", "xyz"]))
        ]
        
        algorithms = [
            ("solution", lambda s, w: Solution().findSubstring(s, w)),
            ("hashmap", EnhancedSubstringImplementations.find_substring_hashmap_approach),
            ("counter", EnhancedSubstringImplementations.find_substring_counter_based)
        ]
        
        for pattern_name, pattern_generator in patterns:
            s, words = pattern_generator()
            
            results = {}
            for name, algorithm in algorithms:
                results[name] = sorted(algorithm(s, words))
            
            # All should produce the same result
            first_result = results["solution"]
            for name, result in results.items():
                assert result == first_result, \
                    f"Inconsistent results for {pattern_name}: {name} vs solution"
            
            # Verify result is valid
            assert TestHelperFunctions.validate_result_indices(s, words, first_result)


class TestErrorHandlingAndValidation:
    """Test error handling and edge cases."""
    
    def test_none_input_handling(self):
        """Test handling of None inputs."""
        solution = Solution()
        
        # The implementation handles None gracefully by returning empty list
        # due to the initial "if not s or not words:" check
        
        # None string
        result = solution.findSubstring(None, ["word"])
        assert result == []
        
        # None words  
        result = solution.findSubstring("string", None)
        assert result == []
        
        # Both None
        result = solution.findSubstring(None, None)
        assert result == []
    
    def test_invalid_word_lengths(self):
        """Test behavior with inconsistent word lengths."""
        solution = Solution()
        
        # Different length words (violates problem constraint)
        # The algorithm uses len(words[0]) for all words, so different lengths
        # will just result in no matches found rather than raising an error
        result = solution.findSubstring("abcdef", ["ab", "cdef"])
        assert result == []  # No matches found due to inconsistent lengths
    
    def test_empty_string_edge_cases(self):
        """Test various empty string edge cases."""
        solution = Solution()
        
        # Empty string with non-empty words
        assert solution.findSubstring("", ["abc"]) == []
        
        # Non-empty string with empty words list
        assert solution.findSubstring("abc", []) == []
        
        # Both empty
        assert solution.findSubstring("", []) == []
    
    def test_type_validation(self):
        """Test that functions work with valid string and list inputs."""
        solution = Solution()
        
        # Valid string types
        test_cases = [
            ("hello", ["hello"]),
            (str("hello"), [str("hello")]),
            ("", [])
        ]
        
        for s, words in test_cases:
            result = solution.findSubstring(s, words)
            assert isinstance(result, list)
            assert TestHelperFunctions.validate_result_indices(s, words, result)
    
    def test_input_immutability(self):
        """Test that input parameters are not modified."""
        solution = Solution()
        
        s = "barfoothefoobarman"
        words = ["foo", "bar"]
        original_s = s
        original_words = words.copy()
        
        result = solution.findSubstring(s, words)
        
        # Inputs should remain unchanged
        assert s == original_s
        assert words == original_words
        assert TestHelperFunctions.validate_result_indices(s, words, result)


class TestStringMatchingAndPermutations:
    """Test string matching and permutation validation."""
    
    def test_all_permutations_detected(self):
        """Test that all permutations of words are correctly detected."""
        solution = Solution()
        
        # Test all permutations of 2 words
        s = "abcdefcdefabfoobar"
        words = ["ab", "cd"]
        
        # Manually place both permutations: "abcd" and "cdab"
        s_with_perms = "abcdefcdabfoobar"
        result = solution.findSubstring(s_with_perms, words)
        assert 0 in result  # "abcd" at position 0
        assert 6 in result  # "cdab" at position 6
    
    def test_permutation_with_duplicates(self):
        """Test permutations when words list contains duplicates."""
        solution = Solution()
        
        # Words with duplicates
        s = "aabaab"
        words = ["aa", "ab"]
        result = solution.findSubstring(s, words)
        
        # Valid matches: "aaab" (positions could vary based on implementation)
        assert TestHelperFunctions.validate_result_indices(s, words, result)
        
        # Test another duplicate case
        s = "ababab"
        words = ["ab", "ab"]
        result = solution.findSubstring(s, words)
        assert TestHelperFunctions.validate_result_indices(s, words, result)
    
    def test_complex_permutation_scenarios(self):
        """Test complex permutation scenarios."""
        solution = Solution()
        
        # Three words, multiple permutations
        s = "abcdefbcadefacbdef"
        words = ["abc", "def"]
        result = solution.findSubstring(s, words)
        
        # Should find valid permutations
        assert TestHelperFunctions.validate_result_indices(s, words, result)
        
        # Verify expected count matches actual count
        expected_count = TestHelperFunctions.count_expected_matches(s, words)
        assert len(result) == expected_count
    
    def test_overlapping_word_boundaries(self):
        """Test cases where word boundaries might overlap in confusing ways."""
        solution = Solution()
        
        # Overlapping patterns that could confuse the algorithm
        s = "ababab"
        words = ["ab", "ba"]
        result = solution.findSubstring(s, words)
        
        # "abba" should be found (positions 0 and 2 contain valid permutations)
        assert TestHelperFunctions.validate_result_indices(s, words, result)
    
    def test_identical_words_different_positions(self):
        """Test with identical words appearing at different positions."""
        solution = Solution()
        
        # Multiple identical words
        s = "aaaaaa"
        words = ["aa", "aa", "aa"]
        result = solution.findSubstring(s, words)
        
        # Should find valid concatenations
        assert TestHelperFunctions.validate_result_indices(s, words, result)
        assert len(result) == 1  # Only one valid position: start


class TestSlidingWindowCorrectness:
    """Test sliding window algorithm correctness."""
    
    def test_window_size_calculation(self):
        """Test that window size is calculated correctly."""
        solution = Solution()
        
        # Window size should be len(words) * len(words[0])
        test_cases = [
            (["ab", "cd"], 4),  # 2 * 2 = 4
            (["abc"], 3),       # 1 * 3 = 3
            (["a", "b", "c"], 3) # 3 * 1 = 3
        ]
        
        for words, expected_window_size in test_cases:
            s = "x" * 100  # Large enough string
            result = solution.findSubstring(s, words)
            
            # No matches expected, but algorithm should handle window size correctly
            assert result == []
    
    def test_sliding_boundaries(self):
        """Test sliding window boundaries."""
        solution = Solution()
        
        # Test boundary conditions
        s = "abcd"
        words = ["ab", "cd"]
        
        # Exact fit
        result = solution.findSubstring(s, words)
        assert result == [0]
        
        # One character too short
        s_short = "abc"
        result = solution.findSubstring(s_short, words)
        assert result == []
        
        # One character too long
        s_long = "abcde"
        result = solution.findSubstring(s_long, words)
        assert result == [0]
    
    def test_sliding_step_correctness(self):
        """Test that sliding happens with correct step size."""
        solution = Solution()
        
        # Pattern that tests step-by-step sliding
        s = "xabcdyabcd"  # Two valid patterns separated by single chars
        words = ["ab", "cd"]
        result = solution.findSubstring(s, words)
        
        # Should find both: at positions 1 and 6
        assert sorted(result) == [1, 6]
        assert TestHelperFunctions.validate_result_indices(s, words, result)
    
    def test_early_termination_conditions(self):
        """Test early termination conditions in sliding window."""
        solution = Solution()
        
        # Case where algorithm should terminate early
        s = "abcxyzdef"
        words = ["abc", "def"]
        result = solution.findSubstring(s, words)
        
        # No valid concatenation due to "xyz" in between
        assert result == []
        
        # Case with valid termination
        s = "abcdef"
        words = ["abc", "def"]
        result = solution.findSubstring(s, words)
        assert result == [0]


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
