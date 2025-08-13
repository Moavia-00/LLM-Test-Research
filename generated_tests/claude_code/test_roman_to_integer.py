"""
Comprehensive pytest unit tests for Roman to Integer problem.

This module tests five different implementations of Roman numeral to integer conversion:
1. roman_to_int - Single-pass left-to-right approach
2. roman_to_int_with_pairs - Explicit subtraction pair mapping
3. roman_to_int_reverse - Right-to-left processing
4. roman_to_int_sum_and_subtract - Mathematical sum-then-correct approach
5. roman_to_int_state_machine - State machine approach
"""

import pytest
import time
from typing import List, Callable
from leetcode_problems.roman_to_integer import (
    roman_to_int,
    roman_to_int_with_pairs,
    roman_to_int_reverse,
    roman_to_int_sum_and_subtract,
    roman_to_int_state_machine
)


class TestHelperFunctions:
    """Test helper functions and utilities."""
    
    @staticmethod
    def get_all_implementations() -> List[Callable[[str], int]]:
        """Get all Roman to integer implementations for cross-testing."""
        return [
            roman_to_int,
            roman_to_int_with_pairs,
            roman_to_int_reverse,
            roman_to_int_sum_and_subtract,
            roman_to_int_state_machine
        ]
    
    @staticmethod
    def get_implementation_names() -> List[str]:
        """Get descriptive names for all implementations."""
        return [
            "single_pass",
            "with_pairs",
            "reverse",
            "sum_and_subtract",
            "state_machine"
        ]
    
    def test_implementations_list_completeness(self):
        """Test that we have the expected number of implementations."""
        implementations = self.get_all_implementations()
        names = self.get_implementation_names()
        
        assert len(implementations) == 5
        assert len(names) == 5
        assert len(implementations) == len(names)


