import argparse
from analyzer import analyze
from display import show_results, show_error


def read_file(filepath):
    """Read a file and return its contents as a string.

    Error handling happens here — at the system boundary.
    """
    try:
        with open(filepath, "r") as f:
            return f.read()
    except FileNotFoundError:
        show_error(f"File not found: {filepath}")
        return None
    except (IOError, OSError) as e:
        show_error(f"Could not read file: {e}")
        return None


def main():
    parser = argparse.ArgumentParser(
        prog="text-analyzer",
        description="Analyze a text file and show statistics"
    )
    parser.add_argument("file", help="Path to the text file to analyze")
    args = parser.parse_args()

    text = read_file(args.file)
    if text is None:
        return

    results = analyze(text)
    show_results(args.file, results)


if __name__ == "__main__":
    main()
