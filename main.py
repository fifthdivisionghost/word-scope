import wordscope


def load(prompt):
    path = input(prompt).strip()
    try:
        return wordscope.read_lines(path)
    except FileNotFoundError:
        print(f"No file called {path!r}.")
    except (OSError, UnicodeDecodeError):
        print(f"{path!r} could not be read as text.")
    return None


def main():
    while True:
        choice = input("\n1) Analyse a file  2) Compare two files  q) Quit: ").strip()
        if choice == "1":
            lines = load("File: ")
            if lines is None:
                continue
            for name, value in wordscope.summary(lines).items():
                print(f"{name.title():<8}: {value}")
            print("\nTop words")
            top = wordscope.top_words(wordscope.words("\n".join(lines)))
            print(*wordscope.bar_chart(top), sep="\n")
        elif choice == "2":
            first, second = load("First file: "), load("Second file: ")
            if first is None or second is None:
                continue
            shared, only_a, only_b = wordscope.compare(
                wordscope.words("\n".join(first)), wordscope.words("\n".join(second)))
            print("Shared     :", ", ".join(sorted(shared)) or "none")
            print("Only first :", ", ".join(sorted(only_a)) or "none")
            print("Only second:", ", ".join(sorted(only_b)) or "none")
        elif choice == "q":
            break
        else:
            print("Pick 1, 2 or q.")


if __name__ == "__main__":
    main()
