class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for word in strs:
            result += f"{len(word)}#" + word
        return result
                    

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            # read the digits until we hit '#'
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])

            # the word starts right after '#' and is `length` long
            word = s[j + 1 : j + 1 + length]
            result.append(word)

            # jump to the start of the next length prefix
            i = j + 1 + length
        return result
