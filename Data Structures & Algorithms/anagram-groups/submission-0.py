class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        MyHashAlphab = [[0] * 26 for i in range (len(strs))]
        groups = {}
        temp = len(strs)
        for i in range (temp):
            for letter in strs[i]:
                MyHashAlphab[i][ord(letter) - ord('a')] += 1

            keys = tuple(MyHashAlphab[i])
            if keys not in groups:
                groups[keys] = []
            groups[keys].append(strs[i])
        return list(groups.values())