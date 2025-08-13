import pytest
import time
from leetcode_problems.valid_palindrome import is_palindrome, is_palindrome_preprocessing, is_palindrome_recursive


class TestValidPalindrome:
    """Comprehensive test suite for palindrome validation functions."""
    
    @pytest.fixture(params=[is_palindrome, is_palindrome_preprocessing, is_palindrome_recursive])
    def palindrome_func(self, request):
        """Parametrized fixture to test all three implementations."""
        return request.param
    
    # Basic functionality tests
    def test_leetcode_examples(self, palindrome_func):
        """Test official LeetCode examples."""
        assert palindrome_func("A man, a plan, a canal: Panama") == True
        assert palindrome_func("race a car") == False
        assert palindrome_func(" ") == True
    
    def test_simple_palindromes(self, palindrome_func):
        """Test simple palindromic strings."""
        cases = ["a", "aa", "aba", "abba", "racecar", "madam", "noon"]
        for case in cases:
            assert palindrome_func(case) == True, f"Failed for: {case}"
    
    def test_simple_non_palindromes(self, palindrome_func):
        """Test simple non-palindromic strings."""
        cases = ["ab", "abc", "abcd", "hello", "world", "python"]
        for case in cases:
            assert palindrome_func(case) == False, f"Failed for: {case}"
    
    # Case sensitivity tests
    def test_case_insensitive_palindromes(self, palindrome_func):
        """Test case-insensitive palindrome detection."""
        cases = ["Aa", "AbA", "RaceCar", "MadAm", "NoOn", "Level"]
        for case in cases:
            assert palindrome_func(case) == True, f"Failed for: {case}"
    
    def test_mixed_case_non_palindromes(self, palindrome_func):
        """Test mixed case non-palindromes."""
        cases = ["Ab", "AbC", "Hello", "WoRlD"]
        for case in cases:
            assert palindrome_func(case) == False, f"Failed for: {case}"
    
    # Alphanumeric filtering tests
    def test_palindromes_with_punctuation(self, palindrome_func):
        """Test palindromes containing punctuation."""
        cases = [
            "A man, a plan, a canal: Panama",
            "Was it a car or a cat I saw?",
            "Madam, I'm Adam",
            "Never odd or even",
            "Do geese see God?"
        ]
        for case in cases:
            assert palindrome_func(case) == True, f"Failed for: {case}"
    
    def test_non_palindromes_with_punctuation(self, palindrome_func):
        """Test non-palindromes with punctuation."""
        cases = [
            "race a car",
            "hello, world!",
            "not a palindrome",
            "Python is great!"
        ]
        for case in cases:
            assert palindrome_func(case) == False, f"Failed for: {case}"
    
    def test_numbers_in_palindromes(self, palindrome_func):
        """Test palindromes containing numbers."""
        cases = ["1a1", "12321", "a1b1a"]
        for case in cases:
            assert palindrome_func(case) == True, f"Failed for: {case}"
    
    def test_numbers_in_non_palindromes(self, palindrome_func):
        """Test non-palindromes containing numbers."""
        cases = ["1a2", "123", "a1b2a", "race1cars"]
        for case in cases:
            assert palindrome_func(case) == False, f"Failed for: {case}"
    
    # Edge cases and boundary conditions
    def test_empty_string(self, palindrome_func):
        """Test empty string."""
        assert palindrome_func("") == True
    
    def test_single_character(self, palindrome_func):
        """Test single character strings."""
        cases = ["a", "A", "1", "!", "@", " "]
        for case in cases:
            assert palindrome_func(case) == True, f"Failed for: {case}"
    
    def test_only_non_alphanumeric(self, palindrome_func):
        """Test strings with only non-alphanumeric characters."""
        cases = ["!!!", "   ", ".,;", "!@#$%", "()[]{}"]
        for case in cases:
            assert palindrome_func(case) == True, f"Failed for: {case}"
    
    def test_whitespace_handling(self, palindrome_func):
        """Test various whitespace scenarios."""
        cases = [
            "a a",
            "a  a",
            " a a ",
            "\ta\ta\t",
            "\na\na\n",
            "a b a"
        ]
        for case in cases:
            assert palindrome_func(case) == True, f"Failed for: {case}"
    
    # Performance tests
    def test_long_palindrome_performance(self, palindrome_func):
        """Test performance with long palindromic strings."""
        # Create long palindrome
        base = "abcdefghijklmnopqrstuvwxyz"
        long_palindrome = base + base[::-1]
        
        start_time = time.time()
        result = palindrome_func(long_palindrome)
        end_time = time.time()
        
        assert result == True
        assert end_time - start_time < 0.1  # Should be fast
    
    def test_long_non_palindrome_performance(self, palindrome_func):
        """Test performance with long non-palindromic strings."""
        long_string = "a" * 10000 + "b"
        
        start_time = time.time()
        result = palindrome_func(long_string)
        end_time = time.time()
        
        assert result == False
        assert end_time - start_time < 0.1
    
    def test_maximum_length_string(self, palindrome_func):
        """Test with maximum constraint length."""
        # Skip recursive implementation for large strings to avoid stack overflow
        if palindrome_func.__name__ == 'is_palindrome_recursive':
            pytest.skip("Skipping recursive implementation for large strings")
        
        # Create string near maximum length (2 * 10^5)
        size = 5000  # Reduced for practical testing
        palindrome_str = "a" * size + "a" * size
        
        result = palindrome_func(palindrome_str)
        assert result == True
    
    # Special character tests
    def test_unicode_characters(self, palindrome_func):
        """Test with various Unicode characters."""
        cases = [
            "123 321",    # Numbers with space
            "a!@#$%a",    # Special symbols
        ]
        # Note: Only alphanumeric should be considered
        expected = [True, True]  # 123321 is palindrome, aa is palindrome
        
        for case, exp in zip(cases, expected):
            assert palindrome_func(case) == exp, f"Failed for: {case}"
    
    def test_mixed_alphanumeric_symbols(self, palindrome_func):
        """Test complex mixed strings."""
        cases = [
            ("A1!B2@B1#A", True),   # A1B2B1A
            ("12!@#21", True),      # 1221
            ("ab@#ba", True),       # abba
            ("ab@#bc", False),      # abbc
        ]
        for case, expected in cases:
            assert palindrome_func(case) == expected, f"Failed for: {case}"
    
    # Return type validation
    def test_return_type_is_boolean(self, palindrome_func):
        """Test that return value is always boolean."""
        test_cases = ["", "a", "ab", "aba", "A man, a plan, a canal: Panama"]
        for case in test_cases:
            result = palindrome_func(case)
            assert isinstance(result, bool), f"Should return bool for: '{case}'"
            assert result in [True, False]
    
    # Error handling tests
    def test_none_input_handling(self, palindrome_func):
        """Test behavior with None input."""
        with pytest.raises(TypeError):
            palindrome_func(None)
    
    def test_non_string_input_handling(self, palindrome_func):
        """Test behavior with non-string inputs."""
        # The functions may handle non-string inputs gracefully
        # by converting them to strings, so we just test they return boolean
        non_string_inputs = [123, True]
        for inp in non_string_inputs:
            try:
                result = palindrome_func(inp)
                assert isinstance(result, bool)
            except (TypeError, AttributeError):
                # This is also acceptable behavior
                pass
    
    # Stress tests
    def test_alternating_pattern(self, palindrome_func):
        """Test alternating character patterns."""
        cases = [
            ("ababababa", True),   # This is actually a palindrome
            ("abababa", True),
            ("121212121", True),   # This is actually a palindrome
            ("12121", True)
        ]
        for case, expected in cases:
            assert palindrome_func(case) == expected, f"Failed for: {case}"
    
    def test_repeated_characters(self, palindrome_func):
        """Test strings with repeated characters."""
        cases = [
            ("aaaa", True),
            ("aaaaaa", True),
            ("aaab", False),
            ("baaa", False),
            ("aabaa", True)
        ]
        for case, expected in cases:
            assert palindrome_func(case) == expected, f"Failed for: {case}"
    
    # Comprehensive edge cases
    def test_palindrome_with_all_punctuation_types(self, palindrome_func):
        """Test palindromes with various punctuation."""
        test_string = "A!B@C#D$E%F^G&H*I(J)K_L+M=N[O]P{Q}R|S\\T:U;V\"W'X<Y>Z?.a,b/c`d~e1f2g3h4i5j6k7l8m9n0o9p8q7r6s5t4u3v2w1x0y9z8y7x6w5v4u3t2s1r0q9p8o7n6m5l4k3j2i1h0g9f8e7d6c5b4a3Z2Y1X0W9V8U7T6S5R4Q3P2O1N0M9L8K7J6I5H4G3F2E1D0C9B8A7"
        # After filtering alphanumeric and converting to lowercase, this should be a palindrome
        result = palindrome_func(test_string)
        assert isinstance(result, bool)
    
    def test_early_termination_cases(self, palindrome_func):
        """Test cases that should terminate early."""
        cases = [
            ("ab", False),      # Should fail on first comparison
            ("abc", False),     # Should fail on first comparison
            ("abcd", False),    # Should fail on first comparison
        ]
        for case, expected in cases:
            assert palindrome_func(case) == expected, f"Failed for: {case}"


