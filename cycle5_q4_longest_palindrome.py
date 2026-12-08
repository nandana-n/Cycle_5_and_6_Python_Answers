from palindrome import is_palindrome

text = input("Enter a string: ")
longest = ""

for start in range(len(text)):
    for end in range(start + 1, len(text) + 1):
        part = text[start:end]
        if is_palindrome(part) and len(part) > len(longest):
            longest = part

print("Longest palindromic substring:", longest)
