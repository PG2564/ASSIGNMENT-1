def read_entire_file(filename):
    with open(filename, "r") as file:
        return file.read()


def read_line_by_line(filename):
    with open(filename, "r") as file:
        for line in file:
            print(line.strip())


def read_lines_into_list(filename):
    with open(filename, "r") as file:
        return file.readlines()


def main():
    filename = "sample.txt"

    try:
        print("----- READ ENTIRE FILE -----")
        content = read_entire_file(filename)
        print(content)

        print("\n----- READ LINE BY LINE -----")
        read_line_by_line(filename)

        print("\n----- READ INTO LIST -----")
        lines = read_lines_into_list(filename)
        print(f"Total lines: {len(lines)}")

    except FileNotFoundError:
        print("Error: File not found.")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    main()
