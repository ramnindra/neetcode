class Solution:
    def isPalindrome(self, s: str) -> bool:
        start = 0
        end = len(s) - 1
        while start < end:
            if s[start].lower() == s[end].lower():
                start = start + 1
                end = end - 1
            elif not s[start].isalnum():
                start = start + 1
            elif not s[end].isalnum():
                end = end - 1
            else:
                return False
        return True
    
        