from pathlib import Path

def total_salary(path_to_file):
    try:
        total = 0
        average = 0
        count = 0

        with open(path_to_file, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                
                if not line:
                    continue

                try:
                    splited_line = line.strip().split(',')
                    
                    if len(splited_line) != 2:
                        print(f"Warning: wrong format of line '{line}'")
                        continue

                    total += float(splited_line[1])
                    count += 1

                except ValueError:
                    print(f"Warning: Could not convert salary: {splited_line[1].strip()}")
                    continue
                if count == 0:
                    print("No valid salary data found.")
                    return (0, 0)
            average = total / count
            return (total, average)
        
    except FileNotFoundError:
        print(f"Error: The file {path_to_file} was not found.")
        return (0, 0)

total, average = total_salary("/Users/antonbulavenko/Desktop/Neoversity/goit-pycore-hw-04/1-task/salaries.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")