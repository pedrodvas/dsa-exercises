class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        '''
        this could be done really easily with
        import bisect
        but I will code this by hand in order
        to practice better my coding skills
        '''
        p1 = 0
        p2 = len(nums)-1

        not_found = True

        while not_found and p2 - p1 > 2:
            mid = (p2+p1)//2
            
            if nums[mid] == target:
                not_found = False
                '''
                now bin search from p1->mid
                and from mid->p2
                '''

            elif nums[mid] < target:
                p1 = mid
            else: #mid > target
                p2 = mid

        first = -1
        i = p1
        while i <= p2:
            if nums[i] == target:
                first = i
                i = p2 + 1
            i += 1

        second = -1
        i = p2
        while i >= p1:
            if nums[i] == target:
                second = i
                i = p1 -1
            i -= 1

        return [first,second]