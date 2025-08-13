import pytest
import time
from typing import List, Callable

# Import all the functions to test
from leetcode_problems.roman_to_integer import (
    roman_to_int,
    roman_to_int_with_pairs,
    roman_to_int_reverse,
    roman_to_int_sum_and_subtract,
    roman_to_int_state_machine
)


class TestRomanToIntegerBasic:
    """Test basic functionality for all implementations."""
    
    @pytest.fixture
    def all_functions(self):
        """Fixture providing all Roman to integer conversion functions."""
        return [
            roman_to_int,
            roman_to_int_with_pairs,
            roman_to_int_reverse,
            roman_to_int_sum_and_subtract,
            roman_to_int_state_machine
        ]
    
    def test_single_characters(self, all_functions):
        """Test individual Roman numeral characters."""
        test_cases = [
            ("I", 1),
            ("V", 5),
            ("X", 10),
            ("L", 50),
            ("C", 100),
            ("D", 500),
            ("M", 1000)
        ]
        
        for func in all_functions:
            for roman, expected in test_cases:
                result = func(roman)
                assert result == expected, f"{func.__name__} failed for '{roman}': got {result}, expected {expected}"
    
    def test_simple_additions(self, all_functions):
        """Test simple additive Roman numerals."""
        test_cases = [
            ("II", 2),
            ("III", 3),
            ("VI", 6),
            ("VII", 7),
            ("VIII", 8),
            ("XI", 11),
            ("XII", 12),
            ("XIII", 13),
            ("XV", 15),
            ("XVI", 16),
            ("XX", 20),
            ("XXX", 30),
            ("LX", 60),
            ("LXX", 70),
            ("CX", 110),
            ("CC", 200),
            ("DC", 600),
            ("MM", 2000)
        ]
        
        for func in all_functions:
            for roman, expected in test_cases:
                result = func(roman)
                assert result == expected, f"{func.__name__} failed for '{roman}': got {result}, expected {expected}"
    
    def test_subtraction_cases(self, all_functions):
        """Test all subtraction cases in Roman numerals."""
        test_cases = [
            ("IV", 4),     # I before V
            ("IX", 9),     # I before X
            ("XL", 40),    # X before L
            ("XC", 90),    # X before C
            ("CD", 400),   # C before D
            ("CM", 900)    # C before M
        ]
        
        for func in all_functions:
            for roman, expected in test_cases:
                result = func(roman)
                assert result == expected, f"{func.__name__} failed for '{roman}': got {result}, expected {expected}"


class TestRomanToIntegerExamples:
    """Test the specific examples from the problem description."""
    
    @pytest.fixture
    def all_functions(self):
        return [
            roman_to_int,
            roman_to_int_with_pairs,
            roman_to_int_reverse,
            roman_to_int_sum_and_subtract,
            roman_to_int_state_machine
        ]
    
    def test_example_1(self, all_functions):
        """Test Example 1: III = 3."""
        for func in all_functions:
            assert func("III") == 3
    
    def test_example_2(self, all_functions):
        """Test Example 2: LVIII = 58."""
        for func in all_functions:
            assert func("LVIII") == 58
    
    def test_example_3(self, all_functions):
        """Test Example 3: MCMXC = 1990."""
        for func in all_functions:
            assert func("MCMXC") == 1990
    
    def test_additional_complex_examples(self, all_functions):
        """Test additional complex examples."""
        test_cases = [
            ("MCDXLIV", 1444),  # 1000 + 400 + 40 + 4
            ("MCMLIV", 1954),   # 1000 + 900 + 50 + 4
            ("MCMXCIX", 1999),  # 1000 + 900 + 90 + 9
            ("MMCDXLIV", 2444), # 2000 + 400 + 40 + 4
            ("MMMCMXCIX", 3999) # 3000 + 900 + 90 + 9 (maximum value)
        ]
        
        for func in all_functions:
            for roman, expected in test_cases:
                result = func(roman)
                assert result == expected, f"{func.__name__} failed for '{roman}': got {result}, expected {expected}"


