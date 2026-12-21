def reverseVowels(self, s: str) -> str:
        n = len(s)
        if n < 2:
            return s
        is_vowel = [False] * 128
        for ch in "aeiouAEIOU":
            is_vowel[ord(ch)] = True
        chars = list(s)
        left, right = 0, n - 1
        while left < right:
            while left < right and not is_vowel[ord(chars[left])]:
                left += 1
            while left < right and not is_vowel[ord(chars[right])]:
                right -= 1
            if left < right:
                chars[left], chars[right] = chars[right], chars[left]
                left += 1
                right -= 1
        return "".join(chars)