class TestBasicRomanNumerals:
    """Test basic Roman numeral conversions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_single_characters(self):
        """Test conversion of single Roman characters."""
        test_cases = [
            ("I", 1),
            ("V", 5),
            ("X", 10),
            ("L", 50),
            ("C", 100),
            ("D", 500),
            ("M", 1000)
        ]
        
        for roman, expected in test_cases:
            for impl in self.helper.get_all_implementations():
                result = impl(roman)
                assert result == expected, f"Failed for {roman} with {impl.__name__}"
    
    def test_repeated_characters(self):
        """Test conversion with repeated characters."""
        test_cases = [
            ("II", 2),
            ("III", 3),
            ("XX", 20),
            ("XXX", 30),
            ("CC", 200),
            ("CCC", 300),
            ("MM", 2000),
            ("MMM", 3000)
        ]
        
        for roman, expected in test_cases:
            for impl in self.helper.get_all_implementations():
                result = impl(roman)
                assert result == expected, f"Failed for {roman} with {impl.__name__}"
    
    def test_simple_additions(self):
        """Test simple additive combinations."""
        test_cases = [
            ("VI", 6),
            ("VII", 7),
            ("VIII", 8),
            ("XI", 11),
            ("XII", 12),
            ("XIII", 13),
            ("XV", 15),
            ("XVI", 16),
            ("LI", 51),
            ("LV", 55),
            ("LX", 60),
            ("CI", 101),
            ("CV", 105),
            ("CX", 110),
            ("CL", 150),
            ("CD", 400),  # This is actually subtraction, but testing here
            ("DI", 501),
            ("DV", 505),
            ("DX", 510),
            ("DL", 550),
            ("DC", 600),
            ("MI", 1001),
            ("MV", 1005),
            ("MX", 1010),
            ("ML", 1050),
            ("MC", 1100),
            ("MD", 1500)
        ]
        
        for roman, expected in test_cases:
            for impl in self.helper.get_all_implementations():
                result = impl(roman)
                assert result == expected, f"Failed for {roman} with {impl.__name__}"


class TestSubtractionCases:
    """Test all subtraction cases in Roman numerals."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_basic_subtraction_pairs(self):
        """Test the six basic subtraction cases."""
        test_cases = [
            ("IV", 4),   # I before V
            ("IX", 9),   # I before X
            ("XL", 40),  # X before L
            ("XC", 90),  # X before C
            ("CD", 400), # C before D
            ("CM", 900)  # C before M
        ]
        
        for roman, expected in test_cases:
            for impl in self.helper.get_all_implementations():
                result = impl(roman)
                assert result == expected, f"Failed for {roman} with {impl.__name__}"
    
    def test_subtraction_in_larger_numbers(self):
        """Test subtraction cases within larger Roman numerals."""
        test_cases = [
            ("XIV", 14),    # X + IV
            ("XIX", 19),    # X + IX
            ("XLIV", 44),   # XL + IV
            ("XLIX", 49),   # XL + IX
            ("LXIV", 64),   # L + X + IV
            ("LXIX", 69),   # L + X + IX
            ("XCIV", 94),   # XC + IV
            ("XCIX", 99),   # XC + IX
            ("CDIV", 404),  # CD + IV
            ("CDIX", 409),  # CD + IX
            ("CDXL", 440),  # CD + XL
            ("CDXC", 490),  # CD + XC
            ("CMIV", 904),  # CM + IV
            ("CMIX", 909),  # CM + IX
            ("CMXL", 940),  # CM + XL
            ("CMXC", 990),  # CM + XC
        ]
        
        for roman, expected in test_cases:
            for impl in self.helper.get_all_implementations():
                result = impl(roman)
                assert result == expected, f"Failed for {roman} with {impl.__name__}"
    
    def test_multiple_subtraction_pairs(self):
        """Test Roman numerals with multiple subtraction pairs."""
        test_cases = [
            ("XLIV", 44),     # XL + IV
            ("XLIX", 49),     # XL + IX  
            ("XCIV", 94),     # XC + IV
            ("XCIX", 99),     # XC + IX
            ("CDXL", 440),    # CD + XL
            ("CDXC", 490),    # CD + XC
            ("CMXL", 940),    # CM + XL
            ("CMXC", 990),    # CM + XC
            ("MCMXC", 1990),  # M + CM + XC
            ("MCDXL", 1440),  # M + CD + XL
            ("MCDXLIV", 1444) # M + CD + XL + IV
        ]
        
        for roman, expected in test_cases:
            for impl in self.helper.get_all_implementations():
                result = impl(roman)
                assert result == expected, f"Failed for {roman} with {impl.__name__}"


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_minimum_value(self):
        """Test minimum valid Roman numeral."""
        roman = "I"
        expected = 1
        
        for impl in self.helper.get_all_implementations():
            result = impl(roman)
            assert result == expected, f"Failed for minimum value with {impl.__name__}"
    
    def test_maximum_value(self):
        """Test maximum valid Roman numeral (3999)."""
        roman = "MMMCMXCIX"  # 3000 + 900 + 90 + 9 = 3999
        expected = 3999
        
        for impl in self.helper.get_all_implementations():
            result = impl(roman)
            assert result == expected, f"Failed for maximum value with {impl.__name__}"
    
    def test_single_character_maximum_repetition(self):
        """Test maximum allowed repetition of characters."""
        test_cases = [
            ("III", 3),      # Maximum I repetition
            ("XXX", 30),     # Maximum X repetition
            ("CCC", 300),    # Maximum C repetition
            ("MMM", 3000)    # Maximum M repetition
        ]
        
        for roman, expected in test_cases:
            for impl in self.helper.get_all_implementations():
                result = impl(roman)
                assert result == expected, f"Failed for {roman} with {impl.__name__}"
    
    def test_constraint_length_boundaries(self):
        """Test Roman numerals at length boundaries."""
        # Length 1 (minimum)
        assert all(impl("I") == 1 for impl in self.helper.get_all_implementations())
        
        # Length 15 (maximum constraint)
        long_roman = "MMMDCCCLXXXVIII"  # 3888
        expected = 3888
        for impl in self.helper.get_all_implementations():
            result = impl(long_roman)
            assert result == expected, f"Failed for long Roman with {impl.__name__}"
    
    def test_powers_of_ten_boundaries(self):
        """Test values around powers of ten."""
        test_cases = [
            ("IX", 9),       # Just before 10
            ("X", 10),       # Exactly 10
            ("XI", 11),      # Just after 10
            ("XCIX", 99),    # Just before 100
            ("C", 100),      # Exactly 100
            ("CI", 101),     # Just after 100
            ("CMXCIX", 999), # Just before 1000
            ("M", 1000),     # Exactly 1000
            ("MI", 1001)     # Just after 1000
        ]
        
        for roman, expected in test_cases:
            for impl in self.helper.get_all_implementations():
                result = impl(roman)
                assert result == expected, f"Failed for {roman} with {impl.__name__}"


class TestErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_empty_string_handling(self):
        """Test behavior with empty string input."""
        # The problem guarantees valid input, but test implementation behavior
        for impl in self.helper.get_all_implementations():
            try:
                result = impl("")
                # If it doesn't raise an exception, result should be 0 or handled gracefully
                assert isinstance(result, int)
            except (IndexError, KeyError):
                # Expected behavior for some implementations
                pass
    
    def test_invalid_character_handling(self):
        """Test behavior with invalid Roman characters."""
        invalid_inputs = ["A", "B", "F", "Z", "123", "IV3", "I V"]
        
        for invalid_input in invalid_inputs:
            for impl in self.helper.get_all_implementations():
                try:
                    result = impl(invalid_input)
                    # Implementation might handle gracefully or raise exception
                    if result is not None:
                        assert isinstance(result, int)
                except (KeyError, ValueError):
                    # Expected behavior for invalid input
                    pass
    
    def test_case_sensitivity(self):
        """Test behavior with lowercase input."""
        lowercase_inputs = ["i", "v", "x", "iv", "ix"]
        
        for lowercase_input in lowercase_inputs:
            for impl in self.helper.get_all_implementations():
                try:
                    result = impl(lowercase_input)
                    # Implementation might handle gracefully or raise exception
                    if result is not None:
                        assert isinstance(result, int)
                except KeyError:
                    # Expected behavior - Roman numerals should be uppercase
                    pass
    
    def test_none_input_handling(self):
        """Test behavior with None input."""
        for impl in self.helper.get_all_implementations():
            try:
                result = impl(None)
                # If it doesn't raise exception, should handle gracefully
                assert result is None or isinstance(result, int)
            except (TypeError, AttributeError):
                # Expected behavior for None input
                pass


class TestImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_all_implementations_agree(self):
        """Test that all implementations return the same results."""
        test_cases = [
            "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
            "XI", "XIV", "XV", "XIX", "XX", "XXX", "XL", "L", "LX", "XC",
            "C", "CD", "D", "CM", "M", "MCMXC", "MCMLIV", "MCMXC", "MMXXI",
            "MMMCMXCIX", "CDXLIV", "DCCLIV", "MMCDXLIV"
        ]
        
        implementations = self.helper.get_all_implementations()
        
        for roman in test_cases:
            results = [impl(roman) for impl in implementations]
            
            # All implementations should return the same result
            assert all(result == results[0] for result in results), \
                f"Implementations disagree on {roman}: {results}"
    
    def test_comprehensive_value_range(self):
        """Test implementations across the full valid range."""
        # Test a representative sample across the valid range [1, 3999]
        sample_romans = [
            ("I", 1), ("IV", 4), ("V", 5), ("IX", 9), ("X", 10),
            ("XL", 40), ("L", 50), ("XC", 90), ("C", 100), ("CD", 400),
            ("D", 500), ("CM", 900), ("M", 1000), ("MCDXLIV", 1444),
            ("MDCLXVI", 1666), ("MCMLIV", 1954), ("MCMXC", 1990),
            ("MMXXI", 2021), ("MMMCMXCIX", 3999)
        ]
        
        implementations = self.helper.get_all_implementations()
        
        for roman, expected in sample_romans:
            for impl in implementations:
                result = impl(roman)
                assert result == expected, \
                    f"{impl.__name__} failed for {roman}: got {result}, expected {expected}"


class TestPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_single_character_performance(self):
        """Test performance with single characters."""
        single_chars = ["I", "V", "X", "L", "C", "D", "M"]
        
        for impl in self.helper.get_all_implementations():
            start_time = time.time()
            
            for _ in range(1000):
                for char in single_chars:
                    impl(char)
            
            end_time = time.time()
            execution_time = end_time - start_time
            
            # Should be very fast for simple operations
            assert execution_time < 0.1, f"{impl.__name__} too slow for single chars"
    
    def test_maximum_length_performance(self):
        """Test performance with maximum length input."""
        # Create a maximum length Roman numeral (15 characters)
        max_length_roman = "MMMDCCCLXXXVIII"  # 3888
        
        for impl in self.helper.get_all_implementations():
            start_time = time.time()
            
            for _ in range(1000):
                impl(max_length_roman)
            
            end_time = time.time()
            execution_time = end_time - start_time
            
            # Should complete quickly even for maximum length
            assert execution_time < 0.1, f"{impl.__name__} too slow for max length"
    
    def test_subtraction_heavy_performance(self):
        """Test performance with subtraction-heavy numerals."""
        subtraction_heavy = [
            "CMXCIX",     # 999 - many subtractions
            "MCDXLIV",    # 1444 - multiple subtraction pairs
            "MCMXCIV"     # 1994 - example from problem
        ]
        
        for impl in self.helper.get_all_implementations():
            start_time = time.time()
            
            for _ in range(1000):
                for roman in subtraction_heavy:
                    impl(roman)
            
            end_time = time.time()
            execution_time = end_time - start_time
            
            # Should handle subtraction cases efficiently
            assert execution_time < 0.1, f"{impl.__name__} too slow for subtractions"
    
    def test_relative_performance_comparison(self):
        """Compare relative performance of different implementations."""
        test_romans = ["MCMXCIX", "MMMCMXCIX", "CDXLIV", "MMCDXLIV"]
        iterations = 1000
        
        performance_results = {}
        
        for impl in self.helper.get_all_implementations():
            start_time = time.time()
            
            for _ in range(iterations):
                for roman in test_romans:
                    impl(roman)
            
            end_time = time.time()
            performance_results[impl.__name__] = end_time - start_time
        
        # All implementations should complete within reasonable time
        for name, time_taken in performance_results.items():
            assert time_taken < 0.5, f"{name} took too long: {time_taken}s"


