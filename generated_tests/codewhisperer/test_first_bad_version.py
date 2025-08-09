import pytest
from unittest.mock import patch
from leetcode_problems.first_bad_version import first_bad_version, first_bad_version_alternative, is_bad_version


class TestFirstBadVersion:
    """Test suite for the first_bad_version function with comprehensive coverage."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.api_call_count = 0
    
    def mock_is_bad_version(self, bad_version):
        """Create a mock isBadVersion function for testing."""
        def _is_bad_version(version):
            self.api_call_count += 1
            return version >= bad_version
        return _is_bad_version
    
    # Basic functionality tests
    def test_single_version_bad(self):
        """Test when there's only one version and it's bad."""
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(1)):
            self.api_call_count = 0
            result = first_bad_version(1)
            assert result == 1
            assert self.api_call_count <= 1
    
    def test_single_version_good(self):
        """Test when there's only one version and it's good (edge case)."""
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(2)):
            self.api_call_count = 0
            result = first_bad_version(1)
            assert result == 1
    
    def test_first_version_is_bad(self):
        """Test when the first version is the bad one."""
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(1)):
            self.api_call_count = 0
            result = first_bad_version(5)
            assert result == 1
            assert self.api_call_count <= 3
    
    def test_last_version_is_bad(self):
        """Test when the last version is the first bad one."""
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(5)):
            self.api_call_count = 0
            result = first_bad_version(5)
            assert result == 5
            assert self.api_call_count <= 3
    
    def test_middle_version_is_bad(self):
        """Test when a middle version is the first bad one."""
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(3)):
            self.api_call_count = 0
            result = first_bad_version(5)
            assert result == 3
            assert self.api_call_count <= 3
    
    def test_leetcode_examples(self):
        """Test the official LeetCode examples."""
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(4)):
            self.api_call_count = 0
            result = first_bad_version(5)
            assert result == 4
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(1)):
            self.api_call_count = 0
            result = first_bad_version(1)
            assert result == 1
    
    def test_two_versions_first_bad(self):
        """Test with two versions where first is bad."""
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(1)):
            self.api_call_count = 0
            result = first_bad_version(2)
            assert result == 1
            assert self.api_call_count <= 2
    
    def test_two_versions_second_bad(self):
        """Test with two versions where second is bad."""
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(2)):
            self.api_call_count = 0
            result = first_bad_version(2)
            assert result == 2
            assert self.api_call_count <= 2
    
    def test_large_range_early_bad(self):
        """Test with large range where bad version is early."""
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(10)):
            self.api_call_count = 0
            result = first_bad_version(1000)
            assert result == 10
            assert self.api_call_count <= 10
    
    def test_large_range_late_bad(self):
        """Test with large range where bad version is late."""
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(990)):
            self.api_call_count = 0
            result = first_bad_version(1000)
            assert result == 990
            assert self.api_call_count <= 10
    
    def test_power_of_two_boundaries(self):
        """Test with power of 2 boundaries."""
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(5)):
            self.api_call_count = 0
            result = first_bad_version(8)
            assert result == 5
            assert self.api_call_count <= 4
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(9)):
            self.api_call_count = 0
            result = first_bad_version(16)
            assert result == 9
            assert self.api_call_count <= 5
    
    def test_maximum_constraint_performance(self):
        """Test performance with maximum constraint values."""
        large_n = 1000000
        bad_version = 500000
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(bad_version)):
            self.api_call_count = 0
            result = first_bad_version(large_n)
            assert result == bad_version
            assert self.api_call_count <= 21
    
    def test_worst_case_api_calls(self):
        """Test worst-case scenario for API calls."""
        n = 100
        for bad_version in [1, n//4, n//2, 3*n//4, n]:
            with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(bad_version)):
                self.api_call_count = 0
                result = first_bad_version(n)
                assert result == bad_version
                assert self.api_call_count <= 7
    
    def test_binary_search_efficiency(self):
        """Test that binary search is actually being used efficiently."""
        n = 1000
        bad_version = 500
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(bad_version)):
            self.api_call_count = 0
            result = first_bad_version(n)
            assert result == bad_version
            assert self.api_call_count <= 10
            assert self.api_call_count < bad_version / 10
    
    def test_left_right_pointer_movement(self):
        """Test left and right pointer movement in binary search."""
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(7)):
            self.api_call_count = 0
            result = first_bad_version(10)
            assert result == 7
    
    def test_mid_calculation_no_overflow(self):
        """Test that mid calculation avoids overflow."""
        large_n = 2**30
        bad_version = large_n // 2
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(bad_version)):
            self.api_call_count = 0
            result = first_bad_version(large_n)
            assert result == bad_version
            assert self.api_call_count <= 31
    
    def test_boundary_conditions_binary_search(self):
        """Test boundary conditions in binary search."""
        test_cases = [
            (10, 1), (10, 2), (10, 9), (10, 10), (10, 5)
        ]
        
        for n, bad_version in test_cases:
            with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(bad_version)):
                self.api_call_count = 0
                result = first_bad_version(n)
                assert result == bad_version
    
    def test_comprehensive_scenarios(self):
        """Test comprehensive matrix of scenarios."""
        test_cases = [
            (1, 1), (2, 1), (2, 2), (3, 1), (3, 2), (3, 3),
            (5, 1), (5, 3), (5, 5), (100, 1), (100, 50), (100, 100)
        ]
        
        for n, bad_version in test_cases:
            with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(bad_version)):
                self.api_call_count = 0
                result = first_bad_version(n)
                assert result == bad_version
                expected_max_calls = max(1, int(n.bit_length()))
                assert self.api_call_count <= expected_max_calls + 2


class TestFirstBadVersionAlternative:
    """Test suite for the alternative implementation."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.api_call_count = 0
    
    def mock_is_bad_version(self, bad_version):
        """Create a mock isBadVersion function for testing."""
        def _is_bad_version(version):
            self.api_call_count += 1
            return version >= bad_version
        return _is_bad_version
    
    def test_alternative_basic_functionality(self):
        """Test basic functionality of alternative implementation."""
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(4)):
            result = first_bad_version_alternative(5)
            assert result == 4
    
    def test_alternative_edge_cases(self):
        """Test edge cases for alternative implementation."""
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(1)):
            result = first_bad_version_alternative(1)
            assert result == 1
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(1)):
            result = first_bad_version_alternative(10)
            assert result == 1
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(10)):
            result = first_bad_version_alternative(10)
            assert result == 10
    
    def test_comparison_with_main_implementation(self):
        """Test that alternative gives same results as main implementation."""
        test_cases = [(5, 1), (5, 3), (5, 5), (10, 4), (100, 50)]
        
        for n, bad_version in test_cases:
            with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(bad_version)):
                result_main = first_bad_version(n)
                result_alt = first_bad_version_alternative(n)
                assert result_main == result_alt


