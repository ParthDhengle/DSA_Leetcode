class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        n=len(haystack)
        m=len(needle)

        for i in range(n):
            if haystack[i]==needle[0] and n-i>=m:
                # print(haystack[i], " ", needle[0])
                # print('start')
                j=0
                while j<m:
                    print(haystack[i+j], " ", needle[j])
                    if haystack[i+j]!=needle[j]:
                        break
                    j+=1
                print("---")
                if j==m:
                    return i
        return -1