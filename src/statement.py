class Statement:
    """ this will be the base class for every statement node, which is the same idea as the Expression class"""
    def accept(self, visitor):
        raise NotImplementedError()

class ExpressionStatement(Statement):
    """ this is a statement that just evaluates an expression, and discards the result"""
    def __init__(self, expression):
        self.expression = expression

    def accept(self, visitor):
        return visitor.visit_expression_statement(self)

class PrintStatement(Statement):
    """ this is a statement that evaluates an expression and prints the result"""
    def __init__(self, expression):
        self.expression = expression

    def accept(self, visitor):
        return visitor.visit_print_statement(self)

class VarStatement(Statement):
    """ this is a statement that makes a new variable, the initializer is None if there was no assignment """
    def __init__(self, name, initializer):
        self.name = name # Token
        self.initializer = initializer # Expression or None

    def accept(self, visitor):
        return visitor.visit_var_statement(self)

class BlockStatement(Statement):
    """this is a statment that holds the statements inside {}, it gets its own scope"""
    def __init__(self, statements):
        self.statements = statements # list of Statements

    def accept(self, visitor):
        return visitor.visit_block_statement(self)

class IfStatement(Statement):
    """ this is a statement that runs the then branch if the condition is true, otherwise it runs the else branch if there is one"""
    def __init__(self, condition, then_branch, else_branch):
        self.condition = condition #Expression
        self.then_branch = then_branch #Statement
        self.else_branch = else_branch # statement or None if there was no else

    def accept(self, visitor):
        return visitor.visit_if_statement(self)

class WhileStatement(Statement):
    """ this is a statement that keeps running the body while the condition is true, for loops also turn into this"""
    def __init__(self, condition, body):
        self.condition = condition # expression
        self.body = body #Statement

    def accept(self, visitor):
        return visitor.visit_while_statement(self)

class BreakStatement(Statement):
    """ this is a statement that jumps out of the closest loop"""
    def __init__(self, keyword):
        self.keyword = keyword #token

    def accept(self, visitor):
        return visitor.visit_break_statement(self)

class FunctionStatement(Statement):
    """ this is a statement that declares a function, it stores the name, the parameters, and the body"""
    def __init__(self, name, params, body):
        self.name = name #token
        self.params = params # list of tokens
        self.body = body # list of statements

    def accept(self, visitor):
        return visitor.visit_function_statement(self)

class ReturnStatement(Statement):
    """ this is a statement that leaves the function and gives back a value"""
    def __init__(self, keyword, value):
        self.keyword = keyword #token
        self.value = value # expression or None if it was just return;

    def accept(self, visitor):
        return visitor.visit_return_statement(self)