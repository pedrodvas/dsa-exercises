class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        '''
        strategy:
        setup our dict with the first list of numbers
        it will be
        value : key in our list of numbers

        then we do a linear search in our
        combinations of 
        [i, j] for
        i -> first index in nums
        j -> second index in nums
        '''

        nums_dict = {}
        #build dict
        for i in range(len(nums)):
            nums_dict[nums[i]] = i
        a = []

        #search through combinations
        #create returnable list
        return_list: list[list[int]]
        return_list = []
        seen = set() #we will use a nums[i]*nums[j]*nums[k] hash
        for i in range(len(nums)):
            if nums[i] in seen:
                continue
            for j in range(i+1,len(nums)):
                if -(nums[i]+nums[j]) in nums_dict:
                    num1, num2, num3 = nums[i],nums[j],-(nums[i]+nums[j])
                    if i==nums_dict[num3] or j==nums_dict[num3]:
                        continue
                    combination = sorted([num1,num2,num3])
                    combination = tuple(combination)
                    if combination in seen:
                        continue
                    seen.add(combination)
                    seen.add(nums[i])
                    return_list.append([num1, num2, num3])

        return return_list