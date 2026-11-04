
import json
import random
import string

import scanner
import parser

rng = random.Random(2026)

def random_text():
    chars = string.ascii_letters + string.digits + "!@#$%_- "
    return "".join(rng.choices(chars, k=rng.randint(0, 100)))

def random_value():
    return rng.choice([
        random_text(),
        None,
        rng.randint(-1000, 1000),
        True,
        [],
        {},
    ])

def cases():
    for _ in range(100):
        yield random_value()

tests = {
    "isValidUserName": lambda x: scanner.isValidUserName(x),
    "isValidPasswordName": lambda x: scanner.isValidPasswordName(x),
    "isValidKey": lambda x: scanner.isValidKey(x),
    "checkIfValidSecret": lambda x: scanner.checkIfValidSecret(x),
    "checkIfValidKeyValue": lambda x: scanner.checkIfValidKeyValue(x),
    "scanUserName": lambda x: scanner.scanUserName(x, [random_text()]),
    "scanPasswords": lambda x: scanner.scanPasswords(x, [random_text()]),
    "scanKeys": lambda x: scanner.scanKeys(x, [random_text()]),
    "checkIfWeirdYAML": lambda x: parser.checkIfWeirdYAML(x),
    "checkIfValidHelm": lambda x: parser.checkIfValidHelm(x),
}

failures = []
total = 0

for name, function in tests.items():
    for value in cases():
        total += 1

        try:
            result = function(value)

            expected_type = (
                list if name in ("scanUserName", "scanPasswords", "scanKeys")
                else bool
            )

            if not isinstance(result, expected_type):
                raise AssertionError(
                    f"Unexpected result type: {type(result).__name__}"
                )

        except Exception as error:
            failure = {
                "function": name,
                "input": repr(value),
                "error": str(error),
                "error_type": type(error).__name__,
            }
            failures.append(failure)
            print(f"FAIL: {name}: {type(error).__name__}: {error}")

with open("fuzz_results.json", "w", encoding="utf-8") as file:
    json.dump({
        "total_tests": total,
        "failures": failures,
    }, file, indent=2)

print(f"Executed {total} fuzz tests")
print(f"Failures discovered: {len(failures)}")

if failures:
    raise SystemExit(1)
