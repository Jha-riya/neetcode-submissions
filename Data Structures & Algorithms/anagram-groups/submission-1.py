from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_map = defaultdict(list)
        result =[]

        for str in strs:
            sorted_str = tuple(sorted(str))
            anagram_map[sorted_str].append(str)

        # print(anagram_map)
        for value in anagram_map.values():
            result.append(value)

        return result