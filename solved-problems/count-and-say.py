class Solution:
    def countAndSay(self, n: int) -> str:
        if n == 1:
            return "1"
        pre_encoded = self.countAndSay(n-1)
        ret_list = []
        curr_digit = pre_encoded[0]
        same_digit_count = 1
        i = 1
        while i < len(pre_encoded):
            if pre_encoded[i] != curr_digit:
                ret_list.append(str(same_digit_count))
                ret_list.append(curr_digit)
                curr_digit = pre_encoded[i]
                same_digit_count = 1
            else:
                same_digit_count += 1
            i += 1

        ret_list.append(str(same_digit_count))
        ret_list.append(curr_digit)
                        
        return "".join(ret_list)