class TestRomanToIntegerEdgeCases:
    """Test edge cases and boundary conditions."""
    
    @pytest.fixture
    def all_functions(self):
        return [
            roman_to_int,
            roman_to_int_with_pairs,
            roman_to_int_reverse,
            roman_to_int_sum_and_subtract,
            roman_to_int_state_machine
        ]
    
    def test_minimum_value(self, all_functions):
        """Test minimum possible value: I = 1."""
        for func in all_functions:
            assert func("I") == 1
    
    def test_maximum_value(self, all_functions):
        """Test maximum possible value: MMMCMXCIX = 3999."""
        for func in all_functions:
            assert func("MMMCMXCIX") == 3999
    
    def test_all_subtraction_combinations(self, all_functions):
        """Test all possible subtraction combinations."""
        test_cases = [
            ("IV", 4),
            ("IX", 9),
            ("XIV", 14),  # 10 + 4
            ("XIX", 19),  # 10 + 9
            ("XL", 40),
            ("XC", 90),
            ("XLV", 45),  # 40 + 5
            ("XCV", 95),  # 90 + 5
            ("CD", 400),
            ("CM", 900),
            ("CDL", 450),  # 400 + 50
            ("CML", 950),  # 900 + 50
        ]
        
        for func in all_functions:
            for roman, expected in test_cases:
                result = func(roman)
                assert result == expected, f"{func.__name__} failed for '{roman}': got {result}, expected {expected}"
    
    def test_multiple_subtractions_in_sequence(self, all_functions):
        """Test multiple subtraction cases in the same numeral."""
        test_cases = [
            ("XLIV", 44),      # 40 + 4
            ("XCIV", 94),      # 90 + 4
            ("CDIV", 404),     # 400 + 4
            ("CMIV", 904),     # 900 + 4
            ("CDXL", 440),     # 400 + 40
            ("CMXL", 940),     # 900 + 40
            ("CDXC", 490),     # 400 + 90
            ("CMXC", 990),     # 900 + 90
            ("CDXLIV", 444),   # 400 + 40 + 4
            ("CMXCIV", 994),   # 900 + 90 + 4
            ("CMXCIX", 999),   # 900 + 90 + 9
        ]
        
        for func in all_functions:
            for roman, expected in test_cases:
                result = func(roman)
                assert result == expected, f"{func.__name__} failed for '{roman}': got {result}, expected {expected}"
    
    def test_long_repetitive_patterns(self, all_functions):
        """Test long repetitive patterns."""
        test_cases = [
            ("III", 3),
            ("XXX", 30),
            ("CCC", 300),
            ("MMM", 3000),
            ("XXXIII", 33),     # 30 + 3
            ("CCCIII", 303),    # 300 + 3
            ("MMMIII", 3003),   # 3000 + 3
            ("MMMDCCCXC", 3890), # 3000 + 500 + 300 + 90
        ]
        
        for func in all_functions:
            for roman, expected in test_cases:
                result = func(roman)
                assert result == expected, f"{func.__name__} failed for '{roman}': got {result}, expected {expected}"
    
    def test_single_character_edge_cases(self, all_functions):
        """Test each individual Roman character in isolation."""
        single_chars = [
            ("I", 1), ("V", 5), ("X", 10), ("L", 50),
            ("C", 100), ("D", 500), ("M", 1000)
        ]
        
        for func in all_functions:
            for roman, expected in single_chars:
                result = func(roman)
                assert result == expected, f"{func.__name__} failed for single char '{roman}'"


