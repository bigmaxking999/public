# # The Challenge: The "Word Frequency Counter"
# # The Goal: Write a function that takes a paragraph of text and returns a dictionary 
# where the keys are the unique words and the values are the number of times those words appear.

# # Why this is great for Swift developers:
# # Strings: You’ll practice .lower(), .split(), and .strip().

# # Dictionaries: You'll see how Python handles Optional values 
# (spoiler: it doesn't use them the same way; it uses get() or if key in dict).

# # Loops: You'll get used to the for word in list: syntax.

# # The Task
# # Take a string like: "The cat sat on the mat, and the cat was happy."

# # Remove punctuation (commas and periods).

# # Make everything lowercase.

# # Count the occurrences of each word.

# # Expected Output: {'the': 3, 'cat': 2, 'sat': 1, 'on': 1, 'mat': 1, 'and': 1, 'was': 1, 'happy': 1}

# Feature,          Swift,                          Python
# Variable,         let / var,                      "Just the name (e.g., x = 10)"
# Function,         func name() -> Int,             def name():
# Dictionary,       [String: Int](),                {} or dict()
# Printing,         "print(""Hello \(name)"")",     "print(f""Hello {name}"")"
# Null /Nil,        nil,                            None

mon = "The the tHe. hello, say something someTHING"


def frequenyCounter(text):
    # Capture the list created by split
    text = text.replace(".", "").replace(",", "")
    words = text.split()

    store = {}
    
    for word in words:
        word = word.lower()

        if word in store:
            store[word] += 1
        else:
            store[word] = 1
    # Just to verify it worked, let's print the list
    print(f"List of words: {words}")
    
    # For now, let's return the list so your 'result' variable has data
    return store

result = frequenyCounter(mon)
print(f"Final Result: {result}")