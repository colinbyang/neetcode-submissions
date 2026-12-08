import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operands = {"+" : operator.add, "-" : operator.sub, "*" : operator.mul, "/" : lambda a, b: int(a / b)}
        for i in range(len(tokens)):
            if tokens[i] in operands and stack:
                b = stack.pop()
                a = stack.pop()
                stack.append(operands[tokens[i]](a, b))
            else:
                stack.append(int(tokens[i]))

        return stack.pop()