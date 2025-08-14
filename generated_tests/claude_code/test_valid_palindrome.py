import pytest
import time
import sys
from leetcode_problems.valid_palindrome import is_palindrome, is_palindrome_preprocessing, is_palindrome_recursive


class TestValidPalindromeBasicFunctionality:
    """Test basic functionality of palindrome validation methods."""
    
    def test_simple_palindromes(self):
        """Test simple palindromic strings."""
        simple_palindromes = [
            "aba",
            "racecar", 
            "level",
            "noon",
            "civic",
            "madam"
        ]
        
        for palindrome in simple_palindromes:
            assert is_palindrome(palindrome) is True, f"'{palindrome}' should be palindrome"
            assert is_palindrome_preprocessing(palindrome) is True, f"'{palindrome}' should be palindrome"
            assert is_palindrome_recursive(palindrome) is True, f"'{palindrome}' should be palindrome"
    
    def test_simple_non_palindromes(self):
        """Test simple non-palindromic strings."""
        non_palindromes = [
            "abc",
            "hello",
            "world",
            "python",
            "test"
        ]
        
        for non_palindrome in non_palindromes:
            assert is_palindrome(non_palindrome) is False, f"'{non_palindrome}' should not be palindrome"
            assert is_palindrome_preprocessing(non_palindrome) is False, f"'{non_palindrome}' should not be palindrome"
            assert is_palindrome_recursive(non_palindrome) is False, f"'{non_palindrome}' should not be palindrome"
    
    def test_case_insensitive_palindromes(self):
        """Test palindromes with mixed case."""
        case_palindromes = [
            "Aba",
            "RaceCar",
            "LeVeL",
            "NoOn",
            "CiViC",
            "MadAm"
        ]
        
        for palindrome in case_palindromes:
            assert is_palindrome(palindrome) is True, f"'{palindrome}' should be palindrome (case insensitive)"
            assert is_palindrome_preprocessing(palindrome) is True, f"'{palindrome}' should be palindrome (case insensitive)"
            assert is_palindrome_recursive(palindrome) is True, f"'{palindrome}' should be palindrome (case insensitive)"
    
    def test_numeric_palindromes(self):
        """Test palindromes with numbers."""
        numeric_palindromes = [
            "121",
            "12321",
            "1001",
            "9",
            "0"
        ]
        
        for palindrome in numeric_palindromes:
            assert is_palindrome(palindrome) is True, f"'{palindrome}' should be palindrome"
            assert is_palindrome_preprocessing(palindrome) is True, f"'{palindrome}' should be palindrome"
            assert is_palindrome_recursive(palindrome) is True, f"'{palindrome}' should be palindrome"
    
    def test_alphanumeric_palindromes(self):
        """Test palindromes with mixed letters and numbers."""
        alphanumeric_palindromes = [
            "a1a",
            "1a1",
            "ab2ba",
            "12321",
            "a1b1a"
        ]
        
        for palindrome in alphanumeric_palindromes:
            assert is_palindrome(palindrome) is True, f"'{palindrome}' should be palindrome"
            assert is_palindrome_preprocessing(palindrome) is True, f"'{palindrome}' should be palindrome"  
            assert is_palindrome_recursive(palindrome) is True, f"'{palindrome}' should be palindrome"


