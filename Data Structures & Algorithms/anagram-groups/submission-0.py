class Solution:
    from collections import defaultdict

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)
        for i, v in enumerate(strs):
            anagrams["".join(sorted(v))].append(v)
        return list(anagrams.values())