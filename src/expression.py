class Expression:
    """ this is the base class for every expression node"""
    def accept(self, visitor):
        # every node has to override this and call its own version
        raise NotImplementedError()

class BinaryExpression(Expression):
    """expression operator expression, like 1 + 3"""
    def __init__(self, left, operator, right):
        self.left = left # Expression
        self.operator = operator # Token, like PLUS or MINUS
        self.right = right # Expression

    def accept(self, visitor):
        return visitor.visit_binary_expression(self)

class UnaryExpression(Expression):
    """( "-" | "!" ) expression, like -1 or !treu"""

    def __init__(self, operator, right):
        self.operator = operator # Token, like bang or minus
        self.right = right # Expression

    def accept(self, visitor):
        return visitor.visit_unary_expression(self)

class GroupingExpression(Expression):
    """ '(' Expression ')', the parentheses arent stored, theyre implied by the node"""

    def __init__(self, expression):
        self.expression = expression # Expression

    def accept(self, visitor):
        return visitor.visit_grouping_expression(self)

class LiteralExpression(Expression):
    """A literal value, like a number or string"""

    def __init__(self, value):
        self.value = value # The literal value

    def accept(self, visitor):
        return visitor.visit_literal_expression(self)

class VariableExpression(Expression):
    """using a vairable, like the x in print x;"""
    def __init__(self, name):
        self.name = name

    def accept(self, visitor):
        return visitor.visit_variable_expression(self)

class AssignExpression(Expression):
    """assigning a value to a variable, like x = 5;"""
    def __init__(self, name, value):
        self.name = name
        self.value = value

    def accept(self, visitor):
        return visitor.visit_assign_expression(self)

class LogicalExpression(Expression):
    """expression "and"/"or" expression, like true or false, its its own node since the right side might not get evaluated"""
    def __init__(self, left, operator, right):
        self.left = left # the expression
        self.operator = operator # the tooken, AND or OR
        self.right = right # the expression

    def accept(self, visitor):
        return visitor.visit_logical_expression(self)

class CallExpression(Expression):
    """callee "(" arguments ")", like is_prime(7)"""
    def __init__(self, callee, paren, arguments):
        self.callee = callee # the expression, usually just the function name
        self.paren = paren # the token, the closing ) so runtime errors have a location
        self.arguments = arguments # list of expressions

    def accept(self, visitor):
        return visitor.visit_call_expression(self)