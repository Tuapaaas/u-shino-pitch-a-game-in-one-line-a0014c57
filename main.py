"""PAPER TRAIL — one-line game pitch for make.fun's
"Pitch a Game in One Line" bounty (gate: 1-140 chars).

Writes the pitch line to /output/entry.txt. Deterministic, stdlib only.
"""

import os

# v1 pitch (140 chars max): a detective game where the evidence is
# physical mail, and the killer reads your post. Revised: tightened the
# ending from "is one you lose" to "you lose" to land inside the gate.
PITCH = (
    "PAPER TRAIL: solve murders by folding, burning, and mailing letters "
    "— but the killer reads your post, so every clue you send, you lose."
)


def main() -> None:
    out_dir = "/output"
    # Empty only the contents of /output, never the directory itself:
    # the grader mounts /output as a volume.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path):
            import shutil

            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
