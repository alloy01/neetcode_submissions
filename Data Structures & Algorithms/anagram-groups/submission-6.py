class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map = defaultdict(list)

        for s in strs:
            sortS = "".join(sorted(s))
            hash_map[sortS].append(s)
        
        return list(hash_map.values())