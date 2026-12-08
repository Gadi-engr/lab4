# Lab 4: Lists, Exceptions, and File I/O

## Cheat sheet

The following syntax may be helpful for this lab:

```python
# Prompt user
user_input = input(SOME_STRING_PROMPT)

# Open a file for reading
with open('some-file-path.csv', 'r') as my_file:
    # Context manager body...

# For writing, replace 'r' with 'w'. Use 'a' for
# writing in append mode.

# A 2D list is a list of lists. e.g., the type of a 2D
# list of integers is list[list[int]]

# For typing of file objects (e.g., passing files to
# functions, with proper parameter type hints):
from typing import TextIO
def some_function(file_variable: TextIO):
    # ...

# Try/catch:
try:
    # Try to do some stuff
except SomeKindOfError as my_exception:
    # Error-handling code

# Removing leading/trailing whitespace from string
# and splitting by commas:
tokens = my_string.strip().split(',')

# Append to a list:
my_list.append(NEW_VALUE)

# Write to output file:
my_output_file.write(SOME_STRING)

# Use \n in string literal to denote newline

# You can use ','.join(LIST_OF_TOKENS) to join
# a list of token strings back into a single string,
# separated by commas

# Recall that input TextIO files are iterables; you can
# iterate through their lines with a for loop.
```

## Style and design guide

Starting in this lab, your code must obey the rules from our course's Style
and Design Guide. See the [rubric](#rubric) below.

## (10 pts) Multiplication tables

This repository comes with a single Python file,
`multiplicationtables.py`. Open it and write a program that does the
following:

1. Create a function named `create_multiplication_table` that takes two integer
   parameters, `rows` and `columns` (in that order), and returns a 2D list of
   integers. The 2D list should contain a multiplication table with dimensions
   `rows` X `columns` (i.e., its dimensions should match the given arguments).

   > In a multiplication table, each number is the product of
   its row number and column number, starting from 1.\
   \
   For example, the value in the
   1st row, 2nd column should be `1 * 2 = 2`. The value in the 1st row, 3rd
   column should
   be `1 * 3 = 3`. The value in the 3rd row, 2nd column should be `3 * 2 = 6`.\
   \
   See the [example output](#example-output)
   for examples of what these multiplication tables should look
   like.

2. Prompt the user for the name of an input CSV file with the prompt, verbatim,
   "Enter input file name:".

3. Try to open the file for reading. If the file doesn’t exist, catch
   the resulting `FileNotFoundError` and reprompt the user until they
   provide the name of an input file that does exist.

   > **Some context about the CSV file**: Each line in the CSV file will
     contain an output file name (as a string) followed by two positive
     integer values, all separated by commas. There’s no header row in
     the CSV file. For example, the CSV file contents might look like
     this:
     ```
     out.csv,12,7
     cool_filename.csv,4,2
     just_another_file.csv,3,6
     table.csv,19,7
     ```

4. For each line in the CSV file:

    1. Extract the output file name (the first token) from the line.

    2. Extract the first number (the second token) from the line and
       convert it to an `int`. This represents a number of rows in a
       multiplication table. You do **not** have to catch the potential
       `ValueError` that could be raised in the type-casting.

    3. Extract the second number
       (the third token) from the line and convert it to an `int`. This
       represents a number of columns in a multiplication table. Again,
       you do **not** have to catch the potential `ValueError`.

    4. Call your `create_multiplication_table` function to create a
       multiplication table with a number of rows and columns matching the
       values extracted in the previous two steps.

    5. Open the output file for writing (its name is given by the first
       token in the current line of the CSV file, as extracted
       previously). Write the multiplication table to the output file.
       It should be written in a CSV format with no header row. That
       is, each row of the multiplication table should be written on a
       corresponding line in the output file, and the columns should be
       separated by commas. An example is provided below.

If you have any questions about what you're expected to do, don't hesitate
to ask a TA for help.

## Example inputs and outputs

Each number in a multiplication table should be the product of its row number
and column number (starting from 1) (e.g., the value in the 3rd row and 4th
column should be `3 * 4 = 12`).

For example, a 2x2 multiplication table would look like:

    1,2
    2,4

A 3x3 multiplication table would look like:

    1,2,3
    2,4,6
    3,6,9

A 3x5 multiplication table would look like:

    1,2,3,4,5
    2,4,6,8,10
    3,6,9,12,15

The repository comes with a file named `exampleinput.csv` that you can
use to manually test your program (in addition to the automated unit tests).
It contains the following contents:

    out.csv,12,7
    cool_filename.csv,4,2
    just_another_file.csv,3,6
    table.csv,19,7

When your program is executed and the user specifies `exampleinput.csv`
as the input file, the program should generate four new files:

1. `out.csv`, which should contain a 12x7 multiplication table.

2. `cool_filename.csv`, which should contain a 4x2 multiplication
   table.

3. `just_another_file.csv`, which should contain a 3x6 multiplication
   table.

4. `table.csv`, which should contain a 19x7 multiplication table.

In this example, `just_another_file.csv` should contain the following
contents:

    1,2,3,4,5,6
    2,4,6,8,10,12
    3,6,9,12,15,18

The other three generated files should contain similar multiplication
tables, but with different numbers of rows / columns as explained.

## Unit tests

Your program should pass
the unit tests that come with this repository. The TAs will run these
tests to compute a grade. You can run them yourself by running the following
shell command in your terminal within your project's directory:

`python -m pytest tests`

## Rubric

The rubric is as follows:

- (1.5 pts) for prompting the user for the input file name (reprompting on
  nonexisting file) and opening the file for reading.

- (1.5 pts) for creating properly sized multiplication tables and using
  2D lists of integers to represent them

- (3 pts) for creating multiplication tables with correct values

- (1 pts) for correctly tokenizing, processing, and writing tables to filenames
  listed in `exampleinput.csv`

- (2 pts) for correctly tokenizing, processing, and writing tables to filenames 
  listed in a file OTHER than `exampleinput.csv`

- (1 pt) if your code passes through Mypy (in strict mode)
  without errors

Possible penalties:

- (-1 pt) for any violations of the course’s style and design guide. If there
  are multiple violations, you will only be penalized -1 pt total.

  As a reminder, here's a summary of the rules:

  - Single Responsibility Principle (SRP) proxy: A
    function shouldn't have more
    than 15 logical lines of code.
  - Don't Repeat Yourself (DRY) principle: Don't copy and paste the same block
    of code several times. Instead, move it into a function and just call the
    function several times.
  - Don't use global variables (global constants, which aren't modified during
    the program's runtime after initialization, are okay).
  - A line of code shouldn't be longer than 80 characters.
  - If your code is very hard to understand, explain it with adjacent comments.

## Submitting your work

Before you leave, save your work by running `save-assignment-work` from within
your repository's directory, then show your work to a TA to get checked off.

# Acknowledgements
author: Alexander Guyer (<guyera@oregonstate.edu>), CS 162
