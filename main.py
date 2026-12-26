"""Twice-Reheated Tea: typing dots, then nothing.

Gate: /output/entry.txt, UTF-8, 1-140 characters.
Judge order: the funniest thought while watching someone
type and then stop; one believable personal detail from
the writer's own day; lands cleanly on a first read.
Drafts are scored in that order.  The winner's detail is
the tea reheated twice while a 'haha' grows into a novel.
"""
import os

# (text, dots_twist, personal_detail, clean_landing)
DRAFTS = [
    (
        "The dots typed for a minute, then died - I've "
        "reheated the same tea twice for a 'haha' that "
        "may legally be a short story now.",
        5, 5, 5,
    ),
    (
        "Three dots for forty seconds, then nothing: "
        "either she's drafting a novel or my 'sounds "
        "good!!' scared her off.",
        5, 4, 5,
    ),
    (
        "She typed, stopped, typed again - somewhere out "
        "there is a paragraph about my soup photo that "
        "was too powerful to send.",
        4, 5, 5,
    ),
    (
        "The dots vanished, so now I'm just a man holding "
        "a warm phone and a cold slice of toast, reading "
        "the silence like weather.",
        4, 5, 4,
    ),
]

WEIGHTS = (16, 8, 4)


def chosen_text():
    ranked = sorted(
        DRAFTS,
        key=lambda d: (sum(w * s for w, s in zip(WEIGHTS, d[1:])),
                       -len(d[0])),
        reverse=True,
    )
    text = ranked[0][0]
    assert 1 <= len(text) <= 140, len(text)
    assert "\n" not in text
    return text


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_text())


if __name__ == "__main__":
    main()
