'''
Understand: 
    Input: two strings
    Output: boolean
    Edge Cases: if either string s or t are empty -> return False
                if they have different length of characters -> return False
    
Match:
    string

Plan:
    1. create a new stack
    2. for every letter in s, add it into the new stack
    3. if statement, use another for loop comparing it to a the new stack and t string. if same continue to the next, if different -> return False
'''

'''
MY CURRENT SOLUTION IS IF ORDER MATTERS
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        reverse = []
        t_queue = deque(t)
        if len(s) == 0 or len(t) == 0:
            return False
        if len(s) != len(t):
            return False
        for char in s:
            my_stack.append(char)
        while reverse and t_queue:
            if my_stack.pop() == t_queue.popleft():
                
            else:
                return False
        return True
'''

'''
Understand: 
    Input: two strings
    Output: boolean
    Edge Cases: if they have different length of characters -> return False
    
Match:
    string

Plan:
    1. create two new dictionaries
    2. for every character in s, add it into the dictionary for s
    3. for every character in t, add it into the dictionary for t
    4. compare every key and check that they have the same value

Implement: 
'''
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict_s = {}
        dict_t = {}
        for char in s:
            if char in dict_s:
                dict_s[char] += 1
            else: 
                dict_s[char] = 1
        for char in t:
            if char in dict_t:
                dict_t[char] += 1
            else: 
                dict_t[char] = 1
        return dict_s == dict_t


    



        