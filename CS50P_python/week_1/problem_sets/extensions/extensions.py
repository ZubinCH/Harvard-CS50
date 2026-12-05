file_name = input("File name: ").strip()

FILE_TYPES = [".gif", ".jpg", ".jpeg", ".png", ".pdf", ".txt", ".zip"]

file_type_exists = False
for file_type in FILE_TYPES:
    if file_type in file_name[-5:]:
        print("image/" + file_type[1:])
        file_type_exists = True

if not file_type_exists:
    print("application/octet-stream")

