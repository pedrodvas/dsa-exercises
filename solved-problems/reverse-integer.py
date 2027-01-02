class Solution:
    def reverse(self, x: int) -> int:
        if x < 0:
            negative = True
            x *= -1
        else:
            negative = False
        stringified = str(x)

        print(stringified)
        
        ret_list = []

        for i in range(len(stringified)-1, -1, -1):
            print(f"appending {stringified[i]}")
            ret_list.append(stringified[i])


        print(ret_list)

        sum = 0

        for i in range(len(ret_list)):
            sum *= 10
            if negative:
                if -2**31 - sum > -int(ret_list[i]):
                    return 0
                sum -= int(ret_list[i])
            else:
                if 2**31-1 - sum < int(ret_list[i]):
                    return 0
                sum += int(ret_list[i])

        return sum