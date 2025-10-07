def get_cats_info(path_to_file):
    cats_info = []
    try:
        with open(path_to_file, 'r', encoding='utf-8') as file:
            for line in file:
                    splited_line = line.strip().split(',')
                    if len(splited_line) != 3:
                        print(f"Warning: Incorrect format of line → {line.strip()}")
                        continue
                    cats_info.append({"id": splited_line[0], "name": splited_line[1], "age": splited_line[2]})
            return cats_info
    except FileNotFoundError:
        print(f"Error: The file {path_to_file} was not found.")
        return []
    

cats_info = get_cats_info("./goit-pycore-hw-04/2-task/cats.txt")
print(cats_info)