class TestRomanToIntegerComprehensive:
    """Comprehensive test cases covering various number ranges."""
    
    @pytest.fixture
    def all_functions(self):
        return [
            roman_to_int,
            roman_to_int_with_pairs,
            roman_to_int_reverse,
            roman_to_int_sum_and_subtract,
            roman_to_int_state_machine
        ]
    
    def test_numbers_1_to_20(self, all_functions):
        """Test numbers 1-20 to cover basic patterns."""
        test_cases = [
            ("I", 1), ("II", 2), ("III", 3), ("IV", 4), ("V", 5),
            ("VI", 6), ("VII", 7), ("VIII", 8), ("IX", 9), ("X", 10),
            ("XI", 11), ("XII", 12), ("XIII", 13), ("XIV", 14), ("XV", 15),
            ("XVI", 16), ("XVII", 17), ("XVIII", 18), ("XIX", 19), ("XX", 20)
        ]
        
        for func in all_functions:
            for roman, expected in test_cases:
                result = func(roman)
                assert result == expected, f"{func.__name__} failed for {expected}: got {result}"
    
    def test_decade_numbers(self, all_functions):
        """Test key decade numbers."""
        test_cases = [
            ("X", 10), ("XX", 20), ("XXX", 30), ("XL", 40), ("L", 50),
            ("LX", 60), ("LXX", 70), ("LXXX", 80), ("XC", 90), ("C", 100)
        ]
        
        for func in all_functions:
            for roman, expected in test_cases:
                result = func(roman)
                assert result == expected, f"{func.__name__} failed for {expected}"
    
    def test_century_numbers(self, all_functions):
        """Test key century numbers."""
        test_cases = [
            ("C", 100), ("CC", 200), ("CCC", 300), ("CD", 400), ("D", 500),
            ("DC", 600), ("DCC", 700), ("DCCC", 800), ("CM", 900), ("M", 1000)
        ]
        
        for func in all_functions:
            for roman, expected in test_cases:
                result = func(roman)
                assert result == expected, f"{func.__name__} failed for {expected}"
    
    def test_millennium_numbers(self, all_functions):
        """Test key millennium numbers."""
        test_cases = [
            ("M", 1000), ("MM", 2000), ("MMM", 3000),
            ("MI", 1001), ("MV", 1005), ("MX", 1010),
            ("ML", 1050), ("MC", 1100), ("MD", 1500),
            ("MMI", 2001), ("MMMI", 3001)
        ]
        
        for func in all_functions:
            for roman, expected in test_cases:
                result = func(roman)
                assert result == expected, f"{func.__name__} failed for {expected}"
    
    def test_complex_mixed_numbers(self, all_functions):
        """Test complex numbers with multiple components."""
        test_cases = [
            ("MCDXLIV", 1444),    # 1000 + 400 + 40 + 4
            ("MDCLXVI", 1666),    # 1000 + 500 + 100 + 50 + 10 + 5 + 1
            ("MCMLIV", 1954),     # 1000 + 900 + 50 + 4
            ("MCMXC", 1990),      # 1000 + 900 + 90
            ("MMCMXCIX", 2999),   # 2000 + 900 + 90 + 9
            ("MMMCDXLIV", 3444),  # 3000 + 400 + 40 + 4
            ("MMMDCCCLXXXVIII", 3888), # 3000 + 800 + 80 + 8
        ]
        
        for func in all_functions:
            for roman, expected in test_cases:
                result = func(roman)
                assert result == expected, f"{func.__name__} failed for '{roman}': got {result}, expected {expected}"


class TestRomanToIntegerValidation:
    """Test input validation and error handling aspects."""
    
    @pytest.fixture
    def all_functions(self):
        return [
            roman_to_int,
            roman_to_int_with_pairs,
            roman_to_int_reverse,
            roman_to_int_sum_and_subtract,
            roman_to_int_state_machine
        ]
    
    def test_minimum_length_constraint(self, all_functions):
        """Test minimum length constraint (1 <= s.length)."""
        # The smallest valid Roman numeral
        for func in all_functions:
            assert func("I") == 1
    
    def test_maximum_length_constraint(self, all_functions):
        """Test maximum length constraint (s.length <= 15)."""
        # Create a 15-character Roman numeral
        long_roman = "MMMDCCCLXXXVIII"  # 3888, exactly 15 characters
        assert len(long_roman) == 15
        
        for func in all_functions:
            result = func(long_roman)
            assert result == 3888
    
    def test_valid_character_set(self, all_functions):
        """Test that only valid Roman characters are used."""
        valid_chars = set("IVXLCDM")
        test_cases = [
            "I", "V", "X", "L", "C", "D", "M",
            "IV", "IX", "XL", "XC", "CD", "CM",
            "MCMXC", "LVIII", "MMMCMXCIX"
        ]
        
        for roman in test_cases:
            # Verify all characters are valid
            assert all(char in valid_chars for char in roman)
            
            # Test that all functions can process these valid inputs
            for func in all_functions:
                result = func(roman)
                assert isinstance(result, int)
                assert result >= 1
    
    def test_range_constraint_1_to_3999(self, all_functions):
        """Test that results are in valid range [1, 3999]."""
        test_cases = [
            ("I", 1),           # Minimum
            ("MMMCMXCIX", 3999) # Maximum
        ]
        
        for func in all_functions:
            for roman, expected in test_cases:
                result = func(roman)
                assert 1 <= result <= 3999
                assert result == expected


