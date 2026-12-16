class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        exp = {"]" : "[", "}" : "{", ")" : "("}

        for i in s:
            if i in exp:
                if stack and stack[-1] == exp[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        if len(stack) != 0:
            return False
        else:
            return True