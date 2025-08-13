import pytest
import time
from typing import List, Tuple, Callable
from leetcode_problems.roman_to_integer import (
    roman_to_int,
    roman_to_int_with_pairs,
    roman_to_int_reverse,
    roman_to_int_sum_and_subtract,
    roman_to_int_state_machine
)


class TestHelpers:
    """Helper functions and test data for Roman numeral testing"""
    
    # Comprehensive test data covering all scenarios
    BASIC_NUMERALS = [
        ("I", 1),
        ("V", 5),
        ("X", 10),
        ("L", 50),
        ("C", 100),
        ("D", 500),
        ("M", 1000)
    ]
    
    SUBTRACTION_CASES = [
        ("IV", 4),
        ("IX", 9),
        ("XL", 40),
        ("XC", 90),
        ("CD", 400),
        ("CM", 900)
    ]
    
    COMPLEX_EXAMPLES = [
        ("III", 3),
        ("II", 2),
        ("VIII", 8),
        ("XII", 12),
        ("XXVII", 27),
        ("LVIII", 58),
        ("MCMXC", 1990),
        ("MMCDXLIV", 2444),
        ("MCDXLIV", 1444),
        ("MCMLIV", 1954),
        ("MMXXI", 2021),
        ("MMMCMXCIX", 3999),  # Maximum value
        ("MCMIV", 1904),
        ("MMCMLIV", 2954),
        ("DCCCXC", 890),
        ("CDXC", 490),
        ("XLIV", 44),
        ("CDXLIV", 444)
    ]
    
    EDGE_CASES = [
        # Single characters
        ("I", 1),
        ("M", 1000),
        # Multiple same characters
        ("III", 3),
        ("XXX", 30),
        ("CCC", 300),
        ("MMM", 3000),
        # All subtraction cases in one
        ("MCDXLIV", 1444),  # 1000 + 400 + 40 + 4
        # Multiple subtractions
        ("CMXCIV", 994),  # 900 + 90 + 4
        # Boundary testing
        ("MMMCMXCIX", 3999),  # Maximum
        ("I", 1),  # Minimum
        # No subtraction cases
        ("MDCLXVI", 1666),  # 1000 + 500 + 100 + 50 + 10 + 5 + 1
        # Consecutive subtractions
        ("CDXLIV", 444),  # 400 + 40 + 4
    ]
    
    @staticmethod
    def get_all_test_cases() -> List[Tuple[str, int]]:
        """Get all test cases combined"""
        return (TestHelpers.BASIC_NUMERALS + 
                TestHelpers.SUBTRACTION_CASES + 
                TestHelpers.COMPLEX_EXAMPLES + 
                TestHelpers.EDGE_CASES)
    
    @staticmethod
    def get_all_implementations() -> List[Tuple[str, Callable[[str], int]]]:
        """Get all implementations for cross-testing"""
        return [
            ("roman_to_int", roman_to_int),
            ("roman_to_int_with_pairs", roman_to_int_with_pairs),
            ("roman_to_int_reverse", roman_to_int_reverse),
            ("roman_to_int_sum_and_subtract", roman_to_int_sum_and_subtract),
            ("roman_to_int_state_machine", roman_to_int_state_machine),
        ]


