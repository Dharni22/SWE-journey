# Day 3: How a Python program runs

## The three stages

**1. Lexing and parsing**

Python reads your file as plain text. It breaks the text into small pieces
called tokens: `print`, `(`, `"hello"`, `)`. Then it checks those tokens
against Python's grammar rules.

If the grammar is wrong, Python stops here and raises a SyntaxError.
Nothing runs. Not even the first line.

**2. Compiling to bytecode**

Once the grammar is valid, Python compiles the code into bytecode.
Bytecode is a list of very simple instructions, such as "load this name"
or "call this function".

The CPU cannot read bytecode. Only the PVM can. Bytecode sits between
Python source, which humans read, and machine code, which the CPU runs.

For imported modules, Python saves the bytecode as a `.pyc` file inside
`__pycache__`. If the source has not changed, the next run reuses it and
skips this stage.

**3. Execution by the PVM**

The PVM (Python Virtual Machine) is a loop inside the interpreter. It reads
one bytecode instruction, performs it, then reads the next one.

It executes bytecode instructions, not lines. One line of Python usually
becomes several instructions.

This is the stage where the program is actually running.

## When something goes wrong

If an error happens during stage 3, Python stops and prints a traceback.

Read a traceback from the bottom up:

- **The last line** tells you *what* went wrong: the error type and message.
- **The line above it** tells you *where*: the file, the line number, and the
  actual code.

In a larger program there are several `File ...` lines stacked up. That is the
call stack: the chain of functions that led to the error, oldest at the top and
the one that actually broke at the bottom. Starting at the bottom means
starting where the problem happened.

## Three kinds of failure

| Kind | When it is caught | What you see |
|---|---|---|
| SyntaxError | Stage 1, while reading | No output at all |
| Runtime error | Stage 3, while running | Whatever ran first, then a traceback |
| Silent wrong behaviour | Never caught automatically | Normal output, but wrong |

The third one is the most dangerous. The program runs, exits normally, and
quietly does the wrong thing. I found this by accident with
`range(5, 1, 1)`, which printed nothing because counting up from 5 to 1
produces an empty range. There was no error, so nothing warned me.

The only defence against the third kind is checking that the output matches
what I expected.

## Why bytecode exists instead of machine code

Compiled languages like C, Go and Rust turn source straight into machine code.
That runs fast, but the result only works on one kind of machine, and you wait
for a build after every change.

Pure interpretation would re-read and re-analyse the source text on every loop
iteration. That is far too slow.

Bytecode is the middle path. Python analyses the source once, then runs a
compact set of instructions many times. The same bytecode works on Windows,
Mac and Linux, because each platform has its own PVM.

## My examples

**SyntaxError** (nothing printed before it):

    $ python day03/error.py
      File "/home/dharni.selvan/learn/swe-journey/day03/error.py", line 2
        print(i
             ^
    SyntaxError: '(' was never closed

**Runtime error** (two lines printed, then the crash):

    $ python day03/error.py
    5.0
    10.0
    Traceback (most recent call last):
      File "/home/dharni.selvan/learn/swe-journey/day03/error.py", line 2, in <module>
        result = 10 / (i - 3)
                 ~~~^~~~~~~~~
    ZeroDivisionError: division by zero

The difference between those two outputs is the clearest signal of which stage
failed. A SyntaxError can never print anything first.