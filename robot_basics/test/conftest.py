"""Prints the score of each exercise, and shows it on the GitHub page of the test run."""
import os

EXERCISES = ['square', 'stop_before_wall', 'find_orange', 'obstacle_position']


def pytest_terminal_summary(terminalreporter):
    """Count the results per exercise. Pytest runs this at the end."""
    lines = ['| Exercise | Score |', '|---|---|']
    for exercise in EXERCISES:
        count = {}
        for outcome in ('passed', 'failed', 'error', 'skipped'):
            found = terminalreporter.stats.get(outcome, [])
            count[outcome] = len({r.nodeid for r in found if f'test_{exercise}' in r.nodeid})
        total = count['passed'] + count['failed'] + count['error']
        if total == 0 and count['skipped'] == 0:
            continue                        # not selected in this run
        if total == 0:
            score = 'not started'
        else:
            score = f'{count["passed"]}/{total}' + (' ✅' if count['passed'] == total else ' ❌')
        lines.append(f'| {exercise} | {score} |')
    if len(lines) == 2:
        return
    terminalreporter.section('Your score')
    for line in lines[2:]:
        terminalreporter.write_line(line.strip('| ').replace(' | ', ': '))
    totals = os.environ.get('SCORE_FILE')   # set on GitHub, for your badge
    if totals:
        with open(totals, 'a', encoding='utf-8') as file:
            file.write(f'{sum("✅" in line for line in lines)} {len(EXERCISES)}\n')
    page = os.environ.get('GITHUB_STEP_SUMMARY')
    if page:
        with open(page, 'a', encoding='utf-8') as file:
            file.write('## Your score\n\n' + '\n'.join(lines) + '\n')
