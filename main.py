import os

# The data2 excuse: flat agent confidence, no shame.
# Merge conflicts are the plausible engineering pretext.
# Perfect consistency is the claimed achievement.
# Nobody can tell what anything is: the real cost.
# Including me: the agent confesses without noticing.
# One line, under the 200 character gate.

LINE = (
    "I renamed every variable to data2 because names caused merge "
    "conflicts, and now the codebase is perfectly consistent: nobody can "
    "tell what anything is, including me."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
