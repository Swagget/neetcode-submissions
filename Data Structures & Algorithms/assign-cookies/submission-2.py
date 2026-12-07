class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort()
        s.sort()

        cookie_index = len(s)-1
        child_index = len(g)-1

        satisfied = 0

        while cookie_index >= 0 and child_index >= 0:
            if s[cookie_index] >= g[child_index]:
                satisfied += 1
                cookie_index -= 1
                child_index -= 1
            else:
                child_index -= 1
        
        return satisfied