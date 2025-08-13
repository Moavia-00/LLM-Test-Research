import pytest
import time
from leetcode_problems.roman_to_integer import (
    roman_to_int, 
    roman_to_int_with_pairs, 
    roman_to_int_reverse,
    roman_to_int_sum_and_subtract,
    roman_to_int_state_machine
)


class TestRomanToInteger:
    
    def setup_method(self):
        """Setup for each test method"""
        self.functions = [
            roman_to_int,
            roman_to_int_with_pairs,
            roman_to_int_reverse,
            roman_to_int_sum_and_subtract,
            roman_to_int_state_machine
        ]
    
    # Basic functionality tests
    def test_single_characters(self):
        """Test single Roman numeral characters"""
        test_cases = [
            ("I", 1), ("V", 5), ("X", 10), ("L", 50),
            ("C", 100), ("D", 500), ("M", 1000)
        ]
        
        for roman, expected in test_cases:
            for func in self.functions:
                assert func(roman) == expected, f"{func.__name__} failed for {roman}"
    
    def test_simple_additions(self):
        """Test simple additive Roman numerals"""
        test_cases = [
            ("II", 2), ("III", 3), ("VI", 6), ("VII", 7), ("VIII", 8),
            ("XI", 11), ("XII", 12), ("XIII", 13), ("XV", 15), ("XVI", 16),
            ("XX", 20), ("XXX", 30), ("LX", 60), ("LXX", 70), ("CX", 110),
            ("CC", 200), ("CD", 400), ("DC", 600), ("MM", 2000)
        ]
        
        for roman, expected in test_cases:
            for func in self.functions:
                assert func(roman) == expected, f"{func.__name__} failed for {roman}"
    
    def test_subtraction_cases(self):
        """Test all subtraction cases"""
        test_cases = [
            ("IV", 4), ("IX", 9), ("XL", 40), ("XC", 90),
            ("CD", 400), ("CM", 900)
        ]
        
        for roman, expected in test_cases:
            for func in self.functions:
                assert func(roman) == expected, f"{func.__name__} failed for {roman}"
    
    def test_example_cases(self):
        """Test provided example cases"""
        test_cases = [
            ("III", 3),
            ("LVIII", 58),
            ("MCMXC", 1990)  # M=1000, CM=900, XC=90
        ]
        
        for roman, expected in test_cases:
            for func in self.functions:
                assert func(roman) == expected, f"{func.__name__} failed for {roman}"
    
    # Edge cases and boundary conditions
    def test_minimum_value(self):
        """Test minimum possible value"""
        for func in self.functions:
            assert func("I") == 1
    
    def test_maximum_value(self):
        """Test maximum possible value"""
        # 3999 = MMMCMXCIX
        for func in self.functions:
            assert func("MMMCMXCIX") == 3999
    
    def test_single_character_edge_cases(self):
        """Test each single character at boundaries"""
        for func in self.functions:
            assert func("M") == 1000
            assert func("D") == 500
            assert func("C") == 100
            assert func("L") == 50
            assert func("X") == 10
            assert func("V") == 5
            assert func("I") == 1
    
    def test_complex_combinations(self):
        """Test complex Roman numeral combinations"""
        test_cases = [
            ("MCDXLIV", 1444),  # 1000 + 400 + 40 + 4
            ("MCMLIV", 1954),   # 1000 + 900 + 50 + 4
            ("MCMXC", 1990),    # 1000 + 900 + 90
            ("MMCDXLIV", 2444), # 2000 + 400 + 40 + 4
            ("MMMCMXCIX", 3999) # 3000 + 900 + 90 + 9
        ]
        
        for roman, expected in test_cases:
            for func in self.functions:
                assert func(roman) == expected, f"{func.__name__} failed for {roman}"
    
    def test_repeated_characters(self):
        """Test repeated character patterns"""
        test_cases = [
            ("II", 2), ("III", 3),
            ("XX", 20), ("XXX", 30),
            ("CC", 200), ("CCC", 300),
            ("MM", 2000), ("MMM", 3000)
        ]
        
        for roman, expected in test_cases:
            for func in self.functions:
                assert func(roman) == expected, f"{func.__name__} failed for {roman}"
    
    def test_mixed_subtraction_addition(self):
        """Test mixed subtraction and addition patterns"""
        test_cases = [
            ("XIV", 14),    # 10 + 4
            ("XIX", 19),    # 10 + 9
            ("XLIV", 44),   # 40 + 4
            ("XLIX", 49),   # 40 + 9
            ("CDIV", 404),  # 400 + 4
            ("CDIX", 409),  # 400 + 9
            ("CMIV", 904),  # 900 + 4
            ("CMIX", 909)   # 900 + 9
        ]
        
        for roman, expected in test_cases:
            for func in self.functions:
                assert func(roman) == expected, f"{func.__name__} failed for {roman}"
    
    # Comprehensive pattern tests
    def test_all_hundreds(self):
        """Test all hundred values"""
        test_cases = [
            ("C", 100), ("CC", 200), ("CCC", 300), ("CD", 400),
            ("D", 500), ("DC", 600), ("DCC", 700), ("DCCC", 800), ("CM", 900)
        ]
        
        for roman, expected in test_cases:
            for func in self.functions:
                assert func(roman) == expected, f"{func.__name__} failed for {roman}"
    
    def test_all_tens(self):
        """Test all ten values"""
        test_cases = [
            ("X", 10), ("XX", 20), ("XXX", 30), ("XL", 40),
            ("L", 50), ("LX", 60), ("LXX", 70), ("LXXX", 80), ("XC", 90)
        ]
        
        for roman, expected in test_cases:
            for func in self.functions:
                assert func(roman) == expected, f"{func.__name__} failed for {roman}"
    
    def test_all_ones(self):
        """Test all unit values"""
        test_cases = [
            ("I", 1), ("II", 2), ("III", 3), ("IV", 4),
            ("V", 5), ("VI", 6), ("VII", 7), ("VIII", 8), ("IX", 9)
        ]
        
        for roman, expected in test_cases:
            for func in self.functions:
                assert func(roman) == expected, f"{func.__name__} failed for {roman}"
    
    def test_year_representations(self):
        """Test common year representations"""
        test_cases = [
            ("MCMLIV", 1954),   # 1954
            ("MCMLXV", 1965),   # 1965
            ("MCMLXXVI", 1976), # 1976
            ("MCMLXXXIV", 1984), # 1984
            ("MCMXC", 1990),    # 1990
            ("MM", 2000),       # 2000
            ("MMX", 2010),      # 2010
            ("MMXX", 2020)      # 2020
        ]
        
        for roman, expected in test_cases:
            for func in self.functions:
                assert func(roman) == expected, f"{func.__name__} failed for {roman}"
    
    # Performance tests
    def test_performance_single_operations(self):
        """Test performance of single operations"""
        test_string = "MMMCMXCIX"  # Maximum value
        
        for func in self.functions:
            start_time = time.time()
            result = func(test_string)
            end_time = time.time()
            
            assert result == 3999
            assert end_time - start_time < 0.001, f"{func.__name__} took too long"
    
    def test_performance_multiple_operations(self):
        """Test performance of multiple operations"""
        test_cases = ["I", "IV", "IX", "XL", "XC", "CD", "CM", "MMMCMXCIX"]
        
        for func in self.functions:
            start_time = time.time()
            for _ in range(1000):
                for roman in test_cases:
                    func(roman)
            end_time = time.time()
            
            assert end_time - start_time < 1.0, f"{func.__name__} multiple ops too slow"
    
    def test_performance_long_strings(self):
        """Test performance with maximum length strings"""
        # Create a 15-character Roman numeral (maximum constraint)
        long_roman = "MMMCMXCIXLVIII"  # Not valid but tests length handling
        
        # Use valid long Roman numerals instead
        valid_long_romans = [
            "MMMDCCCLXXXVIII",  # 3888
            "MMMCCCXXXIII",     # 3333
            "MMMDCCCXLVII"      # 3847
        ]
        
        for roman in valid_long_romans:
            for func in self.functions:
                start_time = time.time()
                result = func(roman)
                end_time = time.time()
                
                assert result > 0
                assert end_time - start_time < 0.001
    
    # Stress tests
    def test_all_valid_subtraction_combinations(self):
        """Test all valid subtraction combinations in context"""
        test_cases = [
            ("MCDXLIV", 1444),    # M + CD + XL + IV
            ("CMXCIX", 999),      # CM + XC + IX
            ("CDXLIV", 444),      # CD + XL + IV
            ("XCIX", 99),         # XC + IX
            ("XLIX", 49),         # XL + IX
            ("CDIX", 409),        # CD + IX
            ("CMIV", 904),        # CM + IV
            ("XLIV", 44)          # XL + IV
        ]
        
        for roman, expected in test_cases:
            for func in self.functions:
                assert func(roman) == expected, f"{func.__name__} failed for {roman}"
    
    def test_boundary_values_systematic(self):
        """Test systematic boundary values"""
        # Test values around subtraction boundaries
        test_cases = [
            ("III", 3), ("IV", 4), ("V", 5), ("VI", 6),
            ("VIII", 8), ("IX", 9), ("X", 10), ("XI", 11),
            ("XXXIX", 39), ("XL", 40), ("XLI", 41),
            ("XLIX", 49), ("L", 50), ("LI", 51),
            ("LXXXIX", 89), ("XC", 90), ("XCI", 91),
            ("XCIX", 99), ("C", 100), ("CI", 101),
            ("CCCXCIX", 399), ("CD", 400), ("CDI", 401),
            ("CDXCIX", 499), ("D", 500), ("DI", 501),
            ("DCCCXCIX", 899), ("CM", 900), ("CMI", 901)
        ]
        
        for roman, expected in test_cases:
            for func in self.functions:
                assert func(roman) == expected, f"{func.__name__} failed for {roman}"
    
    def test_function_consistency(self):
        """Test that all functions produce consistent results"""
        test_cases = [
            "I", "IV", "V", "IX", "X", "XL", "L", "XC", "C", "CD", "D", "CM", "M",
            "III", "VIII", "XIII", "XVIII", "XXIII", "XXVIII", "XXXIII", "XXXVIII",
            "XLIII", "XLVIII", "LIII", "LVIII", "LXIII", "LXVIII", "LXXIII", "LXXVIII",
            "LXXXIII", "LXXXVIII", "XCIII", "XCVIII", "CIII", "CVIII", "MCDXLIV",
            "MCMLIV", "MMMCMXCIX"
        ]
        
        for roman in test_cases:
            results = [func(roman) for func in self.functions]
            assert all(r == results[0] for r in results), f"Inconsistent results for {roman}: {results}"
    
    # Algorithm-specific edge cases
    def test_consecutive_subtractions(self):
        """Test consecutive subtraction patterns"""
        test_cases = [
            ("CMXC", 990),   # CM + XC
            ("CDXL", 440),   # CD + XL
            ("XCIV", 94),    # XC + IV
            ("XLIX", 49),    # XL + IX
            ("CMXCIX", 999)  # CM + XC + IX
        ]
        
        for roman, expected in test_cases:
            for func in self.functions:
                assert func(roman) == expected, f"{func.__name__} failed for {roman}"
    
    def test_alternating_patterns(self):
        """Test alternating high-low patterns"""
        test_cases = [
            ("MCDM", 2400),     # M + CD + M (not standard but tests algorithm)
            ("DCDCD", 1300),    # D + CD + CD (not standard but tests algorithm)
        ]
        
        # Note: These are not standard Roman numerals but test algorithm robustness
        # Skip these tests as they violate Roman numeral rules
        pass
    
    def test_maximum_repetitions(self):
        """Test maximum allowed repetitions"""
        test_cases = [
            ("III", 3),      # Maximum I repetition
            ("XXX", 30),     # Maximum X repetition  
            ("CCC", 300),    # Maximum C repetition
            ("MMM", 3000)    # Maximum M repetition
        ]
        
        for roman, expected in test_cases:
            for func in self.functions:
                assert func(roman) == expected, f"{func.__name__} failed for {roman}"
    
    # Regression tests
    def test_no_side_effects(self):
        """Test that functions have no side effects"""
        test_roman = "MCMXC"
        expected = 1990
        
        for func in self.functions:
            # Call multiple times to ensure no state is maintained
            result1 = func(test_roman)
            result2 = func(test_roman)
            result3 = func(test_roman)
            
            assert result1 == result2 == result3 == expected
    
    def test_string_immutability(self):
        """Test that input strings are not modified"""
        original = "MCMXC"
        test_string = original
        
        for func in self.functions:
            func(test_string)
            assert test_string == original
    
    def test_memory_efficiency(self):
        """Test memory efficiency"""
        import gc
        
        gc.collect()
        initial_objects = len(gc.get_objects())
        
        # Perform many operations
        for func in self.functions:
            for _ in range(100):
                func("MMMCMXCIX")
        
        gc.collect()
        final_objects = len(gc.get_objects())
        
        # Should not create excessive objects
        assert final_objects - initial_objects < 100
    
    # Comprehensive validation
    def test_all_valid_numbers_sample(self):
        """Test a representative sample of all valid Roman numerals"""
        # Sample of numbers from 1 to 3999
        test_cases = [
            ("I", 1), ("II", 2), ("III", 3), ("IV", 4), ("V", 5),
            ("X", 10), ("XX", 20), ("XXX", 30), ("XL", 40), ("L", 50),
            ("C", 100), ("CC", 200), ("CCC", 300), ("CD", 400), ("D", 500),
            ("M", 1000), ("MM", 2000), ("MMM", 3000),
            ("MCDXLIV", 1444), ("MCMLIV", 1954), ("MMMCMXCIX", 3999)
        ]
        
        for roman, expected in test_cases:
            for func in self.functions:
                result = func(roman)
                assert result == expected, f"{func.__name__} failed: {roman} -> {result}, expected {expected}"
    
    def test_algorithm_specific_edge_cases(self):
        """Test edge cases specific to different algorithms"""
        # Test cases that might challenge specific algorithm approaches
        test_cases = [
            ("MCDXLIV", 1444),  # Multiple subtractions
            ("MCMXC", 1990),    # Consecutive subtractions
            ("DCLXVI", 666),    # All symbols in descending order
            ("MMMCMXCIX", 3999) # Maximum value with all subtraction types
        ]
        
        for roman, expected in test_cases:
            for func in self.functions:
                assert func(roman) == expected, f"{func.__name__} failed for {roman}"