class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        bag=defaultdict(int)
        for each in nums:
            bag[each]+=1
        temp=sorted(bag.items(), key=lambda x: x[1], reverse=True)[:k]
        ans=[each[0] for each in temp]
        return ans