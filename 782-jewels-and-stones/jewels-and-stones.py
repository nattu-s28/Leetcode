class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        freq = {}
        count = 0
        for i in stones:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
        for i in jewels:
            if i in freq:
                count += freq[i]
        return count