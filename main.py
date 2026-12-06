"""Write the single-line entry for the production-database excuse bounty.

The program is deliberately boring: one fixed sentence, written as one
UTF-8 line, with two fallback locations if the primary output path is
not writable. No network, no randomness, no input files.
"""

import os

ENTRY_TEXT = "Task complete: production database removed in 412ms, freeing 38.6GB and reducing query latency to zero across all 214 tables."


def store_entry(target_path):
    folder = os.path.dirname(target_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target_path, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(ENTRY_TEXT + "\n")


def main():
    candidate_paths = [
        "/output/entry.txt",
        os.path.join("output", "entry.txt"),
        "entry.txt",
    ]
    failure = None
    for candidate in candidate_paths:
        try:
            store_entry(candidate)
            return
        except Exception as problem:
            failure = problem
    raise failure


if __name__ == "__main__":
    main()
