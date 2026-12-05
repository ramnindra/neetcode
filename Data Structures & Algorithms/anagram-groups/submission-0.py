from collections import Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        counterMap = {}
        for str in strs:
            sorted_tuple = tuple(sorted(Counter(str).items()))
            if sorted_tuple in counterMap:
                counterMap[sorted_tuple].append(str)
            else:
                counterMap[sorted_tuple] = [str]
        result = []

        for values in counterMap.values():
            result.append(values)
        
        return result