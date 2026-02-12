from sys import argv
from pathlib import Path
from colorama import Fore, init

init(autoreset=True)

def main():
    if len(argv) == 1:
        print("Path is not included")
        return None

    directory_path = argv[1]
    root_directory_path = Path(directory_path)

    if not root_directory_path.exists():
        print("Path does not exist")
        return None

    print(Fore.BLUE + f"📦 {root_directory_path.name}")
    show_directory_structure(root_directory_path)

def show_directory_structure(directory_path, prefix=""):
    children = sorted(directory_path.iterdir(), key=lambda x: (x.is_file(), x.name.lower()))

    for index, child in enumerate(children):
        is_last = index == len(children) - 1

        connector = "┗ " if is_last else "┣ "
        next_prefix = prefix + ("   " if is_last else "┃ ")

        if child.is_dir():
            print(Fore.BLUE + prefix + connector + f"📂 {child.name}")
            show_directory_structure(child, next_prefix)
        else:
            print(Fore.GREEN + prefix + connector + f"📜 {child.name}")

if __name__ == "__main__":
    main()
