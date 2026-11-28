# Input: s = "()"        → Output: True  
# Input: s = "()[]{}"    → Output: True  
# Input: s = "(]"        → Output: False  
# Input: s = "([)]"      → Output: False  
# Input: s = "{[]}"      → Output: True  


def is_valid(s: str) -> bool:
    stack = []
    valid = {
        '(': ')',
        '[': ']',
        '{': '}'
    }

    for i in s:
        if i in valid:
            stack.append(i)
        elif stack and i == valid[stack[-1]]:
            stack.pop()
        else:
            return False
        
    return len(stack) == 0

s = "{[}"
print(is_valid(s))
        