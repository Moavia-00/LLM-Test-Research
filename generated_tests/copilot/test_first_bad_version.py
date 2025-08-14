"""
Comprehensive pytest unit tests for LeetCode Problem 278: First Bad Version

This test suite provides complete coverage of all code paths, edge cases,
and boundary conditions for the first_bad_version implementations.
"""

import pytest
import time
import math
from unittest.mock import patch, MagicMock
from leetcode_problems.first_bad_version import first_bad_version, first_bad_version_alternative


class MockBadVersionAPI:
    """Mock implementation of the isBadVersion API for testing."""
    
    def __init__(self, first_bad_version: int):
        """
        Initialize mock API with the first bad version.
        
        Args:
            first_bad_version: The first version that is bad
        """
        self.first_bad_version = first_bad_version
        self.call_count = 0
        self.call_history = []
    
    def is_bad_version(self, version: int) -> bool:
        """
        Mock implementation of isBadVersion API.
        
        Args:
            version: Version number to check
            
        Returns:
            True if version >= first_bad_version, False otherwise
        """
        self.call_count += 1
        self.call_history.append(version)
        return version >= self.first_bad_version
    
    def reset_stats(self):
        """Reset call statistics."""
        self.call_count = 0
        self.call_history = []


class TestFirstBadVersionBase:
    """Base test class with common test methods for both implementations."""
    
    # Prevent pytest from discovering this class as a test class
    __test__ = False
    
    def get_function_to_test(self):
        """Override in subclasses to specify which function to test."""
        raise NotImplementedError
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.function = self.get_function_to_test()
    
    def _test_with_mock_api(self, n: int, first_bad: int, expected_max_calls: int = None):
        """
        Helper method to test with mock API.
        
        Args:
            n: Total number of versions
            first_bad: First bad version
            expected_max_calls: Maximum expected API calls (for performance testing)
        """
        mock_api = MockBadVersionAPI(first_bad)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = self.function(n)
            
            assert result == first_bad, f"Expected {first_bad}, got {result}"
            
            if expected_max_calls is not None:
                assert mock_api.call_count <= expected_max_calls, \
                    f"Expected at most {expected_max_calls} API calls, but made {mock_api.call_count}"
            
            return mock_api.call_count, mock_api.call_history
    
    # ==================== BASIC FUNCTIONALITY TESTS ====================
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: n=5, bad=4."""
        call_count, _ = self._test_with_mock_api(n=5, first_bad=4)
        # Should find answer efficiently
        assert call_count <= 3, f"Should use at most 3 calls for n=5, used {call_count}"
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: n=1, bad=1."""
        call_count, _ = self._test_with_mock_api(n=1, first_bad=1)
        assert call_count <= 1, f"Should use at most 1 call for n=1, used {call_count}"
    
    def test_single_version_bad(self):
        """Test single version that is bad."""
        self._test_with_mock_api(n=1, first_bad=1, expected_max_calls=1)
    
    def test_two_versions_first_bad(self):
        """Test two versions where first is bad."""
        self._test_with_mock_api(n=2, first_bad=1, expected_max_calls=2)
    
    def test_two_versions_second_bad(self):
        """Test two versions where second is bad."""
        self._test_with_mock_api(n=2, first_bad=2, expected_max_calls=2)
    
    def test_all_versions_bad(self):
        """Test when all versions are bad (first version is bad)."""
        test_cases = [
            (1, 1),
            (5, 1),
            (10, 1),
            (100, 1),
        ]
        for n, first_bad in test_cases:
            expected_calls = math.ceil(math.log2(n)) + 1
            self._test_with_mock_api(n=n, first_bad=first_bad, expected_max_calls=expected_calls)
    
    def test_last_version_bad(self):
        """Test when only the last version is bad."""
        test_cases = [
            (1, 1),
            (5, 5),
            (10, 10),
            (100, 100),
        ]
        for n, first_bad in test_cases:
            expected_calls = math.ceil(math.log2(n)) + 1
            self._test_with_mock_api(n=n, first_bad=first_bad, expected_max_calls=expected_calls)
    
    # ==================== EDGE CASES AND BOUNDARY CONDITIONS ====================
    
    def test_minimal_input(self):
        """Test minimal valid input."""
        self._test_with_mock_api(n=1, first_bad=1, expected_max_calls=1)
    
    def test_small_ranges(self):
        """Test small ranges systematically."""
        for n in range(1, 11):
            for first_bad in range(1, n + 1):
                expected_calls = math.ceil(math.log2(n)) + 1
                self._test_with_mock_api(n=n, first_bad=first_bad, expected_max_calls=expected_calls)
    
    def test_middle_bad_versions(self):
        """Test when bad version is in the middle."""
        test_cases = [
            (5, 3),
            (10, 5),
            (100, 50),
            (1000, 500),
        ]
        for n, first_bad in test_cases:
            expected_calls = math.ceil(math.log2(n)) + 1
            self._test_with_mock_api(n=n, first_bad=first_bad, expected_max_calls=expected_calls)
    
    def test_early_bad_versions(self):
        """Test when bad version is early in the sequence."""
        test_cases = [
            (10, 2),
            (100, 5),
            (1000, 10),
        ]
        for n, first_bad in test_cases:
            expected_calls = math.ceil(math.log2(n)) + 1
            self._test_with_mock_api(n=n, first_bad=first_bad, expected_max_calls=expected_calls)
    
    def test_late_bad_versions(self):
        """Test when bad version is late in the sequence."""
        test_cases = [
            (10, 9),
            (100, 95),
            (1000, 990),
        ]
        for n, first_bad in test_cases:
            expected_calls = math.ceil(math.log2(n)) + 1
            self._test_with_mock_api(n=n, first_bad=first_bad, expected_max_calls=expected_calls)
    
    # ==================== PERFORMANCE TESTS ====================
    
    def test_performance_large_input(self):
        """Test performance with large input."""
        n = 100000
        first_bad = 75000
        
        start_time = time.time()
        call_count, _ = self._test_with_mock_api(n=n, first_bad=first_bad)
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 0.1, "Large input should complete quickly"
        
        # Should use logarithmic number of calls
        max_expected_calls = math.ceil(math.log2(n)) + 2
        assert call_count <= max_expected_calls, \
            f"Should use at most {max_expected_calls} calls for n={n}, used {call_count}"
    
    def test_performance_worst_case_patterns(self):
        """Test performance with various worst-case patterns."""
        test_cases = [
            (1023, 1),      # First version bad, power of 2 - 1
            (1024, 1024),   # Last version bad, power of 2
            (1000, 500),    # Middle version bad
        ]
        
        for n, first_bad in test_cases:
            start_time = time.time()
            call_count, _ = self._test_with_mock_api(n=n, first_bad=first_bad)
            end_time = time.time()
            
            assert end_time - start_time < 0.01, f"Should complete quickly for n={n}"
            
            max_expected_calls = math.ceil(math.log2(n)) + 2
            assert call_count <= max_expected_calls, \
                f"Efficiency test failed for n={n}, first_bad={first_bad}: used {call_count} calls"
    
    def test_performance_constraint_boundary(self):
        """Test performance near constraint boundaries."""
        # Test with large values (approaching 2^31 - 1 constraint)
        large_n = 2**20  # 1 million versions
        first_bad = large_n // 2
        
        start_time = time.time()
        call_count, _ = self._test_with_mock_api(n=large_n, first_bad=first_bad)
        end_time = time.time()
        
        assert end_time - start_time < 0.5, "Large constraint boundary should complete quickly"
        
        max_expected_calls = math.ceil(math.log2(large_n)) + 2
        assert call_count <= max_expected_calls, \
            f"Should use at most {max_expected_calls} calls for large n, used {call_count}"
    
    # ==================== ALGORITHM CORRECTNESS TESTS ====================
    
    def test_binary_search_properties(self):
        """Test that the algorithm exhibits proper binary search properties."""
        n = 100
        first_bad = 50
        
        mock_api = MockBadVersionAPI(first_bad)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = self.function(n)
            
            # Verify result is correct
            assert result == first_bad
            
            # Verify binary search property: each call should roughly halve search space
            assert mock_api.call_count <= math.ceil(math.log2(n)) + 2
    
    def test_search_space_reduction(self):
        """Test that search space is properly reduced."""
        test_cases = [
            (16, 8),   # Perfect binary splits
            (15, 7),   # Odd numbers
            (32, 1),   # Early termination
            (32, 32),  # Late termination
        ]
        
        for n, first_bad in test_cases:
            call_count, call_history = self._test_with_mock_api(n=n, first_bad=first_bad)
            
            # Verify that we're making reasonable queries
            assert len(call_history) == call_count
            assert all(1 <= version <= n for version in call_history)
    
    def test_convergence_properties(self):
        """Test that the algorithm always converges to the correct answer."""
        # Test systematic coverage
        for n in [1, 2, 3, 5, 8, 16, 31, 32, 63, 64, 100]:
            for first_bad in range(1, min(n + 1, 11)):  # Test first 10 positions
                call_count, _ = self._test_with_mock_api(n=n, first_bad=first_bad)
                
                # Verify reasonable number of calls
                max_calls = max(1, math.ceil(math.log2(n)) + 2)
                assert call_count <= max_calls, \
                    f"Convergence test failed for n={n}, first_bad={first_bad}"
    
    # ==================== STRESS TESTS ====================
    
    def test_stress_sequential_positions(self):
        """Stress test with bad version at each position."""
        n = 50
        call_counts = []
        
        for first_bad in range(1, n + 1):
            call_count, _ = self._test_with_mock_api(n=n, first_bad=first_bad)
            call_counts.append(call_count)
        
        # All should complete with reasonable call counts
        max_calls = math.ceil(math.log2(n)) + 2
        assert all(count <= max_calls for count in call_counts), \
            f"Some positions required too many calls: max={max(call_counts)}, expected_max={max_calls}"
        
        # Average should be efficient
        avg_calls = sum(call_counts) / len(call_counts)
        expected_avg = math.log2(n)
        assert avg_calls <= expected_avg + 2, \
            f"Average calls {avg_calls} too high, expected around {expected_avg}"
    
    def test_stress_powers_of_two(self):
        """Stress test with powers of two."""
        powers = [2**i for i in range(1, 16)]  # 2, 4, 8, ..., 32768
        
        for n in powers:
            # Test key positions (ensure all are >= 1)
            test_positions = [1, max(1, n//4), max(1, n//2), max(1, 3*n//4), n]
            # Remove duplicates while preserving order
            test_positions = list(dict.fromkeys(test_positions))
            
            for first_bad in test_positions:
                call_count, _ = self._test_with_mock_api(n=n, first_bad=first_bad)
                
                max_expected = math.ceil(math.log2(n)) + 1
                assert call_count <= max_expected, \
                    f"Power of 2 test failed: n={n}, first_bad={first_bad}, calls={call_count}"
    
    # ==================== REGRESSION TESTS ====================
    
    def test_regression_off_by_one_errors(self):
        """Test for potential off-by-one errors."""
        critical_cases = [
            (1, 1),    # Minimal case
            (2, 1),    # First of two
            (2, 2),    # Second of two
            (3, 1),    # First of three
            (3, 2),    # Middle of three
            (3, 3),    # Last of three
            (10, 1),   # First of many
            (10, 10),  # Last of many
        ]
        
        for n, first_bad in critical_cases:
            self._test_with_mock_api(n=n, first_bad=first_bad)
    
    def test_regression_overflow_prevention(self):
        """Test that overflow prevention works correctly."""
        # Test with large numbers that could cause overflow if using (left + right) / 2
        large_values = [
            (2**20, 2**19),
            (2**25, 2**24),
        ]
        
        for n, first_bad in large_values:
            # This should work without integer overflow
            self._test_with_mock_api(n=n, first_bad=first_bad)


# ==================== IMPLEMENTATION-SPECIFIC TEST CLASSES ====================

class TestFirstBadVersion(TestFirstBadVersionBase):
    """Test the main first_bad_version implementation."""
    
    # Enable pytest discovery for this class
    __test__ = True
    
    def get_function_to_test(self):
        return first_bad_version
    
    def test_main_implementation_specific(self):
        """Test specific to main implementation behavior."""
        # Test that the main implementation uses left < right loop condition
        n = 10
        first_bad = 5
        
        mock_api = MockBadVersionAPI(first_bad)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(n)
            assert result == first_bad
            
            # Main implementation should be efficient
            assert mock_api.call_count <= math.ceil(math.log2(n)) + 1


class TestFirstBadVersionAlternative(TestFirstBadVersionBase):
    """Test the alternative first_bad_version implementation."""
    
    # Enable pytest discovery for this class
    __test__ = True
    
    def get_function_to_test(self):
        return first_bad_version_alternative
    
    def test_alternative_implementation_specific(self):
        """Test specific to alternative implementation behavior."""
        # Test that alternative implementation uses left <= right loop condition
        n = 10
        first_bad = 5
        
        mock_api = MockBadVersionAPI(first_bad)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version_alternative(n)
            assert result == first_bad
            
            # Alternative implementation should also be efficient
            assert mock_api.call_count <= math.ceil(math.log2(n)) + 2


# ==================== CROSS-IMPLEMENTATION CONSISTENCY TESTS ====================

class TestCrossImplementationConsistency:
    """Test that both implementations produce the same results."""
    
    def test_consistency_across_implementations(self):
        """Test that both implementations give the same results."""
        test_cases = [
            (1, 1),
            (2, 1), (2, 2),
            (5, 1), (5, 3), (5, 5),
            (10, 1), (10, 5), (10, 10),
            (100, 1), (100, 50), (100, 100),
        ]
        
        for n, first_bad in test_cases:
            mock_api1 = MockBadVersionAPI(first_bad)
            mock_api2 = MockBadVersionAPI(first_bad)
            
            with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api1.is_bad_version):
                result1 = first_bad_version(n)
            
            with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api2.is_bad_version):
                result2 = first_bad_version_alternative(n)
            
            assert result1 == result2, \
                f"Implementations disagree for n={n}, first_bad={first_bad}: {result1} vs {result2}"
    
    def test_consistency_call_efficiency(self):
        """Test that both implementations have similar call efficiency."""
        test_cases = [
            (100, 25),
            (1000, 500),
            (10000, 7500),
        ]
        
        for n, first_bad in test_cases:
            mock_api1 = MockBadVersionAPI(first_bad)
            mock_api2 = MockBadVersionAPI(first_bad)
            
            with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api1.is_bad_version):
                result1 = first_bad_version(n)
            
            with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api2.is_bad_version):
                result2 = first_bad_version_alternative(n)
            
            # Results should be the same
            assert result1 == result2 == first_bad
            
            # Call counts should be similar (within 1-2 calls)
            call_diff = abs(mock_api1.call_count - mock_api2.call_count)
            assert call_diff <= 2, \
                f"Call count difference too large for n={n}: {mock_api1.call_count} vs {mock_api2.call_count}"


