class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)
        for i in range(len(strs)):
            total = [0] * 26
            for c in strs[i]:
                total[ord(c) - ord('a')] += 1
            anagrams[tuple(total)].append(strs[i])
        return list(anagrams.values())