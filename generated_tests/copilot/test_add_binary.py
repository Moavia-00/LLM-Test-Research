import pytest
from leetcode_problems.add_binary import Solution

# test_add_binary.py


@pytest.fixture
def solution():
    return Solution()

@pytest.mark.parametrize(
    "a, b, expected",
    [
        ("11", "1", "100"),                # Example 1
        ("1010", "1011", "10101"),         # Example 2
        ("0", "0", "0"),                   # Both zeros
        ("1", "0", "1"),                   # Single digit, one zero
        ("0", "1", "1"),                   # Single digit, one zero
        ("1", "1", "10"),                  # Single digit, both one
        ("111", "111", "1110"),            # Both all ones
        ("101010", "010101", "111111"),    # Alternating bits
        ("100", "110010", "110110"),       # Different lengths
        ("110010", "100", "110110"),       # Different lengths, reversed
        ("0000", "0000", "0"),             # All zeros, multi-digit
        ("0001", "0001", "10"),            # Leading zeros
        ("1111111111", "1", "10000000000"),# Carry all the way
        ("1"*1000, "1", "1" + "0"*1000),   # Large input, carry all the way
        ("0"*1000, "1", "1"),              # Large input, all zeros
        ("1"*500, "1"*500, "1" + "0"*500), # Large, both all ones
    ]
)
def test_add_binary_various_cases(solution, a, b, expected):
    assert solution.addBinary(a, b) == expected

def test_add_binary_empty_string_raises(solution):
    with pytest.raises(IndexError):
        solution.addBinary("", "1")
    with pytest.raises(IndexError):
        solution.addBinary("1", "")
    with pytest.raises(IndexError):
        solution.addBinary("", "")

@pytest.mark.parametrize(
    "a, b",
    [
        (None, "1"),
        ("1", None),
        (None, None),
        (1, "1"),
        ("1", 1),
        ([], "1"),
        ("1", {}),
    ]
)
def test_add_binary_invalid_types_raises(solution, a, b):
    with pytest.raises(TypeError):
        solution.addBinary(a, b)

def test_add_binary_performance_large_input(solution):
    a = "1" * 100000
    b = "1" * 100000
    # Should not take too long and should return '1' + '0'*100000
    result = solution.addBinary(a, b)
    assert result == "1" + "0" * 100000

def test_add_binary_leading_zeros_trimmed(solution):
    s = Solution()
    assert s.addBinary("0000101", "0001") == "110"

def test_add_binary_no_side_effects(solution):
    a = "101"
    b = "11"
    solution.addBinary(a, b)
    assert a == "101"
    assert b == "11"