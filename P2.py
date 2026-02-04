# The Challenge: "The Email Filter"
# The Goal: Write a function that takes a list of strings (representing raw user data) and returns 
# a new list containing only the valid email addresses, all converted to lowercase.

# The Task
# Filter out any string that does not contain an @ symbol.

# Filter out any string that does not end with .com or .org.

# Ensure the final list is all lowercase.

# Input Example
# Python
# raw_data = ["Alice@gmail.com", "bob_at_outlook.com", "CHRIS@tech.org", "invalid-email", "data@sample.net"]
# Expected Output
# Python
# ["alice@gmail.com", "chris@tech.org"]
# New Python Tools to Practice
# List Comprehensions: This is Python’s "secret sauce." Instead of a long for loop to build a new list, 
# you can do it in one line: new_list = [item.lower() for item in original_list if "x" in item]

# The in Operator: Great for checking if a character exists in a string.

# .endswith(): A very handy string method (similar to Swift's hasSuffix).

# A Swift-to-Python Tip
# In Swift, you’d likely use .filter { ... }.map { ... }. In Python, the List Comprehension handles 
# both the filtering (if) and the mapping (item.lower()) in a single set of brackets.

emails = ["Alice@gmail.com", "bob_at_outlook.com", "CHRIS@tech.org", "invalid-email", "data@sample.net"]


def emailFilter(emails):
#This can be replaced by under
    # return_value = []

    # for email in emails:
    #     if "@" in email and (email.endswith(".com") or email.endswith(".org")):
    #         return_value.append(email.lower())

    # return return_value
    
    valid_emails = [email.lower() for email in emails if "@" in email and email.endswith((".com", ".org"))]
    return valid_emails

result = emailFilter(emails)
print(result)