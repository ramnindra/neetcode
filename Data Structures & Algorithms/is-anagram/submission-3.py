class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if s is None and t is None:
            return True
        if s is None or t is None:
            return False
        if len(s) != len(t):
            return False
        counter = {}
        for char in s:
            if char not in counter.keys():
                counter[char] = 1
            else:
                counter[char] += 1
        for char in t:
            if char in counter.keys():
                counter[char] -= 1
                if counter[char] == 0:
                    counter.pop(char)
            else:
                return False
        
        return True