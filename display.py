def show_results(filename, results):
    """Print analysis results in a clean, readable format."""
    print()
    print(f"  Analysis of: {filename}")
    print(f"  {'=' * 50}")
    print()

    print(f"  {'Lines:':<25} {results['lines']:>10}")
    print(f"  {'Words:':<25} {results['words']:>10}")
    print(f"  {'Characters:':<25} {results['characters']:>10}")
    print(f"  {'Avg words per line:':<25} {results['avg_words_per_line']:>10}")
    print()

    print(f"  Top {len(results['most_common'])} most common words:")
    print(f"  {'-' * 30}")
    for rank, (word, count) in enumerate(results["most_common"], start=1):
        print(f"  {rank:>4}. {word:<20} {count:>4}")
    print()

    longest = results["longest_line"]
    shortest = results["shortest_line"]
    max_display = 60

    print(f"  Longest line ({len(longest)} chars):")
    print(f"    {longest[:max_display]}{'...' if len(longest) > max_display else ''}")
    print()
    print(f"  Shortest line ({len(shortest)} chars):")
    print(f"    {shortest[:max_display]}{'...' if len(shortest) > max_display else ''}")
    print()


def show_error(message):
    print(f"  Error: {message}")
