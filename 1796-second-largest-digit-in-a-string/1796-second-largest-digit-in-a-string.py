class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        l=[]
        num='1234567890'
        for i in s:
            if i not in l and i in num:
                l.append(i)
        if len(l)<2:
            return -1

        l=sorted(l)
        return int(l[-2])