class TestComplexCombinations:
    """Test complex Roman numeral combinations."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_problem_examples(self):
        """Test the examples given in the problem statement."""
        test_cases = [
            ("III", 3),
            ("LVIII", 58),    # L=50, V=5, III=3
            ("MCMXC", 1990)   # M=1000, CM=900, XC=90
        ]
        
        for roman, expected in test_cases:
            for impl in self.helper.get_all_implementations():
                result = impl(roman)
                assert result == expected, f"Failed for {roman} with {impl.__name__}"
    
    def test_historical_years(self):
        """Test Roman numerals for historical years."""
        test_cases = [
            ("MCMLIV", 1954),    # Year 1954
            ("MCMLXIX", 1969),   # Year 1969 (moon landing)
            ("MCMLXXVI", 1976),  # Year 1976
            ("MCMXC", 1990),     # Year 1990
            ("MM", 2000),        # Year 2000
            ("MMXXI", 2021),     # Year 2021
            ("MMXXIII", 2023)    # Year 2023
        ]
        
        for roman, expected in test_cases:
            for impl in self.helper.get_all_implementations():
                result = impl(roman)
                assert result == expected, f"Failed for {roman} with {impl.__name__}"
    
    def test_large_numbers_near_maximum(self):
        """Test large numbers approaching the maximum."""
        test_cases = [
            ("MMMCM", 3900),      # 3000 + 900
            ("MMMCMX", 3910),     # 3000 + 900 + 10
            ("MMMCMXL", 3940),    # 3000 + 900 + 40
            ("MMMCMXC", 3990),    # 3000 + 900 + 90
            ("MMMCMXCIX", 3999)   # Maximum value
        ]
        
        for roman, expected in test_cases:
            for impl in self.helper.get_all_implementations():
                result = impl(roman)
                assert result == expected, f"Failed for {roman} with {impl.__name__}"
    
    def test_numbers_with_all_symbols(self):
        """Test numbers that use all Roman symbols."""
        test_cases = [
            ("MDCLXVI", 1666),    # M=1000, D=500, C=100, L=50, X=10, V=5, I=1
            ("MCDXLIV", 1444),    # Uses subtraction pairs too
            ("MMDCCCLXXXVIII", 2888)  # Multiple repeated symbols
        ]
        
        for roman, expected in test_cases:
            for impl in self.helper.get_all_implementations():
                result = impl(roman)
                assert result == expected, f"Failed for {roman} with {impl.__name__}"


class TestRegressionAndSpecialPatterns:
    """Test specific regression cases and special patterns."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_alternating_patterns(self):
        """Test alternating high-low patterns."""
        test_cases = [
            ("IVIVIV", 4 + 4 + 4),    # Would be 12 if valid
            ("IXIX", 9 + 9),          # Would be 18 if valid
            ("XLXL", 40 + 40)         # Would be 80 if valid
        ]
        
        # Note: These patterns aren't actually valid Roman numerals
        # but test implementation robustness
        for roman, expected in test_cases:
            for impl in self.helper.get_all_implementations():
                try:
                    result = impl(roman)
                    # If implementation handles it, verify the logic
                    if result is not None:
                        assert isinstance(result, int)
                except:
                    # Expected for some implementations
                    pass
    
    def test_mathematical_identities(self):
        """Test mathematical identities in Roman numerals."""
        # Test that CMXC (990) + X (10) = M (1000)
        cm_xc = roman_to_int("CMXC")  # 990
        x = roman_to_int("X")         # 10
        m = roman_to_int("M")         # 1000
        
        assert cm_xc + x == m
        
        # Test that CD (400) + XL (40) + IV (4) = CDXLIV (444)
        cd = roman_to_int("CD")       # 400
        xl = roman_to_int("XL")       # 40
        iv = roman_to_int("IV")       # 4
        cdxliv = roman_to_int("CDXLIV")  # 444
        
        assert cd + xl + iv == cdxliv
    
    def test_symmetrical_patterns(self):
        """Test symmetrical Roman numeral patterns."""
        test_cases = [
            ("IVI", 5 + 1),           # Would be 6 if valid
            ("XVX", 10 + 5 + 10),     # Would be 25 if valid
            ("CXIXC", 100 + 10 + 9 + 100)  # Would be 219 if valid
        ]
        
        # These aren't valid Roman numerals but test edge cases
        for roman, expected in test_cases:
            for impl in self.helper.get_all_implementations():
                try:
                    result = impl(roman)
                    if result is not None:
                        assert isinstance(result, int)
                except:
                    pass
    
    def test_boundary_value_analysis(self):
        """Test boundary values systematically."""
        # Test around each subtraction boundary
        boundaries = [
            # Around IV (4)
            ("III", 3), ("IV", 4), ("V", 5),
            # Around IX (9)
            ("VIII", 8), ("IX", 9), ("X", 10),
            # Around XL (40)
            ("XXXIX", 39), ("XL", 40), ("XLI", 41),
            # Around XC (90)
            ("LXXXIX", 89), ("XC", 90), ("XCI", 91),
            # Around CD (400)
            ("CCCXCIX", 399), ("CD", 400), ("CDI", 401),
            # Around CM (900)
            ("DCCXCIX", 799), ("CM", 900), ("CMI", 901)
        ]
        
        for roman, expected in boundaries:
            for impl in self.helper.get_all_implementations():
                result = impl(roman)
                assert result == expected, \
                    f"Boundary test failed for {roman} with {impl.__name__}: got {result}, expected {expected}"
    
    def test_stress_test_valid_combinations(self):
        """Stress test with many valid Roman numeral combinations."""
        # Generate valid combinations programmatically
        valid_romans = []
        
        # Add all single digits 1-9
        single_digits = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
        valid_romans.extend(single_digits)
        
        # Add tens 10, 20, 30, 40, 50, 60, 70, 80, 90
        tens = ["X", "XX", "XXX", "XL", "L", "LX", "LXX", "LXXX", "XC"]
        valid_romans.extend(tens)
        
        # Add hundreds 100, 200, 300, 400, 500, 600, 700, 800, 900
        hundreds = ["C", "CC", "CCC", "CD", "D", "DC", "DCC", "DCCC", "CM"]
        valid_romans.extend(hundreds)
        
        # Test all implementations on all these values
        for roman in valid_romans:
            results = [impl(roman) for impl in self.helper.get_all_implementations()]
            
            # All implementations should agree
            assert all(result == results[0] for result in results), \
                f"Implementations disagree on {roman}: {results}"
            
            # Result should be positive integer
            assert all(isinstance(result, int) and result > 0 for result in results)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])