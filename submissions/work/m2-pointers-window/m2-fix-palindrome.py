def is_palindrome(word):
    left, right = 0, len(word) - 1
    while left < right:
        if word[left].lower() != word[right].lower():
            return False
        left += 1
        right -= 1
    return True


print(is_palindrome("Racecar"))  
print(is_palindrome("Python"))   