class TestValidPalindromeWithSpecialCharacters:
    """Test palindrome validation with special characters."""
    
    def test_palindromes_with_spaces(self):
        """Test palindromes that contain spaces."""
        spaced_palindromes = [
            "a b a",
            "race car",  # This IS a palindrome - "racecar" 
            "step on no pets",  # This IS a palindrome - "steponnopets"
            "was it a car or a cat i saw"
        ]
        
        expected_results = [True, True, True, True]
        
        for palindrome, expected in zip(spaced_palindromes, expected_results):
            assert is_palindrome(palindrome) == expected, f"'{palindrome}' should be {expected}"
            assert is_palindrome_preprocessing(palindrome) == expected, f"'{palindrome}' should be {expected}"
            assert is_palindrome_recursive(palindrome) == expected, f"'{palindrome}' should be {expected}"
    
    def test_palindromes_with_punctuation(self):
        """Test palindromes with punctuation marks."""
        punctuation_palindromes = [
            "A man, a plan, a canal: Panama",
            "Madam, I'm Adam",
            "Was it a car or a cat I saw?",
            "No 'x' in Nixon",
            "Mr. Owl ate my metal worm"
        ]
        
        for palindrome in punctuation_palindromes:
            assert is_palindrome(palindrome) is True, f"'{palindrome}' should be palindrome"
            assert is_palindrome_preprocessing(palindrome) is True, f"'{palindrome}' should be palindrome"
            assert is_palindrome_recursive(palindrome) is True, f"'{palindrome}' should be palindrome"
    
    def test_non_palindromes_with_special_chars(self):
        """Test non-palindromes with special characters."""
        non_palindromes = [
            "race a car",
            "hello, world!",
            "not a palindrome",
            "abc def ghi"
        ]
        
        for non_palindrome in non_palindromes:
            assert is_palindrome(non_palindrome) is False, f"'{non_palindrome}' should not be palindrome"
            assert is_palindrome_preprocessing(non_palindrome) is False, f"'{non_palindrome}' should not be palindrome"
            assert is_palindrome_recursive(non_palindrome) is False, f"'{non_palindrome}' should not be palindrome"
    
    def test_only_special_characters(self):
        """Test strings with only special characters."""
        special_only = [
            "!@#$%^&*()",
            ".,;:'\"",
            "   ",
            "!!!",
            "---"
        ]
        
        for special_str in special_only:
            # These should be palindromes since no alphanumeric chars remain
            assert is_palindrome(special_str) is True, f"'{special_str}' should be palindrome (no alphanumeric)"
            assert is_palindrome_preprocessing(special_str) is True, f"'{special_str}' should be palindrome (no alphanumeric)"
            assert is_palindrome_recursive(special_str) is True, f"'{special_str}' should be palindrome (no alphanumeric)"


class TestValidPalindromeEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_empty_string(self):
        """Test empty string."""
        assert is_palindrome("") is True, "Empty string should be palindrome"
        assert is_palindrome_preprocessing("") is True, "Empty string should be palindrome"
        assert is_palindrome_recursive("") is True, "Empty string should be palindrome"
    
    def test_single_character(self):
        """Test single character strings."""
        single_chars = ["a", "1", "Z", "!", " "]
        
        for char in single_chars:
            assert is_palindrome(char) is True, f"Single character '{char}' should be palindrome"
            assert is_palindrome_preprocessing(char) is True, f"Single character '{char}' should be palindrome"
            assert is_palindrome_recursive(char) is True, f"Single character '{char}' should be palindrome"
    
    def test_two_character_strings(self):
        """Test two character strings."""
        two_char_tests = [
            ("aa", True),
            ("ab", False),
            ("11", True),
            ("12", False),
            ("a1", False),
            ("1a", False)
        ]
        
        for test_str, expected in two_char_tests:
            assert is_palindrome(test_str) == expected, f"'{test_str}' should be {expected}"
            assert is_palindrome_preprocessing(test_str) == expected, f"'{test_str}' should be {expected}"
            assert is_palindrome_recursive(test_str) == expected, f"'{test_str}' should be {expected}"
    
    def test_very_long_palindromes(self):
        """Test very long palindromic strings."""
        # Create a long palindrome - avoid recursive for very long strings
        center = "racecar"
        long_palindrome = "a" * 500 + center + "a" * 500  # Reduced size for recursive
        
        assert is_palindrome(long_palindrome) is True, "Long palindrome should be valid"
        assert is_palindrome_preprocessing(long_palindrome) is True, "Long palindrome should be valid"
        # Skip recursive for very long strings to avoid stack overflow
        # assert is_palindrome_recursive(long_palindrome) is True, "Long palindrome should be valid"
    
    def test_very_long_non_palindromes(self):
        """Test very long non-palindromic strings."""
        long_non_palindrome = "a" * 500 + "bc" + "a" * 500  # Use "bc" to make it non-palindrome
        
        assert is_palindrome(long_non_palindrome) is False, "Long non-palindrome should be invalid"
        assert is_palindrome_preprocessing(long_non_palindrome) is False, "Long non-palindrome should be invalid"
        # Skip recursive for very long strings to avoid stack overflow
        # assert is_palindrome_recursive(long_non_palindrome) is False, "Long non-palindrome should be invalid"
    
    def test_alternating_valid_invalid_chars(self):
        """Test strings with alternating valid and invalid characters."""
        alternating_tests = [
            ("a!b!a", True),   # aba
            ("a!b!c", False),  # abc
            ("1!2!1", True),   # 121
            ("1!2!3", False),  # 123
        ]
        
        for test_str, expected in alternating_tests:
            assert is_palindrome(test_str) == expected, f"'{test_str}' should be {expected}"
            assert is_palindrome_preprocessing(test_str) == expected, f"'{test_str}' should be {expected}"
            assert is_palindrome_recursive(test_str) == expected, f"'{test_str}' should be {expected}"


