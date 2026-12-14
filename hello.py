import platform
import sys


def main() -> None:
    print("Hello, this is my first repo.")
    print(f"Python  : {sys.version.split()[0]}")
    print(f"Platform: {platform.system()} {platform.release()}")


if __name__ == "__main__":
    main()
