class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        '''
        I will use a two pointer approach. The first one
        is the modifier, which will update its value
        whenever p2 sees a diferent number, and then walk.

        we then will return the value stored in p1.
        '''
        p1 = p2 = 0
        curr_val = None
        length = len(nums)

        while p2 < length:
            if nums[p2] != curr_val:
                nums[p1] = nums[p2]
                curr_val = nums[p2]
                p1 += 1
            p2 += 1

        return p1