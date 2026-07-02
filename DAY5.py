class ValidParenthesesSolution:
    def isValid(self, s):
        stack = []
        mapping = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        for ch in s:
            if ch in mapping:
                if not stack or stack[-1] != mapping[ch]:
                    return False
                stack.pop()
            else:
                stack.append(ch)

        return len(stack) == 0


obj1 = ValidParenthesesSolution()

print("Valid Parentheses:")
print(obj1.isValid("()"))
print(obj1.isValid("()[]{}"))
print(obj1.isValid("(]"))
print(obj1.isValid("([])"))
print(obj1.isValid("([)]"))
print()


##############################

class MyQueue:

    def __init__(self):
        self.stack1 = []
        self.stack2 = []

    def push(self, x):
        self.stack1.append(x)

    def pop(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())

        return self.stack2.pop()

    def peek(self):
        if not self.stack2:
            while self.stack1:
                self.stack2.append(self.stack1.pop())

        return self.stack2[-1]

    def empty(self):
        return len(self.stack1) == 0 and len(self.stack2) == 0


obj2 = MyQueue()
obj2.push(1)
obj2.push(2)

print("Queue Using Stacks:")
print("Peek :", obj2.peek())
print("Pop  :", obj2.pop())
print("Empty:", obj2.empty())
print()


################################

class DailyTemperaturesSolution:
    def dailyTemperatures(self, temperatures):
        stack = []
        answer = [0] * len(temperatures)

        for i in range(len(temperatures)):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                index = stack.pop()
                answer[index] = i - index

            stack.append(i)

        return answer


obj3 = DailyTemperaturesSolution()
print("Daily Temperatures:")
print(obj3.dailyTemperatures([73,74,75,71,69,72,76,73]))
print(obj3.dailyTemperatures([30,40,50,60]))
print(obj3.dailyTemperatures([30,60,90]))