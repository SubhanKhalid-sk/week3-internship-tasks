import os

file_path = "merged.txt"

if not os.path.exists(file_path):
    with open(file_path, "w") as f:
        f.write("This is merged file.\nIt contains text from two files.")

with open(file_path, "r") as f:
    content = f.read()

line_count = content.count("\n") + (1 if content else 0)
word_count = len(content.split())
char_count = len(content)

print(f"Lines: {line_count}")
print(f"Words: {word_count}")
print(f"Characters: {char_count}")