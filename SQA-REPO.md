# Software Quality Assurance Project Report

## 1. Project Overview

For this project, our team worked on SLI-KUBE, an existing Python-based tool used to analyze Kubernetes configuration files for security issues. Our objective was to improve the project's software quality through fuzz testing, forensic logging, and continuous integration.

## 2. Fuzz Testing

We created a Python script named `fuzz.py` to automatically test 10 existing functions in the project.

Our testing included randomly generated strings, numeric values, empty values, and unexpected input types. We used these tests to investigate how the functions handled different inputs.

### Functions Tested

1. isValidUserName
2. isValidPasswordName
3. isValidKey
4. checkIfValidSecret
5. checkIfValidKeyValue
6. scanUserName
7. scanPasswords
8. scanKeys
9. checkIfWeirdYAML
10. checkIfValidHelm

### Test Results

- Total fuzz tests executed: 1,000
- Number of failures observed: 90 during the initial execution
- Bugs discovered: 2 input-validation defects affecting `checkIfWeirdYAML()` and `checkIfValidHelm()`

During our initial fuzz testing, we executed 1,000 test cases across 10 Python functions. The testing identified 90 exceptions involving two functions in `parser.py`.

These exceptions occurred when the functions received unexpected inputs such as `None`, integers, and booleans. Both functions attempted to perform membership checks on unsupported data types, resulting in `TypeError` exceptions.

We addressed these issues by adding input validation using `isinstance()` to check whether the input was a string before processing it. Unsupported input types now return `False` instead of causing an exception.

After implementing these changes, our latest GitHub Actions workflow completed successfully.

### Bugs Discovered

**Bug 1: checkIfWeirdYAML()**

- **Input:** Unexpected data types such as `None`, integers, and booleans.
- **Expected Behavior:** The function should handle unsupported inputs without causing an exception.
- **Actual Behavior:** The function raised a `TypeError` when performing a membership check on an unsupported data type.
- **Resolution:** Added input validation using `isinstance()` to verify that the input is a string before processing it.

**Bug 2: checkIfValidHelm()**

- **Input:** Unexpected data types such as `None`, integers, and booleans.
- **Expected Behavior:** The function should handle unsupported inputs without causing an exception.
- **Actual Behavior:** The function raised a `TypeError` when performing a membership check on an unsupported data type.
- **Resolution:** Added input validation using `isinstance()` to verify that the input is a string before processing it.

These two bugs demonstrated how fuzz testing can identify input-validation issues that might not be discovered through normal testing.

## 3. Forensic Logging

We implemented forensic logging to monitor the execution of 10 functions in the project.

We used Python's `logging` module to record function execution, timestamps, execution duration, and exceptions.

This allowed us to better understand how the code behaved during testing and provided information that could help with debugging.

## 4. Continuous Integration

We configured GitHub Actions to automatically execute software quality assurance checks whenever changes were pushed to our repository.

Our CI workflow performs the following activities:

- Checks out the project code
- Configures Python
- Installs required dependencies
- Checks Python syntax
- Runs fuzz testing
- Runs existing tests
- Uploads generated test artifacts

### CI Results

During our initial execution, the workflow failed because `fuzz.py` detected 90 exceptions across 1,000 test cases. These exceptions occurred in `checkIfWeirdYAML()` and `checkIfValidHelm()` due to unexpected input types.

After identifying these issues, we modified both functions to validate their inputs before performing membership checks. We then committed and pushed the updated code to GitHub, which automatically triggered another workflow execution.

Our latest GitHub Actions run (#3) completed successfully on November 4, 2026, in approximately 25 seconds. The workflow also generated one artifact containing test evidence.

This demonstrated how continuous integration can automatically detect problems, verify code changes, and provide feedback throughout the development process.

### Fuzz Testing Evidence

We collected the results of our fuzz testing in `SQA_EVIDENCE`. The initial execution identified 90 exceptions across 1,000 test cases, which helped us identify input-validation issues in two functions.

The following files provide evidence of our testing:

- [Initial Fuzz Execution](SQA_EVIDENCE/fuzz_execution.png)
- [Initial Fuzz Results](SQA_EVIDENCE/fuzz_results_before_fix.json)
- [Updated Fuzz Results](SQA_EVIDENCE/fuzz_results.json)

### Forensic Logging Evidence

We used Python's `logging` module to record function execution, timestamps, execution duration, and exceptions. The generated logs provided information about how our functions behaved during testing.

The following files demonstrate our implementation:

- [Forensic Logging Screenshot](SQA_EVIDENCE/forensics_execution.png)
- [Complete Forensic Execution Log](SQA_EVIDENCE/forensics_execution_full.log)

### Continuous Integration Evidence

We collected screenshots of our GitHub Actions workflow to demonstrate how automated testing detected issues and verified our changes.

The following files provide evidence of our continuous integration:

- [Initial Failed Workflow](SQA_EVIDENCE/ci_failed.png)
- [Successful Workflow](SQA_EVIDENCE/ci_success.png)

## 5. Challenges Encountered

One of the main challenges we encountered was handling unexpected input types during fuzz testing. During our first execution, `fuzz.py` identified 90 exceptions involving two functions in `parser.py`. These functions expected strings but received values such as `None`, integers, and booleans, which caused `TypeError` exceptions.

To address this, we added input validation using `isinstance()` to check the input type before processing it. This allowed the functions to handle unsupported inputs without crashing.

Another challenge was integrating our fuzz testing into GitHub Actions. Our initial workflow failed because the fuzz testing script returned a nonzero exit code when exceptions were discovered. We used the workflow logs to identify the failing functions, make the necessary changes, and run the tests again.

We also had to understand how to integrate forensic logging into an existing codebase without changing the original functionality. Using Python's `logging` module helped us record function execution, timestamps, execution times, and exceptions.

Overall, these challenges helped us better understand how fuzz testing, forensic logging, and continuous integration can work together to identify and resolve software quality issues.

## 6. Lessons Learned

Through this project, we gained experience applying software quality assurance techniques to an existing Python codebase.

Fuzz testing helped us understand how automated input generation can expose unexpected behavior that normal testing might overlook.

Forensic logging demonstrated how execution records can help developers understand failures and investigate problems.

Continuous integration showed us how automated tests can be incorporated into the development process to help catch problems whenever the code changes.

Overall, this project helped us understand how these three techniques can work together to improve software quality.

## 7. Conclusion

We integrated fuzz testing, forensic logging, and GitHub Actions into the SLI-KUBE project. These activities provided a foundation for automated testing, execution monitoring, and ongoing quality checks.

## 8. Repository

https://github.com/kevincngg/TEAM6-FALL2026-SQA