class TestRomanToIntBasic:
    """Test the main roman_to_int implementation"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_single_basic_numerals(self):
        """Test single basic Roman numerals"""
        for roman, expected in self.helpers.BASIC_NUMERALS:
            result = roman_to_int(roman)
            assert result == expected, f"Failed for {roman}: expected {expected}, got {result}"
    
    def test_subtraction_cases(self):
        """Test all subtraction cases"""
        for roman, expected in self.helpers.SUBTRACTION_CASES:
            result = roman_to_int(roman)
            assert result == expected, f"Failed for {roman}: expected {expected}, got {result}"
    
    def test_complex_examples(self):
        """Test complex Roman numerals"""
        for roman, expected in self.helpers.COMPLEX_EXAMPLES:
            result = roman_to_int(roman)
            assert result == expected, f"Failed for {roman}: expected {expected}, got {result}"
    
    def test_multiple_same_characters(self):
        """Test consecutive same characters"""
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
            result = roman_to_int(roman)
            assert result == expected, f"Failed for {roman}: expected {expected}, got {result}"
    
    def test_constraint_boundaries(self):
        """Test constraint boundaries (1 to 3999)"""
        # Minimum value
        assert roman_to_int("I") == 1
        # Maximum value
        assert roman_to_int("MMMCMXCIX") == 3999
        # Other boundary tests
        assert roman_to_int("IV") == 4  # First subtraction case
        assert roman_to_int("CM") == 900  # Largest subtraction case
    
    def test_no_subtraction_combinations(self):
        """Test valid numerals without subtraction"""
        test_cases = [
            ("VI", 6),   # 5 + 1
            ("XI", 11),  # 10 + 1
            ("LI", 51),  # 50 + 1
            ("CI", 101), # 100 + 1
            ("DI", 501), # 500 + 1
            ("MI", 1001) # 1000 + 1
        ]
        for roman, expected in test_cases:
            result = roman_to_int(roman)
            assert result == expected, f"Failed for {roman}: expected {expected}, got {result}"


class TestRomanToIntWithPairs:
    """Test the roman_to_int_with_pairs implementation"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_all_basic_cases(self):
        """Test all basic cases with pairs implementation"""
        for roman, expected in self.helpers.get_all_test_cases():
            result = roman_to_int_with_pairs(roman)
            assert result == expected, f"Failed for {roman}: expected {expected}, got {result}"
    
    def test_subtraction_pair_detection(self):
        """Test specific subtraction pair detection"""
        # Test that subtraction pairs are correctly identified
        for roman, expected in self.helpers.SUBTRACTION_CASES:
            result = roman_to_int_with_pairs(roman)
            assert result == expected, f"Failed to detect pair {roman}: expected {expected}, got {result}"
    
    def test_mixed_pairs_and_singles(self):
        """Test combinations of subtraction pairs and single characters"""
        test_cases = [
            ("XIV", 14),    # X + IV = 10 + 4
            ("XIX", 19),    # X + IX = 10 + 9
            ("XLIV", 44),   # XL + IV = 40 + 4
            ("XCIX", 99),   # XC + IX = 90 + 9
            ("CDIV", 404),  # CD + IV = 400 + 4
            ("CMIX", 909),  # CM + IX = 900 + 9
        ]
        for roman, expected in test_cases:
            result = roman_to_int_with_pairs(roman)
            assert result == expected, f"Failed for {roman}: expected {expected}, got {result}"


