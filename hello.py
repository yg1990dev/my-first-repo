import platform
import sys


def main() -> None:
    print("Hello, YG! This is my first repo.")
    print(f"Python  : {sys.version.split()[0]}")
    print(f"Platform: {platform.system()} {platform.release()}")
    print("Repo    : yg1990dev/my-first-repo")
    print("Line    : 这是我自己加的")
    print("Author  : YG")
if __name__ == "__main__":
    main()
