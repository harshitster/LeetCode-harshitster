class Solution:
    def reverseVowels(self, s: str) -> str:
        st = {'a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'}
        stack = []
        s = list(s)

        for c in s:
            if c in st:
                stack.append(c)

        for i in range(len(s)):
            if s[i] in st:
                s[i] = stack.pop()

        return "".join(s)