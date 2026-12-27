class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        ns=''
        for i in s:
            if 'a' <= i <= 'z' or '0' <= i <= '9':
                ns+=i
        return ns==ns[::-1]