class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        lastindex = {}

        for i,c in enumerate(s):
            lastindex[c] = i
        res = []
        size = 0
        end = 0

        for i,c in enumerate(s):
            size +=1
            end = max(end,lastindex[c])

            if i == end:
                res.append(size)
                size = 0
        return res

# create a hashmap to count for last index of a character and then we iterate through s while increasing the size and update end to the max of the last index of the distinct c that we get and partition when i == end and append size to res