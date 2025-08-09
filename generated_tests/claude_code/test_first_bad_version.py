import pytest
import time
from unittest.mock import patch
from leetcode_problems.first_bad_version import first_bad_version, first_bad_version_alternative, is_bad_version


class MockBadVersionAPI:
    """Mock implementation of the isBadVersion API for testing"""
    
    def __init__(self, first_bad_version: int):
        """
        Initialize mock API with the first bad version.
        
        Args:
            first_bad_version: The version number where bad versions start
        """
        self.first_bad_version = first_bad_version
        self.call_count = 0
    
    def is_bad_version(self, version: int) -> bool:
        """
        Mock API that returns True for versions >= first_bad_version.
        
        Args:
            version: Version number to check
            
        Returns:
            True if version is bad, False otherwise
        """
        self.call_count += 1
        return version >= self.first_bad_version
    
    def reset_call_count(self):
        """Reset the API call counter"""
        self.call_count = 0


class TestFirstBadVersionBasic:
    """Test basic functionality of first_bad_version function"""
    
    def test_basic_example_from_leetcode(self):
        """Test the basic example from LeetCode problem"""
        mock_api = MockBadVersionAPI(4)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(5)
            assert result == 4
    
    def test_single_version_bad(self):
        """Test when there's only one version and it's bad"""
        mock_api = MockBadVersionAPI(1)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(1)
            assert result == 1
    
    def test_first_version_is_bad(self):
        """Test when the first version is the bad one"""
        mock_api = MockBadVersionAPI(1)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(10)
            assert result == 1
    
    def test_last_version_is_bad(self):
        """Test when only the last version is bad"""
        mock_api = MockBadVersionAPI(10)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(10)
            assert result == 10
    
    def test_middle_version_is_first_bad(self):
        """Test when the first bad version is in the middle"""
        mock_api = MockBadVersionAPI(5)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(10)
            assert result == 5


class TestFirstBadVersionEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def test_two_versions_first_bad(self):
        """Test with two versions where first is bad"""
        mock_api = MockBadVersionAPI(1)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(2)
            assert result == 1
    
    def test_two_versions_second_bad(self):
        """Test with two versions where second is bad"""
        mock_api = MockBadVersionAPI(2)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(2)
            assert result == 2
    
    def test_three_versions_scenarios(self):
        """Test all scenarios with three versions"""
        # First version is bad
        mock_api = MockBadVersionAPI(1)
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(3)
            assert result == 1
        
        # Second version is bad
        mock_api = MockBadVersionAPI(2)
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(3)
            assert result == 2
        
        # Third version is bad
        mock_api = MockBadVersionAPI(3)
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(3)
            assert result == 3
    
    def test_large_range_first_bad(self):
        """Test with large range where first version is bad"""
        mock_api = MockBadVersionAPI(1)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(1000000)
            assert result == 1
    
    def test_large_range_last_bad(self):
        """Test with large range where last version is bad"""
        n = 1000000
        mock_api = MockBadVersionAPI(n)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(n)
            assert result == n
    
    def test_power_of_two_boundaries(self):
        """Test with powers of 2 to check binary search edge cases"""
        test_cases = [
            (16, 8),   # Middle of power of 2
            (16, 1),   # First in power of 2
            (16, 16),  # Last in power of 2
            (32, 17),  # Just after middle
            (64, 32),  # Exact middle
        ]
        
        for n, first_bad in test_cases:
            mock_api = MockBadVersionAPI(first_bad)
            with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
                result = first_bad_version(n)
                assert result == first_bad, f"Failed for n={n}, first_bad={first_bad}"


class TestFirstBadVersionAlternative:
    """Test alternative implementation of first_bad_version"""
    
    def test_alternative_basic_functionality(self):
        """Test basic functionality of alternative implementation"""
        mock_api = MockBadVersionAPI(4)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version_alternative(5)
            assert result == 4
    
    def test_alternative_edge_cases(self):
        """Test edge cases with alternative implementation"""
        # Single version
        mock_api = MockBadVersionAPI(1)
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version_alternative(1)
            assert result == 1
        
        # First version bad
        mock_api = MockBadVersionAPI(1)
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version_alternative(10)
            assert result == 1
        
        # Last version bad
        mock_api = MockBadVersionAPI(10)
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version_alternative(10)
            assert result == 10
    
    def test_alternative_with_various_positions(self):
        """Test alternative implementation with various first bad positions"""
        n = 100
        test_positions = [1, 10, 25, 50, 75, 99, 100]
        
        for first_bad in test_positions:
            mock_api = MockBadVersionAPI(first_bad)
            with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
                result = first_bad_version_alternative(n)
                assert result == first_bad, f"Failed for first_bad={first_bad}"


