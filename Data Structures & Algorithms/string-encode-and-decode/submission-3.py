class Solution:
    def encode(self, strs: List[str]) -> str:
        chunks = []
        for s in strs:
            chunks.append(str(len(s)) + "#" + s)

        return "".join(chunks)

    def decode(self, s: str) -> List[str]:
        decoded_string = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            
            length = int(s[i : j])
            i = j + 1

            decoded_string.append(s[i : i + length])
            i += length

        return decoded_string