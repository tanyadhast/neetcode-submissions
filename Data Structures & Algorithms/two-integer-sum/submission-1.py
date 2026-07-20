'''
Understand: 
    Input: array of integers (nums) and integer (target)
    Output: indicies i and j whose values add up to be the target
    Edge Cases: if the nums array is empty -> return [-1, -1]
                if the nums array has only one element -> return [-1, -1]

Plan: 
    1. create a current int and a sum int
    2. Two for loop going through until the last element of the array. Starting with the first element of the array. We will be adding and then comparing to the target

Implement:
'''

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sum = 0
        for i in range(len(nums)):
            # Start the inner loop right after index i
            for j in range(i + 1, len(nums)):
                sum = nums[i] + nums[j]
                if sum == target:
                    return [i,j]
        return [-1, -1]

        
        