class TestRomanToIntReverse:
    """Test the roman_to_int_reverse implementation"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_all_basic_cases(self):
        """Test all basic cases with reverse implementation"""
        for roman, expected in self.helpers.get_all_test_cases():
            result = roman_to_int_reverse(roman)
            assert result == expected, f"Failed for {roman}: expected {expected}, got {result}"
    
    def test_reverse_processing_logic(self):
        """Test the right-to-left processing logic"""
        # These test cases specifically validate the reverse processing
        test_cases = [
            ("IV", 4),      # I < V, so subtract I
            ("IX", 9),      # I < X, so subtract I
            ("XIV", 14),    # I < V (subtract), V > I (add), X > V (add)
            ("MCMXC", 1990), # C < M (subtract), M >= C (add), X < C (subtract), C > X (add)
        ]
        for roman, expected in test_cases:
            result = roman_to_int_reverse(roman)
            assert result == expected, f"Failed reverse processing for {roman}: expected {expected}, got {result}"
    
    def test_single_character_reverse(self):
        """Test single characters with reverse processing"""
        for roman, expected in self.helpers.BASIC_NUMERALS:
            result = roman_to_int_reverse(roman)
            assert result == expected, f"Failed single char reverse for {roman}: expected {expected}, got {result}"


class TestRomanToIntSumAndSubtract:
    """Test the roman_to_int_sum_and_subtract implementation"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_all_basic_cases(self):
        """Test all basic cases with sum-and-subtract implementation"""
        for roman, expected in self.helpers.get_all_test_cases():
            result = roman_to_int_sum_and_subtract(roman)
            assert result == expected, f"Failed for {roman}: expected {expected}, got {result}"
    
    def test_sum_and_correction_logic(self):
        """Test the mathematical sum-and-correct approach"""
        # These specifically test the overcounting correction
        test_cases = [
            ("IV", 4),      # Sum=6 (1+5), correct by subtracting 2*1=2, result=4
            ("IX", 9),      # Sum=11 (1+10), correct by subtracting 2*1=2, result=9
            ("XL", 40),     # Sum=60 (10+50), correct by subtracting 2*10=20, result=40
            ("XLIV", 44),   # Sum=66, correct X->L (20) and I->V (2), result=44
        ]
        for roman, expected in test_cases:
            result = roman_to_int_sum_and_subtract(roman)
            assert result == expected, f"Failed sum-correct for {roman}: expected {expected}, got {result}"
    
    def test_no_subtraction_cases(self):
        """Test cases with no subtraction (sum should equal result)"""
        test_cases = [
            ("VI", 6),
            ("XI", 11),
            ("MDCLXVI", 1666),
            ("MMMDCCCLXXXVIII", 3888)
        ]
        for roman, expected in test_cases:
            result = roman_to_int_sum_and_subtract(roman)
            assert result == expected, f"Failed no-subtraction for {roman}: expected {expected}, got {result}"


class TestRomanToIntStateMachine:
    """Test the roman_to_int_state_machine implementation"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_all_basic_cases(self):
        """Test all basic cases with state machine implementation"""
        for roman, expected in self.helpers.get_all_test_cases():
            result = roman_to_int_state_machine(roman)
            assert result == expected, f"Failed for {roman}: expected {expected}, got {result}"
    
    def test_state_transitions(self):
        """Test state machine transitions for subtraction rules"""
        # Test each subtraction rule
        test_cases = [
            ("IV", 4),      # I before V
            ("IX", 9),      # I before X
            ("XL", 40),     # X before L
            ("XC", 90),     # X before C
            ("CD", 400),    # C before D
            ("CM", 900),    # C before M
        ]
        for roman, expected in test_cases:
            result = roman_to_int_state_machine(roman)
            assert result == expected, f"Failed state transition for {roman}: expected {expected}, got {result}"
    
    def test_consecutive_subtractions(self):
        """Test multiple consecutive subtraction cases"""
        test_cases = [
            ("CDXLIV", 444),  # CD + XL + IV
            ("CMXCIX", 999),  # CM + XC + IX
            ("MCMXCIV", 1994), # M + CM + XC + IV
        ]
        for roman, expected in test_cases:
            result = roman_to_int_state_machine(roman)
            assert result == expected, f"Failed consecutive subtractions for {roman}: expected {expected}, got {result}"


class TestAllImplementationsConsistency:
    """Test that all implementations produce identical results"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_all_implementations_consistency(self):
        """Test all implementations produce same results for all test cases"""
        implementations = self.helpers.get_all_implementations()
        test_cases = list(set(self.helpers.get_all_test_cases()))  # Remove duplicates
        
        for roman, expected in test_cases:
            results = {}
            for impl_name, impl_func in implementations:
                result = impl_func(roman)
                results[impl_name] = result
                assert result == expected, f"{impl_name} failed for {roman}: expected {expected}, got {result}"
            
            # Ensure all implementations agree
            unique_results = set(results.values())
            assert len(unique_results) == 1, f"Implementations disagree for {roman}: {results}"
    
    def test_edge_case_consistency(self):
        """Test consistency on edge cases"""
        edge_cases = [
            ("I", 1),
            ("MMMCMXCIX", 3999),
            ("CDXLIV", 444),
            ("MCMXCIV", 1994),
        ]
        
        implementations = self.helpers.get_all_implementations()
        
        for roman, expected in edge_cases:
            results = []
            for impl_name, impl_func in implementations:
                result = impl_func(roman)
                results.append(result)
            
            # All results should be identical
            assert all(r == results[0] for r in results), f"Edge case inconsistency for {roman}: {results}"


