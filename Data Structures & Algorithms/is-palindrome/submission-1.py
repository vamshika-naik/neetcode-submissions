class Solution:
    def isPalindrome(self, s: str) -> bool:
        if not s:
            return True
        n = ''
        for c in s:
            if c.isalnum():
                n += c.lower()
        return n == n[::-1]