class Solution(object):
    def minimumBuckets(self, hamsters):
        bucket = 0
        h = list(hamsters)
        for i in range(len(h)):
            if h[i]=='H':
                if i > 0 and h[i - 1] == 'B':
                    continue
                if i + 1 < len(h) and h[i + 1] == '.':
                    h[i + 1] = 'B'
                    bucket += 1
                elif i > 0 and h[i - 1] == '.':
                    h[i - 1] = 'B'
                    bucket += 1
                else:
                    return -1
        return bucket
                    
