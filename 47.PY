
# Program: Check Balanced Parentheses Using Stack

def is_balanced(expression):
    stack = []

    # Store matching opening brackets
    brackets = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    # Traverse each character
    for char in expression:

        # Push opening brackets
        if char in "({[":
            stack.append(char)

        # Check closing brackets
        elif char in ")}]":

            # No opening bracket available
            if not stack:
                return False

            # Check matching bracket
            top = stack.pop()

            if top != brackets[char]:
                return False

    # Stack should be empty
    return len(stack) == 0


# Main program
expression = input("Enter an expression: ")

if is_balanced(expression):
    print("Balanced Parentheses")
else:
    print("Not Balanced Parentheses")
