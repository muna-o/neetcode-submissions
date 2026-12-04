class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs[0]:
            return ""

        reference = strs[0]

        for i, char in enumerate(reference):

            for word in strs[1:]:
                if i >= len(word) or word[i] != char:
                    return reference[:i]

        return reference
        