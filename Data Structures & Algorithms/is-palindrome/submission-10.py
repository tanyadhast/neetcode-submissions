'''
Understand:
    Input: string
    Output: boolean
    Edge Case: if the string is empty -> return True
                if the string has only one char -> return True

Match: 
    Two pointer: left starts from beginning, right starts at ending

Plan:
    1. start by combining the string 
    2. Include 2 pointer approach, one that looks at the characters starting 
    from the front and another that looks at the characters starting
    from the back. Compare to each other, if not equal, return False,
    if equal, return True

Implement:
'''

class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.replace(" ", "")
        s = s.lower()
        left = 0
        right = len(s) - 1
        while left < right: 
            while left <= right and not s[left].isalnum():
                left += 1
            while left <= right and not s[right].isalnum():
                right -= 1
            #checks to make sure that left is still less than right pointer if there was a non-alpha numeric char
            if left >= right:
                break
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True
            

        