class TestPerformanceComparison:
    """Performance comparison and stress tests."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.api_call_count = 0
    
    def mock_is_bad_version(self, bad_version):
        """Create a mock isBadVersion function for testing."""
        def _is_bad_version(version):
            self.api_call_count += 1
            return version >= bad_version
        return _is_bad_version
    
    @pytest.mark.performance
    def test_large_scale_performance(self):
        """Test performance with large scale inputs."""
        import time
        
        large_n = 10**6
        bad_version = large_n // 2
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(bad_version)):
            self.api_call_count = 0
            start_time = time.time()
            result = first_bad_version(large_n)
            end_time = time.time()
            
            assert result == bad_version
            assert end_time - start_time < 0.1
            assert self.api_call_count <= 21
    
    @pytest.mark.performance
    def test_worst_case_performance(self):
        """Test worst-case performance scenarios."""
        import time
        
        test_cases = [
            (10**5, 1), (10**5, 10**5), (10**5, 50000)
        ]
        
        for n, bad_version in test_cases:
            with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(bad_version)):
                self.api_call_count = 0
                start_time = time.time()
                result = first_bad_version(n)
                end_time = time.time()
                
                assert result == bad_version
                assert end_time - start_time < 0.1
                assert self.api_call_count <= 18
    
    @pytest.mark.performance
    def test_api_call_efficiency(self):
        """Test that API calls are minimized across different scenarios."""
        n = 1000
        positions = [1, 10, 100, 250, 500, 750, 900, 999, 1000]
        
        for bad_version in positions:
            with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(bad_version)):
                self.api_call_count = 0
                result = first_bad_version(n)
                
                assert result == bad_version
                assert self.api_call_count <= 12


class TestEdgeCasesAndRobustness:
    """Test edge cases and robustness."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.api_call_count = 0
    
    def mock_is_bad_version(self, bad_version):
        """Create a mock isBadVersion function for testing."""
        def _is_bad_version(version):
            self.api_call_count += 1
            return version >= bad_version
        return _is_bad_version
    
    def test_minimum_constraints(self):
        """Test minimum constraint values."""
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(1)):
            result = first_bad_version(1)
            assert result == 1
    
    def test_sequential_versions(self):
        """Test sequential bad versions."""
        for n in [5, 10, 20]:
            for bad_start in range(1, n + 1):
                with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(bad_start)):
                    result = first_bad_version(n)
                    assert result == bad_start
    
    def test_binary_search_correctness(self):
        """Test binary search correctness properties."""
        n = 50
        bad_version = 25
        
        with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(bad_version)):
            result = first_bad_version(n)
            assert result == bad_version
            
            mock_func = self.mock_is_bad_version(bad_version)
            for v in range(1, result):
                assert not mock_func(v)
            for v in range(result, n + 1):
                assert mock_func(v)
    
    def test_off_by_one_prevention(self):
        """Test prevention of off-by-one errors."""
        test_cases = [
            (2, 1), (2, 2), (3, 2), (4, 2), (4, 3)
        ]
        
        for n, bad_version in test_cases:
            with patch('leetcode_problems.first_bad_version.is_bad_version', self.mock_is_bad_version(bad_version)):
                result = first_bad_version(n)
                assert result == bad_version


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])