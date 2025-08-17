class Codec:

    def encode(self, strs):
        """Encodes a list of strings to a single string.
        """
        encoded_string = ""
        for s in strs:
            encoded_string += str(len(s)) + '#' + s
        return encoded_string

    def decode(self, s):
        """Decodes a single string to a list of strings.
        """
        decoded_list = []
        i = 0
        while i < len(s):
            # Read the length prefix up to '#'
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            j += 1  # move past '#'
            string = s[j:j + length]
            decoded_list.append(string)
            i = j + length
        return decoded_list