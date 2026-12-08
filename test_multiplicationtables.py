# mypy: ignore-errors


from pathlib import Path
import sys

import pexpect
import multiplicationtables
import conftest

def test_prompt_user_for_filename_0_5_pts() -> None:
    """(1.5 pts) for prompting the user for the input file name (reprompting on
    nonexisting file) and opening the file for reading."""
    cmd = conftest.Console(f"{sys.executable} multiplicationtables.py")
    assert "Enter input file name" in cmd, 'Expected program to print "Enter input file name:", but it didn\'t.'
    cmd.sendline("tests/exampleinput.csv")
    assert pexpect.EOF in cmd, 'Expected program to end shortly after being given existing input CSV file, but it didn\'t.'


def test_reprompt_user_for_filename_1_pt() -> None:
    """(1.5 pts) for prompting the user for the input file name (reprompting on
    nonexisting file) and opening the file for reading."""
    cmd = conftest.Console(f"{sys.executable} multiplicationtables.py")
    assert "Enter input file name" in cmd, 'Expected program to print "Enter input file name:", but it didn\'t.'
    cmd.sendline("asdfasdfasdf")
    assert "Enter input file name" in cmd, 'Expected program to print "Enter input file name:" a second time after being given nonexistent CSV file, but it didn\'t.'


def test_create_multiplication_table_produces_correct_size_1_5_pts() -> None:
    """(1.5 pts) for creating properly sized multiplication tables and using
    2D lists of integers to represent them"""

    table = multiplicationtables.create_multiplication_table(3, 7)

    assert isinstance(table, list), (f'Expected '
        f'create_multiplication_table(3, 7) to return a 2D list of integers, '
        f'but got a return value of type {type(table)}')

    # table is a 2d list of correct dimensions
    assert ((len(table) == 3 and len(table[0]) == 7) or \
        (len(table) == 7 and len(table[0]) == 3)), \
            (f'Expected create_multiplication_table(3, 7) to create a 2D '
             f'list with 3 rows and 7 columns, but got {len(table)} '
             f'rows and {len(table[0]) if len(table) > 0 else 0} columns.')


def test_create_multiplication_table_produces_correct_values_3_pts() -> None:
    """(3 pts) for creating the multiplication tables with correct values"""

    # table is a 2d list of correct dimensions
    expected_table_zero_based = [
        [0, 0, 0, 0],
        [0, 1, 2, 3],
        [0, 2, 4, 6],
        [0, 3, 6, 9]
    ]
    expected_table = [
        [1, 2, 3, 4],
        [2, 4, 6, 8],
        [3, 6, 9, 12],
        [4, 8, 12, 16]
    ]
    table = multiplicationtables.create_multiplication_table(4, 4)

    assert len(table) == 4 and len(table[0]) == 4, (f'Expected '
        f'create_multiplication_table(4, 4) to return a 4x4 2D list, but '
        f'got {len(table)} rows and {len(table[0]) if len(table) > 0 else 0} '
        f'columns')
    if table[0][0] == 0:
        assert table == expected_table_zero_based, ('One or values in '
            'table produced by create_multiplication_table(4, 4) is wrong')
    else:
        assert table == expected_table, ('One or values in '
            'table produced by create_multiplication_table(4, 4) is wrong')


def test_correctly_processes_example_file_1_pt() -> None:
    """(1 pt) for correctly tokenizing, processing, and writing tables to
    filenames listed in `exampleinput.csv`"""
    cmd = conftest.Console(f"{sys.executable} multiplicationtables.py")
    assert "Enter input file name" in cmd, 'Expected program to print "Enter input file name:", but it didn\'t.'
    cmd.sendline("tests/exampleinput.csv")
    assert pexpect.EOF in cmd, 'Expected program to end shortly after being given existing input CSV file, but it didn\'t.'

    assert Path('out.csv').exists(), 'Expected program to generate out.csv, but it didn\'t.'
    assert Path('cool_filename.csv').exists(), 'Expected program to generate cool_filename.csv, but it didn\'t.'
    assert Path('just_another_file.csv').exists(), 'Expected program to generate just_another_file.csv, but it didn\'t.'
    assert Path('table.csv').exists(), 'Expected program to generate table.csv, but it didn\'t.'

    with open('out.csv') as f:
        assert len(f.readlines()) >= 7, 'Expected out.csv to have at least 7 rows in it, but it didn\'t.'
    with open('cool_filename.csv') as f:
        assert len(f.readlines()) >= 2, 'Expected cool_filename.csv to have at least 2 rows in it, but it didn\'t.'
    with open('just_another_file.csv') as f:
        assert len(f.readlines()) >= 3, 'Expected just_another_file.csv to have at least 3 rows in it, but it didn\'t.'
    with open('table.csv') as f:
        assert len(f.readlines()) >= 9, 'Expected table.csv to have at least 9 rows in it, but it didn\'t.'


def test_correctly_processes_other_file_2_pts() -> None:
    """(2 pts) for correctly tokenizing, processing, and writing tables to
    filenames listed in a file OTHER than `exampleinput.csv`"""
    cmd = conftest.Console(f"{sys.executable} multiplicationtables.py")
    assert "Enter input file name" in cmd, 'Expected program to print "Enter input file name:", but it didn\'t.'
    cmd.sendline("tests/testinput.csv")
    assert pexpect.EOF in cmd, 'Expected program to end shortly after being given existing input CSV file, but it didn\'t.'

    assert Path('other-output1.csv').exists(), 'Expected program to generate other-output1.csv, but it didn\'t.'
    assert Path('other-output2.csv').exists(), 'Expected program to generate other-output2.csv, but it didn\'t.'

    with open('other-output1.csv') as f:
        assert len(f.readlines()) >= 5, 'Expected other-output1.csv to have at least 5 rows in it, but it didn\'t.'
    with open('other-output2.csv') as f:
        assert len(f.readlines()) >= 10, 'Expected other-output2.csv to have at least 10 rows in it, but it didn\'t.'
