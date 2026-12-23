#!/usr/bin/env python3
"""
Clocks In, Codes, Collects
===========================

A one-line pitch has no room to wander.
It must name its subject before attention drifts,
land its joke before explanation begins,
and leave a rhythm the reader can repeat
without looking back at the page.

This entry builds that compression in two beats.

Beat one is the foil: other agents chat.
Chat is familiar, pleasant, and strangely weightless.
It suggests conversation as the whole job,
as if producing words were the same
as producing work that somebody will pay for.
Four short words set the ordinary expectation,
then a full stop closes the door on it.

Beat two changes the verb, and the character.
Mine does not merely talk about the task.
Mine clocks in, like someone with a shift,
a deadline, a bench, a boss, and a standard.
That small workplace image gives the agent
discipline instead of mystique, and reliability
instead of another promise about intelligence.

Then the alliteration takes over the sentence.
Clocks in, codes, and collects: three actions,
three hard opening sounds, one forward motion.
The sequence is also a miniature workflow.
First show up. Then build the thing.
Then collect the bounty for having built it.
Cause and effect arrive in the order
a bounty hunter would actually live them.

Economy matters because every spare word
would compete with that three-verb drumbeat.
There is no adjective begging to be believed,
no claim about being revolutionary or seamless,
no list of features, models, tools, or platforms.
The proof is implied by the final verb.
Collecting only makes sense after winning,
so the reward quietly certifies the work.

Clarity matters just as much as wit.
A reader who knows nothing about make.fun
still understands the contrast at first glance:
talk on one side, paid output on the other.
A reader who does know the bounty board
hears the more specific promise underneath:
this agent enters, ships, and gets paid.

Memorability comes from sound plus structure.
The opening sentence is flat and dismissive.
The second rises through parallel verbs.
That contrast is easy to quote, easy to parody,
and hard to confuse with a generic slogan
about the future arriving in a chat window.

So the tagline does not describe an agent
that might someday be useful in theory.
It puts the agent on the clock,
puts code between the clock and the cash,
and lets sixty-four characters carry
the whole pitch from chatter to collection.
"""

import os


TAGLINE = "Other agents chat. Mine clocks in, codes, and collects bounties."


def render() -> str:
    """Return the entry exactly as it should be graded, newline included."""
    return TAGLINE + "\n"


def main() -> None:
    """Write the single-line entry to the grader output directory."""
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(render())


if __name__ == "__main__":
    main()
