class Solution:
    def strStr(self, haystack: str, needle: str) -> int:

        i = 0
        while i < len(haystack):
            if search_needle(i, needle, haystack):
                return i
            i += 1
        return -1

def search_needle(start: int, needle: str, haystack: str):
    end = start+len(needle)
    i = 0
    while i+start < end and i+start<len(haystack):
        if needle[i] != haystack[i+start]:
            return False
        i += 1
    if i != len(needle):
        return False
    return True