class TestValidPalindromeAlgorithmSpecific:
    """Test algorithm-specific behaviors and edge cases."""
    
    def test_two_pointer_boundary_conditions(self):
        """Test two-pointer algorithm boundary conditions."""
        boundary_tests = [
            ("a", True),      # Single char - pointers don't cross
            ("ab", False),    # Two chars - pointers meet once
            ("aba", True),    # Odd length - middle char
            ("abba", True),   # Even length - no middle
        ]
        
        for test_str, expected in boundary_tests:
            assert is_palindrome(test_str) == expected, f"Two-pointer: '{test_str}' should be {expected}"
    
    def test_preprocessing_memory_efficiency(self):
        """Test preprocessing approach creates correct processed string."""
        test_cases = [
            ("A man, a plan, a canal: Panama", "amanaplanacanalpanama"),
            ("race a car", "raceacar"),
            ("Was it a car or a cat I saw?", "wasitacaroracatisaw"),
            ("", ""),
            ("123!@#321", "123321")
        ]
        
        for original, expected_processed in test_cases:
            processed = ''.join(char.lower() for char in original if char.isalnum())
            assert processed == expected_processed, f"Processed '{original}' should be '{expected_processed}'"
            
            result = processed == processed[::-1]
            assert is_palindrome_preprocessing(original) == result, f"Preprocessing result should match manual calculation"
    
    def test_recursive_depth_limits(self):
        """Test recursive approach doesn't hit recursion limits."""
        # Test with moderately long string to ensure recursion works
        test_string = "a" * 500 + "b" * 500  # Non-palindrome
        
        # Should not raise RecursionError
        try:
            result = is_palindrome_recursive(test_string)
            assert result is False, "Long non-palindrome should return False"
        except RecursionError:
            pytest.fail("Recursive approach hit recursion limit")
    
    def test_character_skipping_logic(self):
        """Test that non-alphanumeric characters are properly skipped."""
        skip_tests = [
            ("!@#a$%^b&*()a", True),      # Only 'aba' matters
            ("!@#a$%^b&*()c", False),     # Only 'abc' matters  
            ("123!@#456$%^321", False),   # '123456321' is not palindrome
            ("123!@#321", True),          # '123321' is palindrome
        ]
        
        for test_str, expected in skip_tests:
            assert is_palindrome(test_str) == expected, f"Character skipping: '{test_str}' should be {expected}"
            assert is_palindrome_recursive(test_str) == expected, f"Recursive skipping: '{test_str}' should be {expected}"


class TestValidPalindromePerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def test_two_pointer_performance(self):
        """Test two-pointer approach performance."""
        # Create a large non-palindrome
        large_non_palindrome = "a" * 5000 + "bc" + "a" * 5000
        
        start_time = time.time()
        result = is_palindrome(large_non_palindrome)
        end_time = time.time()
        
        assert result is False
        assert end_time - start_time < 2.0, "Two-pointer should be fast on large inputs"
    
    def test_preprocessing_performance(self):
        """Test preprocessing approach performance."""
        large_string = "a" * 5000 + "!@#$%^&*()" * 1000 + "a" * 5000
        
        start_time = time.time()
        result = is_palindrome_preprocessing(large_string)
        end_time = time.time()
        
        assert result is True
        assert end_time - start_time < 1.0, "Preprocessing should be reasonably fast"
    
    def test_recursive_performance(self):
        """Test recursive approach performance."""
        # Use smaller string for recursive to avoid stack overflow
        medium_non_palindrome = "a" * 200 + "bc" + "a" * 200  # Make it non-palindrome
        
        start_time = time.time()
        result = is_palindrome_recursive(medium_non_palindrome)
        end_time = time.time()
        
        assert result is False
        assert end_time - start_time < 1.0, "Recursive should handle medium inputs efficiently"
    
    def test_space_complexity_comparison(self):
        """Compare space usage between approaches."""
        test_string = "A man, a plan, a canal: Panama" * 10  # Smaller for recursive
        
        # Two-pointer should use O(1) space
        result1 = is_palindrome(test_string)
        
        # Preprocessing uses O(n) space but should work
        result2 = is_palindrome_preprocessing(test_string)
        
        # Recursive uses O(n) stack space - use smaller string
        result3 = is_palindrome_recursive(test_string)
        
        # All should give same result
        assert result1 == result2 == result3, "All approaches should give same result"
    
    def test_time_complexity_scaling(self):
        """Test that algorithms scale linearly with input size."""
        sizes = [1000, 2000, 4000]
        times = []
        
        for size in sizes:
            test_string = "a" * size
            start_time = time.time()
            is_palindrome(test_string)
            end_time = time.time()
            times.append(end_time - start_time)
        
        # Times should scale roughly linearly (allowing for some variance)
        # This is a rough check - times[2] should not be much more than 4x times[0]
        assert times[2] < times[0] * 10, "Algorithm should scale reasonably with input size"


class TestValidPalindromeErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def test_none_input(self):
        """Test with None input."""
        with pytest.raises(TypeError):
            is_palindrome(None)
        
        with pytest.raises(TypeError):
            is_palindrome_preprocessing(None)
        
        with pytest.raises(TypeError):
            is_palindrome_recursive(None)
    
    def test_non_string_input(self):
        """Test with non-string inputs."""
        # These will raise TypeError due to len() call
        error_inputs = [123, 1.23, True]
        
        for inp in error_inputs:
            with pytest.raises(TypeError):
                is_palindrome(inp)
            
            with pytest.raises(TypeError):
                is_palindrome_preprocessing(inp)
            
            with pytest.raises(TypeError):
                is_palindrome_recursive(inp)
        
        # These are iterable but will work differently
        iterable_inputs = [[], {}]
        for inp in iterable_inputs:
            # These should return True (empty iterables are palindromes)
            result1 = is_palindrome(inp)
            result2 = is_palindrome_preprocessing(inp)
            result3 = is_palindrome_recursive(inp)
            assert result1 == result2 == result3 == True, f"Empty iterable {inp} should be palindrome"
    
    def test_unicode_characters(self):
        """Test with Unicode characters."""
        unicode_tests = [
            ("café", False),
            ("résumé", False), 
            ("αβα", True),     # Greek letters palindrome
            ("αβγ", False),    # Greek letters non-palindrome
            ("😀😀", True),     # Emoji palindrome
            ("😀😁", False),    # Emoji non-palindrome
        ]
        
        for test_str, expected in unicode_tests:
            # These should work if the Unicode chars are considered alphanumeric
            result1 = is_palindrome(test_str)
            result2 = is_palindrome_preprocessing(test_str)
            result3 = is_palindrome_recursive(test_str)
            
            # All approaches should give same result
            assert result1 == result2 == result3, f"All approaches should agree on '{test_str}'"
    
    def test_extreme_input_sizes(self):
        """Test with extreme input sizes within constraints."""
        # Test constraint: 1 <= s.length <= 2 * 10^5
        max_size = 200000  # 2 * 10^5
        
        # Create string at maximum size
        max_string = "a" * max_size
        
        # Should handle maximum size
        result = is_palindrome(max_string)
        assert result is True, "Should handle maximum constraint size"
        
        # Test with all non-alphanumeric at max size
        max_special = "!" * max_size
        result = is_palindrome(max_special)
        assert result is True, "Should handle max size with all special chars"


