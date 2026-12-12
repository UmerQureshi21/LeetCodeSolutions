class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        lp = 0 - len(s1)
        rp = 0
        have = {char : 0 for char in s1}
        need = {}
        for char in s1:
            need[char] = need.get(char,0) + 1
        need_count = len(need)
        have_count = 0
            
        print(f"need: {need}")
        while rp < len(s2):
            print(f"have: {have}")
            char = s2[rp]
            print(f"char: {char}")
            if char in have:
                print("char is in have")
                have[char] = have[char] + 1
                if have[char] == need[char]:
                    have_count += 1
            prev_char = s2[lp] if lp >= 0 else None
            if prev_char in have:
                if have[prev_char] == need[prev_char]:
                    have_count -= 1
                have[prev_char] = have[prev_char] - 1
            if have_count == need_count:
                return True                      

            rp += 1
            lp += 1
        return False
            
s1 = "ab"
s2 = "eidboaooo"
print(Solution().checkInclusion(s1, s2))  # expected: true