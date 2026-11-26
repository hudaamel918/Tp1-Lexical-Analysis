import re

KEYWORDS = {"if", "else", "while", "int", "float"}

TOKEN_SPECIFICATION = [
    ("NUMBER",     r"\d+(\.\d+)?"),
    ("IDENTIFIER", r"[A-Za-z_][A-Za-z0-9_]*"),
    ("OPERATOR",   r"==|!=|<=|>=|[+\-*/<>]"),
    ("ASSIGNMENT", r"="),
    ("SEPARATOR",  r"[;,(){}]"),
    ("WHITESPACE", r"\s+"),
    ("INVALID",    r"."),
]

def lexical_analysis(source_code):
    tokens = []
    pattern = "|".join(
        f"(?P<{name}>{regex})" for name, regex in TOKEN_SPECIFICATION
    )
    # Line / column tracking (Part B, question 6)
    line, line_start = 1, 0
    for match in re.finditer(pattern, source_code):
        token_type = match.lastgroup
        lexeme = match.group()
        column = match.start() - line_start + 1

        if token_type == "WHITESPACE":
            nl = lexeme.count("\n")
            if nl:
                line += nl
                line_start = match.start() + lexeme.rfind("\n") + 1
            continue

        if token_type == "INVALID":
            print(f"Lexical error: invalid character {lexeme!r} "
                  f"at line {line}, column {column}")
            continue

        if token_type == "IDENTIFIER" and lexeme in KEYWORDS:
            token_type = "KEYWORD"

        tokens.append((token_type, lexeme))
    return tokens

if __name__ == "__main__":
    tests = {
        "Test 1": "int x = 12;",
        "Test 2": "float result = 3.14 + value;",
        "Test 3": "if (x >= 10) {\n    x = x - 1;\n}",
        "Test 4": "int 2x = 10;",
        "Test 5": "int x = 10 @ 2;;",
    }
    for name, src in tests.items():
        print(f"=== {name}: {src!r}")
        for tok in lexical_analysis(src):
            print("  ", tok)