class TestImplementationConsistency:
    """Test consistency between both implementations"""
    
    def test_implementations_produce_same_results(self):
        """Test that both implementations produce same results"""
        test_cases = [
            (1, 1),
            (2, 1),
            (2, 2),
            (5, 4),
            (10, 1),
            (10, 5),
            (10, 10),
            (100, 50),
            (1000, 1),
            (1000, 999),
        ]
        
        for n, first_bad in test_cases:
            mock_api = MockBadVersionAPI(first_bad)
            
            with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
                result1 = first_bad_version(n)
                mock_api.reset_call_count()  # Reset for fair comparison
                result2 = first_bad_version_alternative(n)
                
                assert result1 == result2, f"Inconsistent results for n={n}, first_bad={first_bad}"
                assert result1 == first_bad, f"Wrong result for n={n}, first_bad={first_bad}"
    
    def test_systematic_consistency_check(self):
        """Systematic consistency check across range of inputs"""
        for n in [1, 2, 3, 5, 8, 10, 16, 32, 50, 100]:
            for first_bad in range(1, n + 1):
                mock_api = MockBadVersionAPI(first_bad)
                
                with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
                    result1 = first_bad_version(n)
                    mock_api.reset_call_count()
                    result2 = first_bad_version_alternative(n)
                    
                    assert result1 == result2 == first_bad, \
                        f"Failed for n={n}, first_bad={first_bad}: got {result1}, {result2}"


class TestFirstBadVersionPerformance:
    """Test performance characteristics and API call efficiency"""
    
    def test_api_call_count_logarithmic(self):
        """Test that API calls are logarithmic in nature"""
        import math
        
        test_cases = [
            (16, 8),
            (32, 16),
            (64, 32),
            (128, 64),
            (256, 128),
            (1000, 500),
        ]
        
        for n, first_bad in test_cases:
            mock_api = MockBadVersionAPI(first_bad)
            
            with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
                result = first_bad_version(n)
                
                # API calls should be O(log n)
                max_expected_calls = math.ceil(math.log2(n)) + 2  # +2 for safety margin
                assert mock_api.call_count <= max_expected_calls, \
                    f"Too many API calls: {mock_api.call_count} > {max_expected_calls} for n={n}"
                assert result == first_bad
    
    def test_worst_case_performance(self):
        """Test worst-case scenarios for API calls"""
        import math
        
        # Worst case might be when first bad is at the end
        n = 1024
        first_bad = n
        mock_api = MockBadVersionAPI(first_bad)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(n)
            
            max_expected_calls = math.ceil(math.log2(n)) + 1
            assert mock_api.call_count <= max_expected_calls
            assert result == first_bad
    
    def test_best_case_performance(self):
        """Test best-case scenarios for API calls"""
        # Best case might be when first bad is at the beginning
        n = 1024
        first_bad = 1
        mock_api = MockBadVersionAPI(first_bad)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(n)
            
            # Should still be logarithmic
            assert mock_api.call_count <= 15  # log2(1024) ≈ 10, plus margin
            assert result == first_bad
    
    def test_large_range_performance(self):
        """Test performance with very large ranges"""
        n = 2**20  # About 1 million
        first_bad = n // 2
        mock_api = MockBadVersionAPI(first_bad)
        
        start_time = time.time()
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(n)
        end_time = time.time()
        
        # Should complete very quickly due to O(log n) complexity
        assert end_time - start_time < 0.01  # Should be nearly instantaneous
        assert result == first_bad
        assert mock_api.call_count <= 25  # log2(2^20) = 20, plus margin


class TestFirstBadVersionBinarySearchCorrectness:
    """Test binary search algorithm correctness"""
    
    def test_binary_search_invariants(self):
        """Test that binary search maintains its invariants"""
        class InvariantCheckingAPI(MockBadVersionAPI):
            def __init__(self, first_bad_version: int):
                super().__init__(first_bad_version)
                self.queries = []
            
            def is_bad_version(self, version: int) -> bool:
                result = super().is_bad_version(version)
                self.queries.append((version, result))
                return result
        
        n = 100
        first_bad = 50
        mock_api = InvariantCheckingAPI(first_bad)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(n)
        
        assert result == first_bad
        
        # Verify binary search pattern: queries should be roughly halving the search space
        queries = mock_api.queries
        assert len(queries) <= 10  # log2(100) ≈ 7, plus margin
        
        # First query should be around the middle
        first_query_version = queries[0][0]
        assert 25 <= first_query_version <= 75  # Should be in middle range
    
    def test_mid_calculation_overflow_safety(self):
        """Test that mid calculation avoids integer overflow"""
        # Test with large values close to 2^31 - 1
        n = 2**30
        first_bad = n - 1000
        mock_api = MockBadVersionAPI(first_bad)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(n)
            assert result == first_bad
    
    def test_boundary_convergence(self):
        """Test that binary search correctly converges to boundaries"""
        class ConvergenceTrackingAPI(MockBadVersionAPI):
            def __init__(self, first_bad_version: int):
                super().__init__(first_bad_version)
                self.left_right_progression = []
        
        # We'll need to track left/right progression in the actual algorithm
        # For now, just test the final result is correct
        test_cases = [
            (100, 1),    # Boundary: very beginning
            (100, 2),    # Just after beginning
            (100, 99),   # Just before end
            (100, 100),  # Boundary: very end
        ]
        
        for n, first_bad in test_cases:
            mock_api = MockBadVersionAPI(first_bad)
            with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
                result = first_bad_version(n)
                assert result == first_bad


