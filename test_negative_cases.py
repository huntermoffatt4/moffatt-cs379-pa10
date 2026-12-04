from lexer import LexError
from parser import ParseError, Variable
from symtable import Environment, SemanticError
from parameters import Closure, FunctionDecl
from dispatcher import ClassDecl, USIObject, build_vtable, dispatch
from run_event import run


# Checks that an expected error occurs
def check_error(name, stage, expected_error, action):
    try:
        action()

    except expected_error as error:
        print(f"[PASS] {name}")
        print(f"       Stage: {stage}")
        print(f"       Error: {error}")

    else:
        raise AssertionError(f"{name}: Expected error did not occur")


# Tests a function call with the wrong number of arguments
def wrong_arity():
    env = Environment()

    declaration = FunctionDecl(
        ["x"],
        Variable("x", 1)
    )

    closure = Closure(declaration, env)

    # Function expects one argument but receives two
    closure.call([5, 10], env)


# Tests calling a method that does not exist
def undefined_method():
    class_node = ClassDecl("Animal", {})
    vtable = build_vtable(class_node)
    obj = USIObject(vtable, {})

    dispatch(obj, "fly", [], Environment())


# Runs all negative tests
def main():

    check_error(
        "Invalid token",
        "Lexer",
        LexError,
        lambda: run("let x = @;")
    )

    check_error(
        "Malformed grammar",
        "Parser",
        ParseError,
        lambda: run("let x = 2 + ;")
    )

    check_error(
        "Undeclared variable",
        "Symbol table",
        SemanticError,
        lambda: run("let x = y + 5;")
    )

    check_error(
        "Duplicate declaration",
        "Symbol table",
        SemanticError,
        lambda: run("let x = 5; let x = 10;")
    )

    check_error(
        "Wrong-arity function call",
        "Parameters",
        TypeError,
        wrong_arity
    )

    check_error(
        "Undefined method",
        "Dispatcher",
        AttributeError,
        undefined_method
    )

    check_error(
        "Missing compound assignment expression",
        "Parser",
        ParseError,
        lambda: run("let x = 5; x += ;")
    )

    check_error(
        "Missing compound assignment semicolon",
        "Parser",
        ParseError,
        lambda: run("let x = 5; x *= 2")
    )

    check_error(
        "Undeclared compound assignment variable",
        "Symbol table",
        SemanticError,
        lambda: run("x += 5;")
    )

    check_error(
        "Division by zero",
        "Evaluator",
        ZeroDivisionError,
        lambda: run("let x = 1 / 0;")
    )

    check_error(
        "Compound assignment division by zero",
        "Evaluator",
        ZeroDivisionError,
        lambda: run("let x = 5; x /= 0;")
    )

    print("\nAll negative tests passed.")


if __name__ == "__main__":
    main()