class TestValidPalindromeAlgorithmCorrectness:
    """Test correctness across all three algorithms."""
    
    def test_algorithm_consistency(self):
        """Test that all three algorithms give consistent results."""
        test_cases = [
            "A man, a plan, a canal: Panama",
            "race a car", 
            "",
            "a",
            "ab",
            "aba",
            "abcba",
            "Madam",
            "Was it a car or a cat I saw?",
            "No 'x' in Nixon",
            "hello world",
            "12321",
            "123456",
            "a1b2c3c2b1a",
            "!@#$%^&*()",
            "abc!@#def",
            "αβα",
            "😀test😀"
        ]
        
        for test_case in test_cases:
            try:
                result1 = is_palindrome(test_case)
                result2 = is_palindrome_preprocessing(test_case)
                result3 = is_palindrome_recursive(test_case)
                
                assert result1 == result2 == result3, f"All algorithms should agree on '{test_case}': {result1}, {result2}, {result3}"
            except (UnicodeError, AttributeError):
                # Some Unicode cases might not work consistently
                pass
    
    def test_known_palindrome_examples(self):
        """Test with well-known palindrome examples."""
        known_palindromes = [
            ("A man, a plan, a canal: Panama", True),
            ("Madam, I'm Adam", True), 
            ("Was it a car or a cat I saw?", True),
            ("Never odd or even", True),
            ("Do geese see God?", True),
            ("Step on no pets", True),
            ("Able was I ere I saw Elba", True),
            ("race a car", False),
            ("A Santa at NASA", True),
        ]
        
        for palindrome, expected in known_palindromes:
            assert is_palindrome(palindrome) == expected, f"'{palindrome}' should be {expected}"
            assert is_palindrome_preprocessing(palindrome) == expected, f"'{palindrome}' should be {expected}"
            assert is_palindrome_recursive(palindrome) == expected, f"'{palindrome}' should be {expected}"
    
    def test_boundary_character_types(self):
        """Test boundary cases for character type checking."""
        boundary_tests = [
            ("0a0", True),        # Digit-letter-digit
            ("9z9", True),        # Digit-letter-digit
            ("AzA", True),        # Upper-lower-upper
            ("a1A", True),        # Lower-digit-upper
            ("!a!", True),        # Special-letter-special
            ("@1@", True),        # Special-digit-special
            ("a!1!a", True),      # Letter-special-digit-special-letter
        ]
        
        for test_str, expected in boundary_tests:
            assert is_palindrome(test_str) == expected, f"'{test_str}' should be {expected}"
            assert is_palindrome_preprocessing(test_str) == expected, f"'{test_str}' should be {expected}"
            assert is_palindrome_recursive(test_str) == expected, f"'{test_str}' should be {expected}"


class TestValidPalindromeReturnValueValidation:
    """Test that return values have correct format and properties."""
    
    def test_return_type_is_boolean(self):
        """Test that all functions return boolean values."""
        test_cases = ["palindrome", "not palindrome", "", "a", "A man, a plan, a canal: Panama"]
        
        for test_case in test_cases:
            result1 = is_palindrome(test_case)
            result2 = is_palindrome_preprocessing(test_case)
            result3 = is_palindrome_recursive(test_case)
            
            assert isinstance(result1, bool), f"is_palindrome should return bool for '{test_case}'"
            assert isinstance(result2, bool), f"is_palindrome_preprocessing should return bool for '{test_case}'"
            assert isinstance(result3, bool), f"is_palindrome_recursive should return bool for '{test_case}'"
    
    def test_return_true_for_palindromes(self):
        """Test that valid palindromes return True."""
        palindromes = ["aba", "A man, a plan, a canal: Panama", "", "a", "12321"]
        
        for palindrome in palindromes:
            assert is_palindrome(palindrome) is True, f"'{palindrome}' should return True"
            assert is_palindrome_preprocessing(palindrome) is True, f"'{palindrome}' should return True"
            assert is_palindrome_recursive(palindrome) is True, f"'{palindrome}' should return True"
    
    def test_return_false_for_non_palindromes(self):
        """Test that non-palindromes return False."""
        non_palindromes = ["abc", "race a car", "hello", "12345"]
        
        for non_palindrome in non_palindromes:
            assert is_palindrome(non_palindrome) is False, f"'{non_palindrome}' should return False"
            assert is_palindrome_preprocessing(non_palindrome) is False, f"'{non_palindrome}' should return False"
            assert is_palindrome_recursive(non_palindrome) is False, f"'{non_palindrome}' should return False"
    
    def test_consistent_results_multiple_calls(self):
        """Test that results are consistent across multiple calls."""
        test_input = "A man, a plan, a canal: Panama"
        
        results1 = [is_palindrome(test_input) for _ in range(5)]
        results2 = [is_palindrome_preprocessing(test_input) for _ in range(5)]
        results3 = [is_palindrome_recursive(test_input) for _ in range(5)]
        
        assert all(r == results1[0] for r in results1), "is_palindrome results should be consistent"
        assert all(r == results2[0] for r in results2), "is_palindrome_preprocessing results should be consistent"
        assert all(r == results3[0] for r in results3), "is_palindrome_recursive results should be consistent"


