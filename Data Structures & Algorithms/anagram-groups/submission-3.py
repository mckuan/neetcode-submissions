class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # map freqmap to list 

        freqMap = {} 

        # for each word if freqmap is in map
        # 
        for word in strs: 
            freq = [0] * 26
            for c in word: 
                freq[ord(c) - ord('a')] += 1
            
            key = tuple(freq)
            if key not in freqMap:
                freqMap[key] = []
            freqMap[key].append(word)
            
        
        return list(freqMap.values())