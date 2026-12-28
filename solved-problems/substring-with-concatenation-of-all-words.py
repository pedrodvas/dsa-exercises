class Solution:
    def findSubstring(self, s: str, words: list[str]) -> list[int]:
        ret_list = []
        word_size = len(words[0])
        words_dict = {}
        for i in words:
            if i in words_dict:
                words_dict[i] += 1
            else:
                words_dict[i] = 1
        
        for i in range(word_size):
            valid_word_count = 0
            total_word_count = len(words)
            p1 = i
            p2 = i
            s_bound = len(s)
            while p2 < s_bound:
                if valid_word_count == len(words) and p2 - p1 == len(words)*len(words[0]):
                    ret_list.append(p1)
                if valid_word_count < total_word_count:
                    p2 += word_size
                    curr_word = s[p2-word_size:p2]
                    if curr_word in words_dict:
                        words_dict[curr_word] -= 1
                        if words_dict[curr_word] >= 0:
                            valid_word_count += 1
                else:
                    p1 += word_size
                    curr_word = s[p1-word_size:p1]
                    if curr_word in words_dict:
                        words_dict[curr_word] += 1
                        if words_dict[curr_word] > 0:
                            valid_word_count -= 1

            while p1 < s_bound:
                if valid_word_count == len(words) and p2 - p1 == len(words)*len(words[0]):
                    ret_list.append(p1)
                p1 += word_size
                curr_word = s[p1-word_size:p1]
                if curr_word in words_dict:
                    words_dict[curr_word] += 1
                    if words_dict[curr_word] > 0:
                        valid_word_count -= 1
        return ret_list

    def findSubstring0(self, s: str, words: list[str]) -> list[int]:
        indexes_list = []
        words_dict = {}
        for i in words:
            if i in words_dict:
                words_dict[i] += 1
            else:
                words_dict[i] = 1

        if s == '' or s == None:
            return indexes_list

        i = 0
        size_concatenated = len(words)*len(words[0])
        while i < len(s) - size_concatenated + 1:
            if check_concatenated(i, words_dict, len(words), len(words[0]), s):
                indexes_list.append(i)
            i += 1

        return indexes_list
    
def check_concatenated(start, words_dict, n_words, word_size, s):
    i = 0
    to_see_here_dict = {}
    end = start + n_words*word_size
    while start + i < end:
        curr_word = s[start+i:start+i+word_size]
        if curr_word in words_dict:
            if curr_word in to_see_here_dict:
                to_see_here_dict[curr_word] += 1
            else:
                to_see_here_dict[curr_word] = 1
            i += word_size
        else:
            return False
    if to_see_here_dict == words_dict:
        return True
    return False