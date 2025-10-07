from pathlib import Path

def total_salary(path_to_file):
    try:
        with open(path_to_file, 'r', encoding='utf-8') as file:
            content = file.readlines()
            total = 0
            average = 0

            for line in content:
                try:
                    splited_line = line.strip().split(',')
                    total += int(splited_line[1])
                except ValueError:
                    print(f"Warning: Could not convert line to int: {splited_line[1].strip()}")

            average = total // len(content)
            return (total, average)
    except FileNotFoundError:
        print(f"Error: The file {path_to_file} was not found.")
        return (0, 0)

total, average = total_salary("./goit-pycore-hw-04/1-task/salaries.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")