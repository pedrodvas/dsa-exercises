class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        p1 = 0
        p2 = len(nums)-1

        while p2-p1 > 2:
            mid = (p2+p1)//2

            if nums[mid] == target:
                return mid

            elif nums[mid] > target:
                p2 = mid

            else: #nums[mid] < target
                p1 = mid

        i = p1
        while i <= p2:
            if nums[i] >= target:
                return i
            i += 1
        return i