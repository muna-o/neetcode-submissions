class Solution:
    def validPalindrome(self, s: str) -> bool:

        def is_pal_range(lo: int, hi: int) -> bool:
            while lo < hi:
                if s[lo] != s[hi]:
                    return False
                lo += 1
                hi -= 1
            return True

        left = 0
        right = len(s) - 1

        while left < right:
            if s[left] != s[right]:
                return is_pal_range(left + 1, right) or \
                    is_pal_range(left, right - 1)
            left += 1
            right -= 1

        return True
        