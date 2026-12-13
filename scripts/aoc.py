import traceback
import os
import yaml

ANSWERS_FILE_PATH='answers.yaml'

def load_input(input_path):
    with open(input_path) as f:
        data = f.read().strip().split("\n")
    if len(data) == 0 or len(data[0]) == 0:
        return None
    return data


def run(part1=None, part2=None, **kwargs):
    solvers = [part1, part2]
    n = len(solvers)
    inputs = [[] for _ in range(n)]

    files = sorted(
        [f for f in os.listdir(".") if os.path.isfile(f) and f.startswith("test") or f.startswith("input")]
    )
    total_tests = 0
    for f in files:
        for i in range(n):
            inputs[i].append((f, f.startswith("input")))
            total_tests += 1
            if f.startswith("test") and len(f) >= 5 and '1' <= f[4] <= '2' and ord(f[4])-ord('1') != i:
                inputs[i].pop()
                total_tests -= 1

    assert total_tests < 256

    answers = {}
    if os.path.isfile(ANSWERS_FILE_PATH):
        with open(ANSWERS_FILE_PATH) as f:
            answers = yaml.safe_load(f)

    correct_answers = 0
    for i in range(n):
        if not callable(solvers[i]):
            continue

        for target, is_input in inputs[i]:
            input = load_input(target)
            if not input:
                print(
                    f"Failed to process {target}, expected at least one line of input."
                )
                continue
            try:
                if is_input and "input" in kwargs and str(i + 1) in kwargs["input"]:
                    ans = solvers[i](input, **kwargs["input"][str(i + 1)])
                elif (
                    not is_input
                    and "test" in kwargs
                    and str(i + 1) in kwargs["test"]
                ):
                    ans = solvers[i](input, **kwargs["test"][str(i + 1)])
                else:
                    ans = solvers[i](input)
                print(f"Part {i + 1} for {target}: {ans}", end = '')

                basename = os.path.splitext(target)[0] + f'-{i+1}'
                if basename in answers:
                    expected_ans = answers[basename]
                    if expected_ans is not None and str(expected_ans) == str(ans):
                        correct_answers += 1
                        print("   Correct!", end = '')
                    else:
                        if expected_ans is not None:
                            print(f", expected {expected_ans}", end = '')
                print()
            except Exception as e:
                print(f"Failed to process {target}, exception: {str(e)}")
                print(traceback.format_exc())
    return total_tests - correct_answers