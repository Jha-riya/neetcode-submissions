class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(char.lower() for char in s if char.isalnum())
        reversed_s = "".join(reversed(s))
        if(reversed_s == s):
            return True
        else:
            return False