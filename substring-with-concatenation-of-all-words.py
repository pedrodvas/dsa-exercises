class Solution:
    def findSubstring(self, s: str, words: list[str]) -> List[int]:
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
        print(f"concatenated size: {size_concatenated}")
        while i < len(s) - size_concatenated + 1:
            print(f"s size is {len(s)}")
            print(f"i execution at i={i}")
            if check_concatenated(i, words_dict, len(words), len(words[0]), s):
                indexes_list.append(i)
            i += 1

        return indexes_list
    
def check_concatenated(start, words_dict, n_words, word_size, s):
    i = 0
    to_see_here_dict = words_dict.copy()
    end = start + n_words*word_size
    while start + i < end:
        curr_word = s[start+i:start+i+word_size]
        if curr_word in to_see_here_dict:
            to_see_here_dict[curr_word] -= 1
            if to_see_here_dict[curr_word] == 0:
                to_see_here_dict.pop(curr_word)
            i += word_size
        else:
            return False
    return True