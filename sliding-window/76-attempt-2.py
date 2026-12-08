from collections import Counter, deque

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        have_count = 0
        have = {char : 0 for char in t}
        need = Counter(t)
        need_count = len(need)
        result = (float("-inf"),float("inf"))
        lp = 0
        rp = 0
        for i, char in enumerate(s):
            if char in have:
                print(f"{char} is in have!")
                have[char] = have[char] + 1
                print(f"have: {have}")
                print(f"need: {need}")
                if have[char] == need[char]:
                    have_count += 1
                    print(f"Have count: {have_count}")
                while have_count == need_count and lp < len(s):
                    print("Hello")
                    if rp - lp <= result[1] - result[0]:
                        result = (lp,rp)
                    if s[lp] in have:
                        have[s[lp]] = have[s[lp]] - 1
                        if have[s[lp]] < need[s[lp]]:
                            have_count -= 1
                    lp += 1
            rp += 1
        return "" if result == (float("-inf"),float("inf")) else s[result[0]:(1 + result[1])]
        
    def minWindowMine(self, s: str, t: str) -> str:

        if len(s) < len(t):
            return ""
        if len(s) == len(t) == 1:
            if s != t:
                return ""
            else:
                return s

        counts = Counter(t)
        # counts = {}
        # for char in s:
        #     if not char in counts and char in t_counts:
        #         counts[char] = 1
        #     elif char in t_counts:
        #         counts[char] = counts[char] + 1
        
        #this is a good ass solution im proud of this deque implementation
        dq = deque()
        empty_t = {}
        for c in counts:
            empty_t[c] = 0
            
        for i,char in enumerate(s):
            if counts != empty_t and char in counts:
                dq.append((char,i))
                counts[char] = counts[char] - 1
                print(f"counts: {counts}")
            elif char in counts:
                if dq[0][0] == char:
                    while len(dq) >= len(t):
                        dq.popleft()
                dq.append((char,i))
                print(f"deque after appending already seen: {dq}")
                        
        print(f"empty_t: {empty_t}")
        return s[dq[0][1]:(1 + dq[-1][1])]
            
    
    

s = "ab"
t = "A"
sol = Solution()

print(sol.minWindow(s,t))