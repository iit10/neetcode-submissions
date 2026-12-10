class Solution:
    def isPalindrome(self, s: str) -> bool:
        newstr ="".join(char for char in s if char.isalnum())
        L = 0
        R = len(str(newstr)) -1
        while L < R:
            if newstr[L].lower() != newstr[R].lower():
                return False
            else:
                L+= 1
                R-= 1
        return True
        
        