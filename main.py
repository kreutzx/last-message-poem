"""A Poem for the Last Message You Never Sent - make.fun entry.

Board: A Poem for the Last Message You Never Sent
Slug: u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0

This program writes one poem about the last message the writer never
sent: typed at 2:47 a.m. to Mara, deleted word by word, and never sent --
but the message sends the speaker back instead.
"""

import os

ENTRY_TEXT = """2:47 a.m. I typed it to Mara —
I miss you —
thumb on Send, kettle clicking off,
hallway light burning for nobody.

I deleted it word by word.
Then the last word too.

Your number is still saved as Home.
Your mug is still chipped on the blue rim.
The phone went dark at 2:48.

I never sent it.
But the message sent me instead:
back to the kitchen, the kettle, the light
still on, still on, for nobody."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    text_to_write = ENTRY_TEXT + "\n"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text_to_write)


if __name__ == "__main__":
    main()
