class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        if k==0 or len(nums)<2:
            return False
        last_seen=dict()
        for index,item in enumerate(nums):
            if item in last_seen and abs(index-last_seen[item])<=k:
                return True
            last_seen[item]=index

        return False