class TestRomanToIntegerPerformance:
    """Test performance characteristics of all implementations."""
    
    @pytest.fixture
    def all_functions(self):
        return [
            roman_to_int,
            roman_to_int_with_pairs,
            roman_to_int_reverse,
            roman_to_int_sum_and_subtract,
            roman_to_int_state_machine
        ]
    
    def test_performance_single_operations(self, all_functions):
        """Test performance of single operations."""
        test_case = "MMMCMXCIX"  # Complex case: 3999
        
        for func in all_functions:
            start_time = time.time()
            result = func(test_case)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 0.001  # Should be very fast
            assert result == 3999
    
    def test_performance_multiple_operations(self, all_functions):
        """Test performance with multiple repeated operations."""
        test_cases = [
            "I", "IV", "V", "IX", "X", "XL", "L", "XC", "C", "CD", "D", "CM", "M",
            "MCMXC", "LVIII", "MCDXLIV", "MCMLIV", "MMMCMXCIX"
        ]
        
        for func in all_functions:
            start_time = time.time()
            
            # Run each test case 100 times
            for _ in range(100):
                for test_case in test_cases:
                    func(test_case)
            
            end_time = time.time()
            execution_time = end_time - start_time
            
            # Should handle 1800 operations quickly
            assert execution_time < 1.0, f"{func.__name__} took too long: {execution_time}s"
    
    def test_performance_long_strings(self, all_functions):
        """Test performance with maximum length strings."""
        long_cases = [
            "MMMDCCCLXXXVIII",  # 15 chars
            "MMMCMXCIX",        # 9 chars, complex
            "MMMDCCCXC",        # 9 chars
        ]
        
        for func in all_functions:
            for test_case in long_cases:
                start_time = time.time()
                result = func(test_case)
                end_time = time.time()
                
                execution_time = end_time - start_time
                assert execution_time < 0.001  # Should be very fast even for long strings
                assert isinstance(result, int)


class TestRomanToIntegerAlgorithmEquivalence:
    """Test that all algorithms produce equivalent results."""
    
    def test_algorithm_equivalence_comprehensive(self):
        """Test that all implementations produce identical results."""
        all_functions = [
            roman_to_int,
            roman_to_int_with_pairs,
            roman_to_int_reverse,
            roman_to_int_sum_and_subtract,
            roman_to_int_state_machine
        ]
        
        # Comprehensive test cases
        test_cases = [
            "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
            "XI", "XIV", "XV", "XIX", "XX", "XL", "L", "LX", "XC", "C",
            "CD", "D", "CM", "M", "MI", "MV", "MX", "ML", "MC", "MD",
            "MCMXC", "LVIII", "MCDXLIV", "MCMLIV", "MCMXCIX", "MMMCMXCIX",
            "MMMDCCCLXXXVIII", "XLIV", "CDXL", "CMXC", "CDXLIV", "CMXCIV"
        ]
        
        for test_case in test_cases:
            results = [func(test_case) for func in all_functions]
            
            # All results should be identical
            assert all(result == results[0] for result in results), \
                f"Algorithms disagree on '{test_case}': {dict(zip([f.__name__ for f in all_functions], results))}"
    
    def test_function_specific_edge_cases(self):
        """Test edge cases that might affect specific implementations."""
        functions_to_test = [
            roman_to_int,
            roman_to_int_with_pairs,
            roman_to_int_reverse,
            roman_to_int_sum_and_subtract,
            roman_to_int_state_machine
        ]
        
        # Edge cases that might cause issues for specific algorithms
        edge_cases = [
            ("IV", 4),      # Basic subtraction
            ("IX", 9),      # Basic subtraction
            ("XLIV", 44),   # Multiple subtractions
            ("MCMXC", 1990), # Complex with multiple subtractions
            ("MMMCMXCIX", 3999), # Maximum value with all subtraction types
            ("I", 1),       # Minimum value
            ("M", 1000),    # Single large value
        ]
        
        for roman, expected in edge_cases:
            for func in functions_to_test:
                result = func(roman)
                assert result == expected, \
                    f"{func.__name__} failed for '{roman}': got {result}, expected {expected}"


