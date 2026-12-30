class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}
        newarr = []
        for i in arr:
            if i not in freq:
                freq[i] = 1
            else:
                freq[i]+=1
        for keys,values in freq.items():
            if values== 1:
                newarr.append(keys)
        
        if len(newarr) >=k:
            return newarr[k-1]
        return ""