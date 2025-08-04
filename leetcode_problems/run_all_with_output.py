#!/usr/bin/env python3
"""
Run all LeetCode problems with sample inputs to generate actual output
"""

import os
import sys
import traceback

def run_problem(filename):
    """Run a single problem file and capture its output"""
    print(f"=== Running {filename} ===")
    
    try:
        # Read and execute the file
        with open(filename, 'r') as f:
            code = f.read()
        
        # Create a local namespace for execution
        local_vars = {}
        exec(code, globals(), local_vars)
        
        # Try to find and call common function names with sample data
        test_cases = {
            'two_sum': ([2, 7, 11, 15], 9),
            'add_two_numbers': (None, None),  # Skip - needs ListNode
            'longest_substring_without_repeating': ("abcabcbb",),
            'find_median_sorted_arrays': ([1, 3], [2]),
            'longest_palindromic_substring': ("babad",),
            'zigzag_conversion': ("PAYPALISHIRING", 3),
            'reverse_integer': (123,),
            'string_to_integer': ("42",),
            'palindrome_number': (121,),
            'regular_expression_matching': ("aa", "a*"),
            'container_with_most_water': ([1,8,6,2,5,4,8,3,7],),
            'three_sum': ([-1,0,1,2,-1,-4],),
            'three_sum_closest': ([-1,2,1,-4], 1),
            'letter_combinations_phone_number': ("23",),
            'four_sum': ([1,0,-1,0,-2,2], 0),
            'remove_nth_node_from_end': (None, 2),  # Skip - needs ListNode
            'valid_parentheses': ("()[]{}",),
            'is_valid': ("()[]{}",),
            'generate_parentheses': (3,),
        }
        
        # Try to call functions
        function_called = False
        for func_name in local_vars:
            if callable(local_vars[func_name]) and not func_name.startswith('_'):
                try:
                    # Get test case for this function
                    if func_name in test_cases and test_cases[func_name][0] is not None:
                        args = test_cases[func_name]
                        result = local_vars[func_name](*args)
                        print(f"  {func_name}{args} = {result}")
                        function_called = True
                    else:
                        # Try with no arguments for simple functions
                        try:
                            result = local_vars[func_name]()
                            print(f"  {func_name}() = {result}")
                            function_called = True
                        except:
                            # Try with common single argument
                            try:
                                result = local_vars[func_name](1)
                                print(f"  {func_name}(1) = {result}")
                                function_called = True
                            except:
                                print(f"  {func_name} - function found but needs specific arguments")
                                function_called = True
                except Exception as e:
                    print(f"  {func_name} - error calling: {str(e)}")
                    function_called = True
        
        if not function_called:
            print("  No callable functions found or all need complex inputs")
        
    except Exception as e:
        print(f"  Error loading {filename}: {str(e)}")
    
    print()

def main():
    """Run all Python files in the current directory"""
    python_files = [f for f in os.listdir('.') if f.endswith('.py') and f not in ['__init__.py', 'test_leetcode.py', 'run_all_with_output.py']]
    python_files.sort()
    
    for filename in python_files:
        run_problem(filename)

if __name__ == "__main__":
    main()