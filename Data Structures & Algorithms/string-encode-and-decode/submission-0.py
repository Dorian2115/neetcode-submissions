class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ''
        for string in strs:
            encoded += str(len(string)) + ";" + string
        return encoded

    def decode(self, s: str) -> List[str]:
        print(s)
        decoded, i = [], 0
        while i < len(s):
            j = i
            while s[j] != ";":
                j += 1
            hop = int(s[i:j])+1
            string = ''
            for k in range(1, hop):
                string += s[j+k]
            decoded.append(string)
            i=j+hop
        return decoded                 

