from environment import Environment

class ReturnSignal(Exception):
    """ this isnt an error, return raises it so we can jump out of the function no matter how deep inside it we are"""
    def __init__(self, value):
        super().__init__()
        self.value = value # the value being returned, None if it was just return;

class NarioFunction:
    """ a function made from a def, it keeps the declaration and the environment it was declared in"""
    def __init__(self, declaration, closure):
        self.declaration = declaration # the FunctionStatement
        self.closure = closure # the environment where the function was declared, not where its called

    def arity(self):
        # how many arguments it needs
        return len(self.declaration.params)

    def call(self, interpreter, arguments):
        # every call gets its own environment, and its parent is the closure so the function can see the variables around where it was declared
        environment = Environment(self.closure)
        for param, argument in zip(self.declaration.params, arguments):
            environment.define(param.lexeme, argument)
        try:
            interpreter.execute_block(self.declaration.body, environment)
        except ReturnSignal as signal:
            return signal.value
        return None # no return statement means it gives back null