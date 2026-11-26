# Input: s = "abcabcbb"  
# Output: 3  
# Explanation: "abc" is the longest substring without repeating characters.

# Input: s = "bbbbb"  
# Output: 1  
# Explanation: "b"

# Input: s = "pwwkew"  
# Output: 3  
# Explanation: "wke"

def length_of_longest_substring(s: str) -> int:
    seen = set()
    start = 0
    max_len = 0

    for i in range(len(s) - ):
        if s[i] not in seen:
            seen.add(s[i])