class TestPerformanceComparison:
    """Performance tests comparing all implementations"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_single_conversion_performance(self):
        """Test performance of single conversions"""
        test_cases = [
            "MMMCMXCIX",  # Complex case
            "CDXLIV",     # Multiple subtractions
            "MDCLXVI",    # No subtractions
            "I",          # Minimal case
        ]
        
        implementations = self.helpers.get_all_implementations()
        
        for roman in test_cases:
            for impl_name, impl_func in implementations:
                start_time = time.time()
                result = impl_func(roman)
                execution_time = time.time() - start_time
                
                # Should complete very quickly for single conversion
                assert execution_time < 0.1, f"{impl_name} too slow for {roman}: {execution_time}s"
    
    def test_batch_performance(self):
        """Test performance with multiple conversions"""
        test_cases = self.helpers.get_all_test_cases()
        implementations = self.helpers.get_all_implementations()
        
        for impl_name, impl_func in implementations:
            start_time = time.time()
            
            # Run all test cases 100 times each
            for _ in range(100):
                for roman, expected in test_cases:
                    result = impl_func(roman)
                    assert result == expected
            
            execution_time = time.time() - start_time
            
            # Should complete batch processing in reasonable time
            assert execution_time < 5.0, f"{impl_name} too slow for batch: {execution_time}s"
    
    def test_worst_case_performance(self):
        """Test performance on worst-case inputs"""
        # Longest valid Roman numeral within constraints
        worst_cases = [
            "MMMCMXCIX",      # 3999 - maximum value
            "MMMDCCCLXXXVIII", # 3888 - no subtractions, many characters
            "MCDXLIV",        # 1444 - multiple subtraction cases
        ]
        
        implementations = self.helpers.get_all_implementations()
        
        for roman in worst_cases:
            for impl_name, impl_func in implementations:
                start_time = time.time()
                
                # Run worst case 1000 times
                for _ in range(1000):
                    impl_func(roman)
                
                execution_time = time.time() - start_time
                
                # Should handle worst cases efficiently
                assert execution_time < 2.0, f"{impl_name} too slow for worst case {roman}: {execution_time}s"


class TestErrorHandlingAndEdgeCases:
    """Test error handling and edge cases"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_constraint_adherence(self):
        """Test adherence to problem constraints"""
        # Test length constraints (1 <= s.length <= 15)
        implementations = self.helpers.get_all_implementations()
        
        # Minimum length
        for impl_name, impl_func in implementations:
            result = impl_func("I")
            assert result == 1, f"{impl_name} failed minimum length test"
        
        # Maximum practical length (15 characters or less)
        long_romans = [
            "MMMDCCCLXXXVIII",  # 15 characters
            "MMMCMXCIX",        # 9 characters
        ]
        
        for roman in long_romans:
            assert len(roman) <= 15, f"Test case {roman} violates length constraint"
            for impl_name, impl_func in implementations:
                result = impl_func(roman)
                assert 1 <= result <= 3999, f"{impl_name} result {result} outside valid range for {roman}"
    
    def test_all_valid_characters(self):
        """Test that all valid Roman numeral characters are handled"""
        valid_chars = ['I', 'V', 'X', 'L', 'C', 'D', 'M']
        implementations = self.helpers.get_all_implementations()
        
        for char in valid_chars:
            for impl_name, impl_func in implementations:
                result = impl_func(char)
                assert result > 0, f"{impl_name} failed for character {char}"
    
    def test_subtraction_rule_completeness(self):
        """Test all valid subtraction combinations"""
        subtraction_cases = [
            ("IV", 4), ("IX", 9),      # I before V, X
            ("XL", 40), ("XC", 90),    # X before L, C
            ("CD", 400), ("CM", 900),  # C before D, M
        ]
        
        implementations = self.helpers.get_all_implementations()
        
        for roman, expected in subtraction_cases:
            for impl_name, impl_func in implementations:
                result = impl_func(roman)
                assert result == expected, f"{impl_name} failed subtraction rule for {roman}"
    
    def test_range_boundaries(self):
        """Test boundary values (1 and 3999)"""
        implementations = self.helpers.get_all_implementations()
        
        # Test minimum value
        for impl_name, impl_func in implementations:
            result = impl_func("I")
            assert result == 1, f"{impl_name} failed minimum boundary"
        
        # Test maximum value
        for impl_name, impl_func in implementations:
            result = impl_func("MMMCMXCIX")
            assert result == 3999, f"{impl_name} failed maximum boundary"
    
    def test_no_invalid_subtraction_patterns(self):
        """Test that implementations handle only valid subtractions"""
        # These would be invalid in real Roman numerals, but we test valid ones
        # since the problem guarantees valid input
        valid_complex_cases = [
            "MCDXLIV",   # Multiple valid subtractions
            "CMXCIV",    # Consecutive subtractions
            "MCMIV",     # Mixed normal and subtraction
        ]
        
        implementations = self.helpers.get_all_implementations()
        
        for roman in valid_complex_cases:
            results = []
            for impl_name, impl_func in implementations:
                result = impl_func(roman)
                results.append(result)
            
            # All implementations should agree on valid cases
            assert all(r == results[0] for r in results), f"Disagreement on {roman}: {results}"


