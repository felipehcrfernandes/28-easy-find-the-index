class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if needle not in haystack:
            return -1
        return haystack.index(needle)
    def strStr_algorithm(self, haystack: str, needle: str) -> int:
        length = len(needle)
        for i in range(len(haystack) - length + 1):
            if needle == haystack[i:i+length]:
                return i

        return -1



S = Solution()
haystack = "casa"
needle = "sa"
print(len(haystack) - len(needle) + 1)
print(haystack[1:3])
print(S.strStr_algorithm(haystack, needle))