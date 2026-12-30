"""Prints the state of each bug, and shows it on the GitHub page of the test run."""
import os

EXERCISES = [f'bug_{lesson}' for lesson in range(4, 11)]


def pytest_terminal_summary(terminalreporter):
    """Count the results per exercise. Pytest runs this at the end."""
    lines = ['| Bug | Score |', '|---|---|']
    for exercise in EXERCISES:
        count = {}
        for outcome in ('passed', 'failed', 'error', 'skipped'):
            found = terminalreporter.stats.get(outcome, [])
            count[outcome] = len({r.nodeid for r in found if r.nodeid.endswith(f'test_{exercise}')})
        total = count['passed'] + count['failed'] + count['error']
        if total == 0 and count['skipped'] == 0:
            continue                        # not selected in this run
        if total == 0:
            score = 'not fixed yet'
        else:
            score = 'fixed ✅' if count['passed'] == total else 'still broken ❌'
        lines.append(f'| {exercise} | {score} |')
    if len(lines) == 2:
        return
    terminalreporter.section('Fix the bug')
    for line in lines[2:]:
        terminalreporter.write_line(line.strip('| ').replace(' | ', ': '))
    totals = os.environ.get('SCORE_FILE')   # set on GitHub, for your badge
    if totals:
        with open(totals, 'a', encoding='utf-8') as file:
            file.write(f'{sum("✅" in line for line in lines)} {len(EXERCISES)}\n')
    page = os.environ.get('GITHUB_STEP_SUMMARY')
    if page:
        with open(page, 'a', encoding='utf-8') as file:
            file.write('## Fix the bug\n\n' + '\n'.join(lines) + '\n')
