# USILang - Final Project

Hunter Moffatt  
CS379 - Programming Languages  
Fall 2026

## Overview

This project combines PA1-PA10 into a working programming language
that supports variable declarations, assignments, arithmetic
expressions, and compound assignments.

## Setup

The project was tested using Python 3.13.15 and requires no
additional packages. All commands should be run from the main
project directory on the final-project branch.

## Running the Language

```powershell
python run_event.py examples/event.txt
```

Expected output: `attendees = 15`

Additional valid and invalid programs can be found in the
examples folder.

## Custom Feature - Compound Assignment

The feature I chose to implement was compound assignment,
which allows you to update variables without repeating
their names.

The supported operators are +=, -=, *=, and /=.

The grammar, lexer, and parser were modified to support these
operators using the existing AST nodes and evaluator.

Example:

```text
let attendees = 10;
attendees += 5;
attendees -= 3;
attendees *= 4;
attendees /= 2;
```

```powershell
python run_event.py examples/compound_assignment.txt
```

Expected output: `attendees = 24.0`

## Testing

Original PA checks:

```powershell
python validate_bnf.py usilang.bnf
python test_lexer.py
python test_parser.py
python test_symtable.py
python test_scope_resolver.py
python test_frames.py
python test_parameters.py
python test_dispatcher.py
python test_gc.py
python test_channels.py
```

Extension and negative tests:

```powershell
python test_extended_parser.py
python test_negative_cases.py
```

Programs return an exit status of 0 when they are valid, while
invalid programs return a nonzero exit status.

## Performance Measurements

```powershell
python benchmark.py
```

Performance was measured using time.perf_counter().

The lexer was the largest bottleneck in USILang, accounting for
about half of the measured language processing time.
This is likely due to matching regular expressions and generating
60,006 tokens.

The heap successfully released all 10,000 allocated objects.
Two objects remained in a separate cycle test because they
referenced each other.

See [benchmark_results.txt](benchmark_results.txt) for the
complete measurement results.

## Architecture

See [architecture.md](architecture.md) for the architecture diagram.

## References and AI Usage

The project builds upon my original PA1-PA10 assignments and
the Week 14 PA Integration Workshop.

ChatGPT was used to assist with integrating certain sections of the program, and with troubleshooting, benchmarking, and documentation.

Example prompts used:

- "How could I implement compound assignment?"
- "Generate the commands to test these files."
- "Generate a README for the whole file."