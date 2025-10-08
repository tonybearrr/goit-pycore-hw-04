import sys
from pathlib import Path
from colorama import Fore, Style

def main():
    path = ''
    if len(sys.argv) > 1:
        path = sys.argv[1]
    
    directory = Path(path)
    if not directory.exists():
        print(f"{Fore.RED} [ERROR]: {Style.RESET_ALL}The path '{path}' does not exist.")
        return
    if not directory.is_dir():
        print(f"{Fore.RED} [ERROR]: {Style.RESET_ALL}The path {path} is not a valid directory.")
        return
    print(f"📁 {Fore.BLUE}{directory.name}/{Style.RESET_ALL}")
    print_tree(directory)

def print_tree(directory, space = ""):
    for item in directory.iterdir():
        if item.is_dir():
            print(f"{space}    📁 {Fore.BLUE}{item.name}/{Style.RESET_ALL}")
            print_tree(item, space + "    ")
        else:
            print(f"{space}    📄 {Fore.GREEN}{item.name}{Style.RESET_ALL}")

if __name__ == "__main__":
    main()