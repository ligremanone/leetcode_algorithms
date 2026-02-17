from collections import Counter


# https://leetcode.com/problems/ransom-note/description/
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        ransom_note_cnt = Counter(ransomNote)
        magazine_cnt = Counter(magazine)
        for note, cnt in ransom_note_cnt.items():
            if magazine_cnt[note] < cnt:
                return False
        return True
