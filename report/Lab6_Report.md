# Lab 6 Report

## Setup/Dependencies
There are no dependencies. You can run from the repo root. The project uses Python.

**To run a test:** `python src/nario.py test/lab6/<test_file>`

## Testing
The test files are in `test/lab6/`

### control_flow.nario
`python src/nario.py test/lab6/control_flow.nario`
```
var age = 21;
if (age >= 21) print "if branch";
else print "else branch";

var count = 1;
while (count <= 3) {
  print count;
  count += 1;
}

if (true) if (false) print "inner if"; else print "the else went with the inner if";

for (var i = 0; i < 3; i += 1) print i;

var a = 0;
var temp;
for (var b = 1; a < 100; b = temp + b) {
  print a;
  temp = a;
  a = b;
}

print false and true or "short circuit";
```
output:
```
if branch
1
2
3
the else went with the inner if
0
1
2
0
1
1
2
3
5
8
13
21
34
55
89
short circuit
```
For the dangling else, the else goes with the closest if. The inner if checks for an else before it finishes, so it takes the else before the outer if can. In this test the outer if is true and the inner if is false, so if the else went with the outer if nothing would have printed.

The last line uses both logical operators. `false and true` is false, so the `or` gives back `"short circuit"`.

### syntax_errors.nario
`python src/nario.py test/lab6/syntax_errors.nario`
```
if (true) var beverage = "espresso";
if true) print 1;
if (true print 2;
while false) print 3;
while (false print 4;
for (var i = 0; i < 3; i += 1 print i;
for var i = 0; i < 3; i += 1) print i;
break;
```
output:
```
[line: 1, col: 11] Error at 'var': Yo, you cant declare a variable here without braces, wrap it in { }.
[line: 2, col: 4] Error at 'true': Yo, you need a '(' after 'if'.
[line: 3, col: 10] Error at 'print': Hey bro, you got an opening parenthesis at line 3, col 4 after 'if' but no closing one, you gonna need that.
[line: 4, col: 7] Error at 'false': Yo, you need a '(' after 'while'.
[line: 5, col: 14] Error at 'print': Hey bro, you got an opening parenthesis at line 5, col 7 after 'while' but no closing one, you gonna need that.
[line: 6, col: 31] Error at 'print': Hey bro, you got an opening parenthesis at line 6, col 5 after 'for' but no closing one, you gonna need that.
[line: 7, col: 5] Error at 'var': Yo, you need a '(' after 'for'.
[line: 7, col: 29] Error at ')': Broski, the ')' is missing its twin: '(', you gonna need that.
[line: 8, col: 1] Error at 'break': Bro, 'break' only works inside a loop.
```
A var declaration as the body of an if without braces is a syntax error, just like Lox. The parser checks for `var` at the start of the body and gives an error, so you have to use braces if you want a variable in there.

Lines 2 to 7 are the parentheses errors for if, while, and for. Line 8 is for extra credit.

## For Loop Parsing
Desugaring is turning syntax sugar into code the interpreter can already run. A for loop can be written as a while loop, so the parser builds a while loop out of the for loop's parts instead of making a new node. For example, `for (var i = 0; i < 3; i += 1) print i;` turns into:
```
{
  var i = 0;
  while (i < 3) {
    print i;
    i += 1;
  }
}
```
The body and the increment go into a block together so the increment runs after every loop. If there is no condition it just uses `true`. Then the initializer and the while loop go in another block so `i` only exists in the loop.

```python
    def for_statement(self):
        # theres no for node, the for loop just gets turned into a while loop, which is desugaring
        opening = self.expect(TokenType.LEFT_PAREN, "Yo, you need a '(' after 'for'.")

        # the first part, it can be a var, an expresion, or nothing
        if self.match(TokenType.SEMICOLON):
            initializer = None
        elif self.match(TokenType.VAR):
            initializer = self.var_declaration()
        else:
            initializer = self.expression_statement()

        # the second part, the condtion
        condition = None
        if not self.check(TokenType.SEMICOLON):
            condition = self.expression()
        self.expect(TokenType.SEMICOLON, "Yo, you need a ';' after the for loop condition.")

        # the third part, the increment
        increment = None
        if not self.check(TokenType.RIGHT_PAREN):
            increment = self.expression()
        self.expect(TokenType.RIGHT_PAREN, f"Hey bro, you got an opening parenthesis at line {opening.line}, col {opening.column} after 'for' but no closing one, you gonna need that.")

        body = self.loop_body()

        # now turn it into the while loop
        # the increment goes at the end of the body so it runs after every loop
        if increment is not None:
            body = BlockStatement([body, ExpressionStatement(increment)])
        # no condition means it loops forever, so just use true
        if condition is None:
            condition = LiteralExpression(True)
        body = WhileStatement(condition, body)
        # the initializer goes in a block with the while loop so the variable only exists for the loop
        if initializer is not None:
            body = BlockStatement([initializer, body])
        return body
```

## Extra Credit
- I added `break;`. It exits the closest loop, even from inside a block or an if in the loop. Using it outside a loop is a syntax error (line 8 of `syntax_errors.nario`).

### break.nario
`python src/nario.py test/lab6/break.nario`
```
var n = 0;
while (true) {
  n += 1;
  if (n == 3) {
    break;
  }
  print n;
}

for (var i = 0; i < 10; i += 1) {
  if (i == 2) break;
  print i;
}
```
output:
```
1
2
0
1
```