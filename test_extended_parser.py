from lexer import tokenize
from parser import parse, Assignment, BinOp, Variable, Number, ParseError
from run_event import run


# Tests the AST structure of compound assignments
def test_compound_assignment():
    operators = [
        ("+=", "+"),
        ("-=", "-"),
        ("*=", "*"),
        ("/=", "/")
    ]

    for compound, operator in operators:
        tree = parse(tokenize(f"x {compound} 5;"))
        stmt = tree.statements[0]

        assert isinstance(stmt, Assignment)
        assert stmt.name == "x"
        assert isinstance(stmt.expr, BinOp)
        assert stmt.expr.op == operator
        assert isinstance(stmt.expr.left, Variable)
        assert stmt.expr.left.name == "x"
        assert isinstance(stmt.expr.right, Number)
        assert stmt.expr.right.value == 5

        print(f"[PASS] AST structure for {compound}")


# Tests compound assignments with more complex expressions
def test_expression():
    tree = parse(tokenize("x += 2 * 3;"))
    stmt = tree.statements[0]

    assert isinstance(stmt, Assignment)
    assert isinstance(stmt.expr, BinOp)
    assert stmt.expr.op == "+"
    assert isinstance(stmt.expr.right, BinOp)
    assert stmt.expr.right.op == "*"

    print("[PASS] Compound assignment expression precedence")


# Tests malformed compound assignments
def test_invalid_syntax():
    invalid_programs = [
        "x += ;",
        "x *= 5",
        "let x += 5;"
    ]

    for source in invalid_programs:
        try:
            parse(tokenize(source))
        except ParseError:
            print(f"[PASS] Rejected invalid syntax: {source}")
        else:
            raise AssertionError(
                f"Invalid syntax was accepted: {source}"
            )


# Tests the evaluated results of compound assignments
def test_evaluation():
    programs = [
        ("let x = 10; x += 5;", 15),
        ("let x = 10; x -= 5;", 5),
        ("let x = 10; x *= 5;", 50),
        ("let x = 10; x /= 5;", 2.0),
        ("let x = 10; x += 2 * 3;", 16)
    ]

    for source, expected in programs:
        runtime = run(source)
        actual = runtime.resolve("x").value

        assert actual == expected

        print(f"[PASS] Evaluation: {source} Result: {actual}")


if __name__ == "__main__":
    test_compound_assignment()
    test_expression()
    test_invalid_syntax()
    test_evaluation()

    print("\nAll extension tests passed.")