class TestFirstBadVersionErrorHandling:
    """Test error handling and edge cases"""
    
    def test_invalid_n_values(self):
        """Test behavior with invalid n values"""
        # Test with n = 0 (though constraints say n >= 1)
        mock_api = MockBadVersionAPI(1)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            # The function might crash or return unexpected result
            try:
                result = first_bad_version(0)
                # If it doesn't crash, result should be reasonable
                assert isinstance(result, int)
            except (ValueError, IndexError):
                # It's acceptable to raise an exception for invalid input
                pass
    
    def test_api_exception_handling(self):
        """Test behavior when API raises exceptions"""
        def failing_api(version):
            raise RuntimeError("API is down")
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=failing_api):
            with pytest.raises(RuntimeError):
                first_bad_version(10)
    
    def test_api_invalid_responses(self):
        """Test behavior with invalid API responses"""
        def invalid_api(version):
            return "not a boolean"  # Invalid response type
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=invalid_api):
            # The function might work anyway due to Python's truthy evaluation
            # or it might fail - either is acceptable
            try:
                result = first_bad_version(5)
                assert isinstance(result, int)
            except (TypeError, ValueError):
                pass
    
    def test_constraint_boundaries(self):
        """Test with constraint boundary values"""
        # Test with maximum constraint value (2^31 - 1)
        max_n = 2**31 - 1
        mock_api = MockBadVersionAPI(max_n)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            # This might be slow or cause issues, but should not crash
            try:
                result = first_bad_version(max_n)
                assert result == max_n
            except (MemoryError, OverflowError):
                # Acceptable for very large values
                pass


class TestFirstBadVersionMathematicalProperties:
    """Test mathematical properties of the binary search"""
    
    def test_monotonicity_property(self):
        """Test that the bad version property is monotonic"""
        # If version X is bad, then all versions >= X should be bad
        # This is tested implicitly by our MockBadVersionAPI
        
        n = 50
        first_bad = 25
        mock_api = MockBadVersionAPI(first_bad)
        
        # Verify monotonicity of our mock API
        for version in range(1, n + 1):
            expected = version >= first_bad
            actual = mock_api.is_bad_version(version)
            assert actual == expected, f"Monotonicity violated at version {version}"
        
        mock_api.reset_call_count()
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(n)
            assert result == first_bad
    
    def test_search_space_reduction(self):
        """Test that search space is reduced by approximately half each iteration"""
        class SearchSpaceTracker(MockBadVersionAPI):
            def __init__(self, first_bad_version: int):
                super().__init__(first_bad_version)
                self.query_sequence = []
            
            def is_bad_version(self, version: int) -> bool:
                result = super().is_bad_version(version)
                self.query_sequence.append(version)
                return result
        
        n = 1000
        first_bad = 500
        tracker = SearchSpaceTracker(first_bad)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=tracker.is_bad_version):
            result = first_bad_version(n)
        
        assert result == first_bad
        
        # Check that queries roughly follow binary search pattern
        queries = tracker.query_sequence
        assert len(queries) <= 12  # log2(1000) ≈ 10, plus margin
        
        # First query should be around middle
        assert 300 <= queries[0] <= 700


# Parametrized tests for systematic coverage
class TestFirstBadVersionParametrized:
    """Parametrized tests for systematic coverage"""
    
    @pytest.mark.parametrize("n,first_bad", [
        (1, 1),
        (2, 1),
        (2, 2),
        (3, 1),
        (3, 2),
        (3, 3),
        (5, 4),
        (10, 1),
        (10, 5),
        (10, 10),
        (100, 50),
        (1000, 1),
        (1000, 500),
        (1000, 999),
    ])
    def test_various_scenarios_systematically(self, n, first_bad):
        """Test various scenarios systematically using parametrization"""
        mock_api = MockBadVersionAPI(first_bad)
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
            result = first_bad_version(n)
            assert result == first_bad
    
    @pytest.mark.parametrize("implementation", [
        first_bad_version,
        first_bad_version_alternative
    ])
    def test_both_implementations_systematically(self, implementation):
        """Test both implementations with same test cases"""
        test_cases = [(5, 4), (10, 1), (10, 10), (100, 50)]
        
        for n, first_bad in test_cases:
            mock_api = MockBadVersionAPI(first_bad)
            
            with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
                result = implementation(n)
                assert result == first_bad
    
    @pytest.mark.parametrize("n", [1, 2, 4, 8, 16, 32, 64, 128, 256])
    def test_powers_of_two_systematically(self, n):
        """Test powers of 2 systematically"""
        # Test first, middle, and last positions
        test_positions = [1, n // 2 if n > 1 else 1, n]
        
        for first_bad in test_positions:
            mock_api = MockBadVersionAPI(first_bad)
            
            with patch('leetcode_problems.first_bad_version.is_bad_version', side_effect=mock_api.is_bad_version):
                result = first_bad_version(n)
                assert result == first_bad