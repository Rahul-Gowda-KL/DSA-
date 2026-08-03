class Solution:
    def minimumOperations(self, nums: List[int], target: List[int]) -> int:
        prev =0 
        ans=0
        for n,t in zip(nums,target):
            diff = t-n
            if diff>=0 and prev>=0:
                ans+=max(0,diff-prev)
            elif diff<=0 and prev<=0:
                ans+=max(0,prev-diff)
            else:
                ans+=abs(diff)
            prev = diff
        return ans
        