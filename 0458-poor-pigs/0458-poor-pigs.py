class Solution:
    def poorPigs(self, buckets: int, minutesToDie: int, minutesToTest: int) -> int:
        outcomes=minutesToTest//minutesToDie+1
        pigs=0
        while outcomes**pigs<buckets:
            pigs+=1
        return pigs