class TestSpecificImplementationBehaviors:
    """Test specific behaviors unique to each implementation"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_single_pass_left_to_right(self):
        """Test roman_to_int single-pass left-to-right behavior"""
        # Test cases that specifically validate left-to-right processing
        test_cases = [
            ("IV", 4),    # Should detect I < V and process as subtraction
            ("VI", 6),    # Should process V then I normally
            ("XIV", 14),  # Should process X, then detect I < V
        ]
        
        for roman, expected in test_cases:
            result = roman_to_int(roman)
            assert result == expected, f"Left-to-right failed for {roman}"
    
    def test_explicit_pair_mapping(self):
        """Test roman_to_int_with_pairs explicit pair detection"""
        # Test that pairs are detected before single characters
        result = roman_to_int_with_pairs("IV")
        assert result == 4, "Pair detection failed for IV"
        
        result = roman_to_int_with_pairs("XLIV")
        assert result == 44, "Multiple pair detection failed for XLIV"
    
    def test_reverse_iteration_behavior(self):
        """Test roman_to_int_reverse right-to-left processing"""
        # The reverse algorithm should handle these correctly
        test_cases = [
            ("IV", 4),      # V first (add), then I (subtract because I < V)
            ("IX", 9),      # X first (add), then I (subtract because I < X)
            ("MCMLIV", 1954), # Complex case processed right-to-left
        ]
        
        for roman, expected in test_cases:
            result = roman_to_int_reverse(roman)
            assert result == expected, f"Reverse processing failed for {roman}"
    
    def test_mathematical_correction(self):
        """Test roman_to_int_sum_and_subtract mathematical approach"""
        # This implementation should correctly handle the overcounting correction
        # For "IV": sum=6, correct by 2*1=2, result=4
        result = roman_to_int_sum_and_subtract("IV")
        assert result == 4, "Mathematical correction failed for IV"
        
        # For "CDXLIV": multiple corrections needed
        result = roman_to_int_sum_and_subtract("CDXLIV")
        assert result == 444, "Multiple corrections failed for CDXLIV"
    
    def test_state_machine_transitions(self):
        """Test roman_to_int_state_machine state tracking"""
        # Test that state machine correctly tracks previous characters
        test_cases = [
            ("IV", 4),      # I state, then V (should trigger correction)
            ("VI", 6),      # V state, then I (no correction needed)
            ("CDXLIV", 444), # Multiple state transitions
        ]
        
        for roman, expected in test_cases:
            result = roman_to_int_state_machine(roman)
            assert result == expected, f"State machine failed for {roman}"


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"]) 