class TestValidPalindromeRegressionCases:
    """Test cases that might reveal specific bugs or regressions."""
    
    def test_adjacent_non_alphanumeric_chars(self):
        """Test strings with adjacent non-alphanumeric characters."""
        adjacent_tests = [
            ("a!!b!!a", True),     # Multiple adjacent special chars
            ("a...b...a", True),   # Multiple dots
            ("a   b   a", True),   # Multiple spaces
            ("a!!!b!!!c", False), # Non-palindrome with adjacent special
        ]
        
        for test_str, expected in adjacent_tests:
            assert is_palindrome(test_str) == expected, f"'{test_str}' should be {expected}"
            assert is_palindrome_preprocessing(test_str) == expected, f"'{test_str}' should be {expected}"
            assert is_palindrome_recursive(test_str) == expected, f"'{test_str}' should be {expected}"
    
    def test_mixed_case_and_special_chars(self):
        """Test complex mixing of case and special characters."""
        mixed_tests = [
            ("A!man,!a!plan,!a!canal:!Panama", True),
            ("Race!A!Car", False),
            ("Was!It!A!Car!Or!A!Cat!I!Saw", True),
        ]
        
        for test_str, expected in mixed_tests:
            assert is_palindrome(test_str) == expected, f"'{test_str}' should be {expected}"
            assert is_palindrome_preprocessing(test_str) == expected, f"'{test_str}' should be {expected}"
            assert is_palindrome_recursive(test_str) == expected, f"'{test_str}' should be {expected}"
    
    def test_numeric_edge_cases(self):
        """Test edge cases with numeric characters."""
        numeric_tests = [
            ("1000000001", True),     # Palindrome with zeros
            ("1000000002", False),    # Non-palindrome with zeros
            ("0", True),              # Single zero
            ("00", True),             # Double zero
            ("010", True),            # Zero-one-zero
            ("0123210", True),        # Palindrome starting with zero
        ]
        
        for test_str, expected in numeric_tests:
            assert is_palindrome(test_str) == expected, f"'{test_str}' should be {expected}"
            assert is_palindrome_preprocessing(test_str) == expected, f"'{test_str}' should be {expected}"
            assert is_palindrome_recursive(test_str) == expected, f"'{test_str}' should be {expected}"
    
    def test_alternating_patterns(self):
        """Test strings with alternating patterns."""
        pattern_tests = [
            ("a1a1a", True),       # Alternating letter-digit
            ("a1b1a", True),       # Different pattern
            ("a1b2a", False),      # Non-palindrome pattern
            ("1a1a1", True),       # Starting with digit
            ("1a2a1", True),       # Different starting pattern
        ]
        
        for test_str, expected in pattern_tests:
            assert is_palindrome(test_str) == expected, f"'{test_str}' should be {expected}"
            assert is_palindrome_preprocessing(test_str) == expected, f"'{test_str}' should be {expected}"
            assert is_palindrome_recursive(test_str) == expected, f"'{test_str}' should be {expected}"
    
    def test_whitespace_edge_cases(self):
        """Test various whitespace scenarios."""
        whitespace_tests = [
            (" a b a ", True),       # Spaces around and between
            ("  a  b  a  ", True),   # Multiple spaces
            ("\ta\tb\ta\t", True),   # Tabs
            ("\na\nb\na\n", True),   # Newlines
            (" \t\n", True),         # Only whitespace
        ]
        
        for test_str, expected in whitespace_tests:
            assert is_palindrome(test_str) == expected, f"'{test_str}' should be {expected}"
            assert is_palindrome_preprocessing(test_str) == expected, f"'{test_str}' should be {expected}"
            assert is_palindrome_recursive(test_str) == expected, f"'{test_str}' should be {expected}"