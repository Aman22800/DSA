
class Solution:
    def compress(self, chars: list[str]) -> int:
        insert = 0  # Position where the next compressed character should be written
        i = 0       # Pointer to traverse the original array

        while i < len(chars):
            group = 1  # Count consecutive occurrences of the current character

            # Find the total number of consecutive identical characters
            while (i + group) < len(chars) and chars[i + group] == chars[i]:
                group += 1

            # Write the character at the next available position
            chars[insert] = chars[i]
            insert += 1

            # If the character occurs more than once, write its count
            if group > 1:
                string = str(group)  # Convert count into a string (e.g. 12 -> "12")

                # Insert each digit of the count into the array
                chars[insert:insert + len(string)] = list(string)
                insert += len(string)

            # Skip the entire group since we have already processed it
            i += group

        # Return the length of the compressed portion of the array
        return insert
