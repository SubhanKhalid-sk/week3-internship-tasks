import os

src1 = "file1.txt"
src2 = "file2.txt"
dst  = "merged.txt"

if not os.path.exists(src1):
    with open(src1, "w") as f:
        f.write("This is file 1.\nIt has some sample text.")

if not os.path.exists(src2):
    with open(src2, "w") as f:
        f.write("This is file 2.\nIt also has some sample text.")

with open(src1, "r") as f1, open(src2, "r") as f2, open(dst, "w") as out:
    out.write(f1.read())
    out.write("\n")
    out.write(f2.read())

print("Merge complete. Files created if they did not exist.")