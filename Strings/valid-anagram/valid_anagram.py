# Solution 1: Classic Counting Solution


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        anagram = True
        if len(s) != len(t):
            anagram = False
        sdict = {}
        for c in s:
            if c in sdict:
                sdict[c] += 1
            else:
                sdict[c] = 1
        for c in t:
            if c not in sdict:
                anagram = False
                break
            sdict[c] -= 1
            if sdict[c] < 0:
                anagram = False
                break
        
        return anagram

# Solution 2: ASCII + Counting Sort (-ish)
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        freq = [0] * 26
        
        for ch in s:
            freq[ord(ch) - ord('a')] += 1
        
        for ch in t:
            freq[ord(ch) - ord('a')] -= 1
        
        for c in freq:
            if c != 0:
                return False
        return True


# Bonus: Handling cases, accents, spaces)

from collections import Counter
import unicodedata

def is_anagram(s: str, t: str, *, case_sensitive: bool = True, normalize_unicode: bool = False) -> bool:
    """
    Returns True if s and t are anagrams.
    Options:
      - case_sensitive: compare 'A' and 'a' as different if True.
      - normalize_unicode: apply NFKD normalization (useful for accented chars).
    """
    if not case_sensitive:
        s, t = s.lower(), t.lower()
    if normalize_unicode:
        s = unicodedata.normalize("NFKD", s)
        t = unicodedata.normalize("NFKD", t)

    # Early exit helps on mismatched lengths
    if len(s) != len(t):
        return False

    return Counter(s) == Counter(t)