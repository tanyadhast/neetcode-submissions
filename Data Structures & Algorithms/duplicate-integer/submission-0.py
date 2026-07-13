'''
Understand:
    Input: integer array
    Output: boolean (true if there are duplicates, false otherwise)
    Edge Cases: if the array is empty
                if there is only one element in the list

Match:
    Arrays

Plan:
    1. create new dictionary
    2. for loop: every num in the array
    3. if conditional: if the num is already in the dict, increase the value
    4. else conditional: create new key in dictionary
    5. if a value in the dictionary is greater than 1, return True, else False

Implement:
'''

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if not nums:
            return False
        my_dict = {}
        for num in nums:
            if num in my_dict:
                my_dict[num] += 1
                return True
            else:
                my_dict[num] = 1
        return False

'''
Big O
    Time: O(n) where n=number of elements in the array
    Space: O(n) because I created a new dictionary
'''


    
        