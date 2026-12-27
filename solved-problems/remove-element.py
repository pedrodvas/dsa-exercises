class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        '''
        in this problem I will use a two pointer approach
        so that I can put elements inside the bounds of
        the list without having to do O(n) operations
        '''
        if nums == None:
            return None
        if nums == []:
            return None
        p1 = 0
        p2 = len(nums) - 1
        while p1 != p2:
            if nums[p2] == val:
                p2 -= 1
            elif nums[p1] == val:
                nums[p1], nums[p2] = nums[p2], nums[p1]
            else:
                p1 += 1

        i = len(nums)-1
        while i>= 0 and nums[i] == val:
            nums.pop()
            i -= 1