class TestRomanToIntegerSpecificAlgorithms:
    """Test specific behaviors of individual algorithms."""
    
    def test_main_algorithm_correctness(self):
        """Test the main roman_to_int algorithm specifically."""
        # This tests the left-to-right scanning approach
        test_cases = [
            ("IV", 4),      # Should detect I < V and subtract
            ("VI", 6),      # Should detect V > I and add both
            ("XLIV", 44),   # Should handle X < L and I < V
        ]
        
        for roman, expected in test_cases:
            result = roman_to_int(roman)
            assert result == expected
    
    def test_pairs_algorithm_correctness(self):
        """Test the with_pairs algorithm specifically."""
        # This tests explicit pair mapping
        test_cases = [
            ("IV", 4), ("IX", 9), ("XL", 40),
            ("XC", 90), ("CD", 400), ("CM", 900)
        ]
        
        for roman, expected in test_cases:
            result = roman_to_int_with_pairs(roman)
            assert result == expected
    
    def test_reverse_algorithm_correctness(self):
        """Test the reverse algorithm specifically."""
        # This tests right-to-left processing
        test_cases = [
            ("IV", 4),      # V processed first, then I subtracted
            ("MCMXC", 1990), # Complex right-to-left processing
        ]
        
        for roman, expected in test_cases:
            result = roman_to_int_reverse(roman)
            assert result == expected
    
    def test_sum_subtract_algorithm_correctness(self):
        """Test the sum and subtract algorithm specifically."""
        # This tests mathematical approach
        test_cases = [
            ("IV", 4),      # Sum=6, subtract 2*1=2, result=4
            ("MCMXC", 1990), # Complex mathematical correction
        ]
        
        for roman, expected in test_cases:
            result = roman_to_int_sum_and_subtract(roman)
            assert result == expected
    
    def test_state_machine_algorithm_correctness(self):
        """Test the state machine algorithm specifically."""
        # This tests state-based processing
        test_cases = [
            ("IV", 4),      # State transition from I to V
            ("XLIV", 44),   # Multiple state transitions
        ]
        
        for roman, expected in test_cases:
            result = roman_to_int_state_machine(roman)
            assert result == expected


class TestRomanToIntegerRobustness:
    """Test robustness and reliability of implementations."""
    
    @pytest.fixture
    def all_functions(self):
        return [
            roman_to_int,
            roman_to_int_with_pairs,
            roman_to_int_reverse,
            roman_to_int_sum_and_subtract,
            roman_to_int_state_machine
        ]
    
    def test_consistency_across_similar_patterns(self, all_functions):
        """Test consistency across similar Roman numeral patterns."""
        pattern_groups = [
            # Similar additive patterns
            (["II", "III"], [2, 3]),
            (["XX", "XXX"], [20, 30]),
            (["CC", "CCC"], [200, 300]),
            (["MM", "MMM"], [2000, 3000]),
            
            # Similar subtraction patterns
            (["IV", "IX"], [4, 9]),
            (["XL", "XC"], [40, 90]),
            (["CD", "CM"], [400, 900]),
        ]
        
        for func in all_functions:
            for patterns, expected_results in pattern_groups:
                results = [func(pattern) for pattern in patterns]
                assert results == expected_results, \
                    f"{func.__name__} inconsistent for patterns {patterns}"
    
    def test_boundary_behavior(self, all_functions):
        """Test behavior at constraint boundaries."""
        boundary_cases = [
            ("I", 1),           # Minimum value
            ("MMMCMXCIX", 3999) # Maximum value
        ]
        
        for func in all_functions:
            for roman, expected in boundary_cases:
                result = func(roman)
                assert result == expected
                assert 1 <= result <= 3999
    
    def test_deterministic_behavior(self, all_functions):
        """Test that functions are deterministic (same input = same output)."""
        test_cases = ["MCMXC", "LVIII", "MCDXLIV"]
        
        for func in all_functions:
            for test_case in test_cases:
                # Run the same test multiple times
                results = [func(test_case) for _ in range(5)]
                
                # All results should be identical
                assert all(result == results[0] for result in results), \
                    f"{func.__name__} not deterministic for '{test_case}'"


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
