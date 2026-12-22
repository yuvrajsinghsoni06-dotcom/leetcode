class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = "".join(char.lower() for char in s if char.isalnum())
        new_s = cleaned[::-1]

        if new_s == cleaned:
            return True
        else:
            return False