# import shutil
#
# def read_scores(filename):
#     students = []
#     with open(filename, "r", encoding="utf-8") as f:
#         for line in f:
#             line = line.strip()
#             if not line:
#                 continue
#
#             if "_" in line:
#                 name, score = line.rsplit("_", 1)
#                 name = name.strip()
#                 try:
#                     score = int(score.strip())
#                 except ValueError:
#                     continue
#                 students.append([name, score])
#     return students
#
# def increase_scores(students, threshold=80, add=5, cap=100):
#     new_students = []
#     for name, score in students:
#         if score < threshold:
#             score = min(cap, score + add)
#         new_students.append([name, score])
#     return new_students
#
# def write_scores(filename, students):
#     # Zaxira nusxa saqlaymiz
#     shutil.copyfile(filename, filename + ".bak")
#     with open(filename, "w", encoding="utf-8") as f:
#         for name, score in students:
#             f.write(f"{name} - {score} \n")
#
# if __name__ == "__main__":
#     fname = "grades.txt"
#     students = read_scores(fname)
#     print("Oldingi ma'lumotlar:")
#     for n,s in students:
#         print(f"  {n} - {s}")
#     updated = increase_scores(students, threshold=80, add=5)
#     print("\nO'zgartirilgah ma'lumotlar:")
#     for n,s in updated:
#         print(f"  {n} - {s}")
#
#     write_scores(fname, updated)
#     print(f"\nYozildi: {fname} (zaxira: {fname}.bak)")
#
