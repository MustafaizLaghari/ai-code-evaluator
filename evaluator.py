"""
AI Code Evaluator Engine

Sends coding problems to LLMs, executes their solutions in a sandbox,
grades the output against test cases, and records detailed results.
"""

import re
import time
import traceback
from dataclasses import dataclass, field
from anthropic import Anthropic


@dataclass
class TestResult:
    """Result of a single test case execution."""
    test_input: dict
    expected: object
    actual: object = None
    passed: bool = False
    error: str = ""


@dataclass
class EvalResult:
    """Complete evaluation result for one problem."""
    problem_id: str
    problem_title: str
    difficulty: str
    category: str
    model: str
    generated_code: str = ""
    test_results: list = field(default_factory=list)
    tests_passed: int = 0
    tests_total: int = 0
    pass_rate: float = 0.0
    compile_error: str = ""
    latency_seconds: float = 0.0
    status: str = "pending"  # pending, success, partial, failed, error


def extract_python_code(response: str) -> str:
    """Extract Python code from an LLM response, handling markdown code blocks."""
    # Try to find code in ```python ... ``` blocks
    pattern = r"```python\s*\n(.*?)```"
    matches = re.findall(pattern, response, re.DOTALL)
    if matches:
        return matches[0].strip()

    # Try generic ``` blocks
    pattern = r"```\s*\n(.*?)```"
    matches = re.findall(pattern, response, re.DOTALL)
    if matches:
        return matches[0].strip()

    # If no code blocks, try to find function definition
    lines = response.split("\n")
    code_lines = []
    in_function = False
    for line in lines:
        if line.strip().startswith("def "):
            in_function = True
        if in_function:
            code_lines.append(line)

    if code_lines:
        return "\n".join(code_lines).strip()

    return response.strip()


def send_to_llm(problem: dict, api_key: str, model: str = "claude-sonnet-4-20250514") -> tuple[str, float]:
    """Send a coding problem to Claude and get the response."""
    client = Anthropic(api_key=api_key)

    prompt = f"""Solve this coding problem. Return ONLY the Python function, no explanations.

{problem['prompt']}

Requirements:
- The function must be named exactly: {problem['function_name']}
- Return only the function code, nothing else
- Do not include test cases or example usage
"""

    start = time.time()
    message = client.messages.create(
        model=model,
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )
    latency = time.time() - start

    return message.content[0].text, latency


def execute_and_test(code: str, problem: dict) -> list[TestResult]:
    """Execute generated code and run it against test cases."""
    results = []

    # Create isolated namespace and execute the code
    namespace = {}
    try:
        exec(code, namespace)
    except Exception as e:
        # If code doesn't compile, fail all tests
        for tc in problem["test_cases"]:
            results.append(TestResult(
                test_input=tc["input"],
                expected=tc["expected"],
                error=f"Compilation error: {str(e)}",
            ))
        return results

    func_name = problem["function_name"]
    if func_name not in namespace:
        for tc in problem["test_cases"]:
            results.append(TestResult(
                test_input=tc["input"],
                expected=tc["expected"],
                error=f"Function '{func_name}' not found in generated code",
            ))
        return results

    func = namespace[func_name]

    for tc in problem["test_cases"]:
        try:
            actual = func(**tc["input"])
            passed = actual == tc["expected"]
            results.append(TestResult(
                test_input=tc["input"],
                expected=tc["expected"],
                actual=actual,
                passed=passed,
            ))
        except Exception as e:
            results.append(TestResult(
                test_input=tc["input"],
                expected=tc["expected"],
                error=f"Runtime error: {str(e)}",
            ))

    return results


def evaluate_problem(problem: dict, api_key: str, model: str = "claude-sonnet-4-20250514") -> EvalResult:
    """Full evaluation: send to LLM → extract code → test → grade."""
    result = EvalResult(
        problem_id=problem["id"],
        problem_title=problem["title"],
        difficulty=problem["difficulty"],
        category=problem["category"],
        model=model,
        tests_total=len(problem["test_cases"]),
    )

    try:
        # Get LLM response
        raw_response, latency = send_to_llm(problem, api_key, model)
        result.latency_seconds = round(latency, 2)

        # Extract code
        code = extract_python_code(raw_response)
        result.generated_code = code

        # Run tests
        test_results = execute_and_test(code, problem)
        result.test_results = test_results
        result.tests_passed = sum(1 for t in test_results if t.passed)
        result.pass_rate = round(result.tests_passed / result.tests_total * 100, 1)

        if result.tests_passed == result.tests_total:
            result.status = "success"
        elif result.tests_passed > 0:
            result.status = "partial"
        else:
            result.status = "failed"

    except Exception as e:
        result.compile_error = str(e)
        result.status = "error"

    return result


def run_evaluation(problems: list[dict], api_key: str, model: str = "claude-sonnet-4-20250514",
                   progress_callback=None) -> list[EvalResult]:
    """Run evaluation across all problems."""
    results = []

    for i, problem in enumerate(problems):
        if progress_callback:
            progress_callback(i, len(problems), problem["title"])

        eval_result = evaluate_problem(problem, api_key, model)
        results.append(eval_result)

    return results
