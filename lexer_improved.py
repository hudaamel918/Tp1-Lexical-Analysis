import re
from collections import Counter

KEYWORDS = {"if", "else", "while", "int", "float"}

# Order matters: first alternative that matches wins (left to right).
TOKEN_SPECIFICATION = [
    ("COMMENT",    r"//[^\n]*"),
    ("NEWLINE",    r"\n"),
    ("WHITESPACE", r"[ \t\r]+"),
    ("MALFORMED",  r"\d+(\.\d+)?[A-Za-z_][A-Za-z0-9_]*"),   # e.g. 2x
    ("NUMBER",     r"\d+(\.\d+)?"),
    ("IDENTIFIER", r"[A-Za-z_][A-Za-z0-9_]*"),
    ("RELOP",      r"==|!=|<=|>=|<|>"),        # longest first
    ("ASSIGNMENT", r"="),
    ("ARITH_OP",   r"[+\-*/]"),
    ("SEPARATOR",  r"[;,(){}]"),
    ("INVALID",    r"."),
]
MASTER = re.compile("|".join(f"(?P<{n}>{r})" for n, r in TOKEN_SPECIFICATION))

def lexical_analysis(source_code):
    tokens, errors = [], []
    line, line_start = 1, 0
    for m in MASTER.finditer(source_code):
        kind, lexeme = m.lastgroup, m.group()
        col = m.start() - line_start + 1
        if kind == "NEWLINE":
            line += 1
            line_start = m.end()
            continue
        if kind in ("WHITESPACE", "COMMENT"):
            continue
        if kind == "INVALID":
            errors.append((line, col, f"invalid character {lexeme!r}"))
            continue
        if kind == "MALFORMED":
            errors.append((line, col, f"malformed token {lexeme!r} "
                           "(identifier cannot start with a digit)"))
            continue
        if kind == "NUMBER":
            kind = "REAL" if "." in lexeme else "INTEGER"
        elif kind == "IDENTIFIER" and lexeme in KEYWORDS:
            kind = "KEYWORD"
        tokens.append((kind, lexeme, line, col))
    return tokens, errors

def report(source_code):
    tokens, errors = lexical_analysis(source_code)
    print(f"{'TOKEN':<12}{'LEXEME':<10}LINE  COL")
    for t, lx, ln, c in tokens:
        print(f"{t:<12}{lx:<10}{ln:<6}{c}")
    for ln, c, msg in errors:
        print(f"Lexical error at line {ln}, column {c}: {msg}")
    stats = Counter(t for t, *_ in tokens)
    print(f"Total tokens: {len(tokens)}")
    for k, v in sorted(stats.items()):
        print(f"  {k:<12}{v}")
    print(f"Lexical errors: {len(errors)}")

if __name__ == "__main__":
    report("int x = 10; // initialize x\nfloat y = 2.5;")