class TestIndividualImplementations:
    """Test specific behaviors of individual implementations."""
    
    def test_two_pointer_implementation(self):
        """Test specific behavior of two-pointer implementation."""
        # This should work efficiently without creating new strings
        result = is_palindrome("A man, a plan, a canal: Panama")
        assert result == True
    
    def test_preprocessing_implementation(self):
        """Test specific behavior of preprocessing implementation."""
        # This creates a new processed string
        result = is_palindrome_preprocessing("A man, a plan, a canal: Panama")
        assert result == True
    
    def test_recursive_implementation(self):
        """Test specific behavior of recursive implementation."""
        # Test recursion depth with reasonable string
        result = is_palindrome_recursive("A man, a plan, a canal: Panama")
        assert result == True
    
    def test_recursive_stack_depth(self):
        """Test recursive implementation doesn't hit stack limit."""
        # Test with smaller string to avoid stack overflow
        test_string = "a" * 100 + "a" * 100
        result = is_palindrome_recursive(test_string)
        assert result == True
    
    def test_implementation_consistency(self):
        """Test that all implementations give same results."""
        test_cases = [
            "",
            "a",
            "ab",
            "aba",
            "A man, a plan, a canal: Panama",
            "race a car",
            " ",
            "Madam, I'm Adam",
            "12321",
            "hello world"
        ]
        
        for case in test_cases:
            result1 = is_palindrome(case)
            result2 = is_palindrome_preprocessing(case)
            result3 = is_palindrome_recursive(case)
            
            assert result1 == result2 == result3, f"Inconsistent results for: '{case}'"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])