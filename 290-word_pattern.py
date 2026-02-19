class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = {}
        string_words = s.split()

        if len(pattern) != len(string_words):
            return False

        for i,n in enumerate(pattern):
                        # If the pattern character exists but does not map to the current word

            if n in words and string_words[i] != words[n]:
                return False

                            # If the word is already mapped to a different pattern character

            if string_words[i] in words.values() and words.get(n) !=            string_words[i]:
                return False
            words[n]=string_words[i]
            
        return True




    # Solution 2    
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()

        if len(words) != len(pattern):
            return False
        
        charToWord = {}
        wordToChar = {}

        for c, w in zip(pattern, words):
            if c in charToWord and charToWord[c] != w:
                return False
            if w in wordToChar and wordToChar[w] != c:
                return False
            
            charToWord[c] = w
            wordToChar[w] = c
        
        return True