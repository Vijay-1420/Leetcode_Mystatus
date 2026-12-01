class Solution:
    def numRabbits(self, answers: list[int]) -> int:
        
        freq = {}

        for num in answers:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1

        total = 0

        for num in freq:
            group = num + 1
            count = freq[num]

            groups = (count + group - 1) // group

            total += groups * group

        return total