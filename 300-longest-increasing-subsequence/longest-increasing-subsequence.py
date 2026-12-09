class Solution(object):
    def lengthOfLIS(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
       
        lis = []

        for num in nums:
            pos = bisect_left(lis, num)

            if pos == len(lis):
                lis.append(num)
            else:
                lis[pos] = num

        return len(lis)