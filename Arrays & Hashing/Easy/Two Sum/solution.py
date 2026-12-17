class Solution(object):
    def twoSum(self, nums, target):
        freq={}
        for i in range(len(nums)):
            n=target-nums[i]
            if n in freq:
                return(freq[n],i)
            else:
                freq[nums[i]]=i
        