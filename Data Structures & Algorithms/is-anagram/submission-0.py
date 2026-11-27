class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
            check_s = {}
            check_t = {}
            
            for letter in s:
                if letter in check_s:
                    check_s[letter] +=1
                else:
                    check_s[letter] = 1
            for letter in t:
                if letter in check_t:
                    check_t[letter] +=1
                else:
                    check_t[letter] = 1
            return check_s == check_t