# ==================== PARAMETRIZED TESTS ====================

class TestFirstBadVersionParametrized:
    """Parametrized tests for comprehensive coverage."""
    
    @pytest.mark.parametrize("function", [first_bad_version, first_bad_version_alternative])
    @pytest.mark.parametrize("n,first_bad", [
        (1, 1),
        (2, 1), (2, 2),
        (5, 1), (5, 3), (5, 5),
        (10, 1), (10, 5), (10, 10),
        (16, 1), (16, 8), (16, 16),
        (100, 1), (100, 50), (100, 100),
    ])
    def test_parametrized_cases(self, function, n, first_bad):
        """Test various cases across both implementations."""
        mock_api = MockBadVersionAPI(first_bad)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = function(n)
            assert result == first_bad, f"Failed for n={n}, first_bad={first_bad}"
            
            # Verify efficiency
            max_calls = max(1, math.ceil(math.log2(n)) + 2)
            assert mock_api.call_count <= max_calls, \
                f"Too many calls for n={n}: {mock_api.call_count} > {max_calls}"


# ==================== API INTERACTION TESTS ====================

class TestAPIInteraction:
    """Test proper interaction with the isBadVersion API."""
    
    def test_api_call_tracking(self):
        """Test that API calls are properly tracked."""
        n = 10
        first_bad = 5
        
        mock_api = MockBadVersionAPI(first_bad)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(n)
            
            assert result == first_bad
            assert mock_api.call_count > 0, "Should make at least one API call"
            assert len(mock_api.call_history) == mock_api.call_count
            assert all(1 <= v <= n for v in mock_api.call_history), "All calls should be within valid range"
    
    def test_api_call_minimization(self):
        """Test that API calls are minimized."""
        test_cases = [
            (8, 1), (8, 4), (8, 8),    # Power of 2
            (7, 1), (7, 4), (7, 7),    # Not power of 2
            (15, 1), (15, 8), (15, 15), # Larger range
        ]
        
        for n, first_bad in test_cases:
            mock_api = MockBadVersionAPI(first_bad)
            
            with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
                result = first_bad_version(n)
                
                assert result == first_bad
                
                # Should use roughly log2(n) calls
                theoretical_min = math.ceil(math.log2(n))
                assert mock_api.call_count <= theoretical_min + 2, \
                    f"Too many API calls for n={n}, first_bad={first_bad}: {mock_api.call_count}"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"])
