"""
Coding Problems Bank

A collection of coding challenges with test cases used to evaluate
LLM coding capabilities. Each problem includes a prompt, difficulty level,
category, and automated test cases.
"""

PROBLEMS = [
    {
        "id": "two_sum",
        "title": "Two Sum",
        "difficulty": "Easy",
        "category": "Arrays",
        "prompt": (
            "Write a Python function called `two_sum(nums, target)` that takes a list "
            "of integers `nums` and an integer `target`, and returns a list of two indices "
            "such that the numbers at those indices add up to `target`. "
            "Assume each input has exactly one solution and you may not use the same element twice. "
            "Return the indices in ascending order."
        ),
        "function_name": "two_sum",
        "test_cases": [
            {"input": {"nums": [2, 7, 11, 15], "target": 9}, "expected": [0, 1]},
            {"input": {"nums": [3, 2, 4], "target": 6}, "expected": [1, 2]},
            {"input": {"nums": [3, 3], "target": 6}, "expected": [0, 1]},
            {"input": {"nums": [1, 5, 3, 7, 2], "target": 9}, "expected": [1, 3]},
            {"input": {"nums": [-1, -2, -3, -4, -5], "target": -8}, "expected": [2, 4]},
        ],
    },
    {
        "id": "reverse_string",
        "title": "Reverse String",
        "difficulty": "Easy",
        "category": "Strings",
        "prompt": (
            "Write a Python function called `reverse_string(s)` that takes a string `s` "
            "and returns the string reversed. Do not use Python's built-in reverse or slicing."
        ),
        "function_name": "reverse_string",
        "test_cases": [
            {"input": {"s": "hello"}, "expected": "olleh"},
            {"input": {"s": "Python"}, "expected": "nohtyP"},
            {"input": {"s": ""}, "expected": ""},
            {"input": {"s": "a"}, "expected": "a"},
            {"input": {"s": "racecar"}, "expected": "racecar"},
        ],
    },
    {
        "id": "fibonacci",
        "title": "Fibonacci Number",
        "difficulty": "Easy",
        "category": "Recursion",
        "prompt": (
            "Write a Python function called `fibonacci(n)` that returns the nth Fibonacci number. "
            "The Fibonacci sequence starts with F(0) = 0, F(1) = 1, and each subsequent number "
            "is the sum of the two preceding ones. The function should handle n >= 0."
        ),
        "function_name": "fibonacci",
        "test_cases": [
            {"input": {"n": 0}, "expected": 0},
            {"input": {"n": 1}, "expected": 1},
            {"input": {"n": 5}, "expected": 5},
            {"input": {"n": 10}, "expected": 55},
            {"input": {"n": 20}, "expected": 6765},
        ],
    },
    {
        "id": "valid_parentheses",
        "title": "Valid Parentheses",
        "difficulty": "Easy",
        "category": "Stacks",
        "prompt": (
            "Write a Python function called `is_valid(s)` that takes a string `s` containing "
            "only the characters '(', ')', '{', '}', '[' and ']', and returns True if the "
            "input string has valid matching brackets, False otherwise."
        ),
        "function_name": "is_valid",
        "test_cases": [
            {"input": {"s": "()"}, "expected": True},
            {"input": {"s": "()[]{}"}, "expected": True},
            {"input": {"s": "(]"}, "expected": False},
            {"input": {"s": "([)]"}, "expected": False},
            {"input": {"s": "{[]}"}, "expected": True},
            {"input": {"s": ""}, "expected": True},
        ],
    },
    {
        "id": "max_subarray",
        "title": "Maximum Subarray Sum",
        "difficulty": "Medium",
        "category": "Dynamic Programming",
        "prompt": (
            "Write a Python function called `max_subarray(nums)` that takes a list of integers "
            "and returns the largest sum of any contiguous subarray. "
            "The list will have at least one element."
        ),
        "function_name": "max_subarray",
        "test_cases": [
            {"input": {"nums": [-2, 1, -3, 4, -1, 2, 1, -5, 4]}, "expected": 6},
            {"input": {"nums": [1]}, "expected": 1},
            {"input": {"nums": [5, 4, -1, 7, 8]}, "expected": 23},
            {"input": {"nums": [-1, -2, -3]}, "expected": -1},
            {"input": {"nums": [0, -3, 5, -2, 1, 3]}, "expected": 7},
        ],
    },
    {
        "id": "merge_sorted",
        "title": "Merge Two Sorted Lists",
        "difficulty": "Easy",
        "category": "Arrays",
        "prompt": (
            "Write a Python function called `merge_sorted(list1, list2)` that takes two "
            "sorted lists of integers and returns a single sorted list containing all elements "
            "from both lists."
        ),
        "function_name": "merge_sorted",
        "test_cases": [
            {"input": {"list1": [1, 3, 5], "list2": [2, 4, 6]}, "expected": [1, 2, 3, 4, 5, 6]},
            {"input": {"list1": [], "list2": [1, 2, 3]}, "expected": [1, 2, 3]},
            {"input": {"list1": [1], "list2": []}, "expected": [1]},
            {"input": {"list1": [1, 1, 1], "list2": [1, 1]}, "expected": [1, 1, 1, 1, 1]},
            {"input": {"list1": [-3, -1, 0], "list2": [-2, 2, 4]}, "expected": [-3, -2, -1, 0, 2, 4]},
        ],
    },
    {
        "id": "count_words",
        "title": "Word Frequency Counter",
        "difficulty": "Easy",
        "category": "Hash Maps",
        "prompt": (
            "Write a Python function called `count_words(text)` that takes a string of text "
            "and returns a dictionary where keys are lowercase words and values are their "
            "frequency counts. Remove all punctuation and convert to lowercase."
        ),
        "function_name": "count_words",
        "test_cases": [
            {
                "input": {"text": "the cat sat on the mat"},
                "expected": {"the": 2, "cat": 1, "sat": 1, "on": 1, "mat": 1},
            },
            {
                "input": {"text": "Hello, hello! HELLO."},
                "expected": {"hello": 3},
            },
            {"input": {"text": ""}, "expected": {}},
            {
                "input": {"text": "one"},
                "expected": {"one": 1},
            },
        ],
    },
    {
        "id": "binary_search",
        "title": "Binary Search",
        "difficulty": "Easy",
        "category": "Search",
        "prompt": (
            "Write a Python function called `binary_search(nums, target)` that takes a sorted "
            "list of integers and a target integer, and returns the index of the target if found, "
            "or -1 if not found. Implement it using binary search algorithm."
        ),
        "function_name": "binary_search",
        "test_cases": [
            {"input": {"nums": [1, 3, 5, 7, 9], "target": 5}, "expected": 2},
            {"input": {"nums": [1, 3, 5, 7, 9], "target": 1}, "expected": 0},
            {"input": {"nums": [1, 3, 5, 7, 9], "target": 9}, "expected": 4},
            {"input": {"nums": [1, 3, 5, 7, 9], "target": 4}, "expected": -1},
            {"input": {"nums": [], "target": 1}, "expected": -1},
        ],
    },
    {
        "id": "flatten_list",
        "title": "Flatten Nested List",
        "difficulty": "Medium",
        "category": "Recursion",
        "prompt": (
            "Write a Python function called `flatten(lst)` that takes a nested list "
            "(which can contain integers or other nested lists) and returns a flat list "
            "of all integers in order."
        ),
        "function_name": "flatten",
        "test_cases": [
            {"input": {"lst": [1, [2, 3], [4, [5, 6]]]}, "expected": [1, 2, 3, 4, 5, 6]},
            {"input": {"lst": [[1, 2], [3, 4]]}, "expected": [1, 2, 3, 4]},
            {"input": {"lst": [1, 2, 3]}, "expected": [1, 2, 3]},
            {"input": {"lst": []}, "expected": []},
            {"input": {"lst": [[[1]], [[2]], [[3]]]}, "expected": [1, 2, 3]},
        ],
    },
    {
        "id": "longest_common_prefix",
        "title": "Longest Common Prefix",
        "difficulty": "Medium",
        "category": "Strings",
        "prompt": (
            "Write a Python function called `longest_prefix(strs)` that takes a list of strings "
            "and returns the longest common prefix string among them. "
            "If there is no common prefix, return an empty string."
        ),
        "function_name": "longest_prefix",
        "test_cases": [
            {"input": {"strs": ["flower", "flow", "flight"]}, "expected": "fl"},
            {"input": {"strs": ["dog", "racecar", "car"]}, "expected": ""},
            {"input": {"strs": ["interspecies", "interstellar", "interstate"]}, "expected": "inters"},
            {"input": {"strs": ["a"]}, "expected": "a"},
            {"input": {"strs": ["", "abc"]}, "expected": ""},
        ],
    },
]
