import sys
from lexer import tokenize, LexError
from parser import parse, Declaration, Assignment, ParseError
from symtable import Environment, check_program, SemanticError
from parameters import Cell, evaluate, assign_through


# Connect the lexer, parser, symbol table, and evaluator
def run(source):
    tree = parse(tokenize(source))
    check_program(tree)
    runtime = Environment()

    for stmt in tree.statements:
        if not isinstance(stmt, (Declaration, Assignment)):
            raise TypeError(
                f"Unsupported statement: {type(stmt).__name__}"
            )

        value = evaluate(stmt.expr, runtime)

        if isinstance(stmt, Declaration):
            runtime.define(stmt.name, Cell(value))

        elif isinstance(stmt, Assignment):
            assign_through(runtime, stmt.name, value)

    return runtime


# Read and execute a saved source file
def main():
    if len(sys.argv) != 2:
        print("Usage: python run_event.py <filename>")
        return 1

    try:
        with open(sys.argv[1], encoding="utf-8") as file:
            source = file.read()

        runtime = run(source)
        print(f"attendees = {runtime.resolve('attendees').value}")

        return 0

    except LexError as error:
        print(f"Lexer error: {error}")

    except ParseError as error:
        print(f"Parser error: {error}")

    except SemanticError as error:
        print(f"Semantic error: {error}")

    except (ZeroDivisionError, TypeError, ValueError) as error:
        print(f"Runtime error: {error}")

    except OSError as error:
        print(f"File error: {error}")

    return 1


if __name__ == "__main__":
    sys.exit(main())