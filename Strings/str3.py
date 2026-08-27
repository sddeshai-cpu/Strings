def isPalindrome(s):
    return s==s[::-1]
s = input("Enter a string: ")
print(isPalindrome(s))
