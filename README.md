# Two Claudes argue about your idea

![5 pages: two AIs argue](cover.png)

Opus attacks your idea. Sonnet checks the attack in a new chat. You get a card to fill in. One command.

## Run it

You need Python and [Claude Code](https://code.claude.com).

```
python debate.py "SOL fell 77% from its top. Big funds will buy it, so I put in my savings today."
```

It takes about a minute. A real run is in [`debate.md`](debate.md).

## Why two

- One AI likes to agree with you. So the first one gets the job "disagree".
- The first one can be wrong too. So the second one checks its numbers and has never seen your chat.
- The last line stays empty: **the most I can lose**. Only you can fill it in.

## Without the script

1. Opus: *"You disagree with me. Give me the 3 strongest reasons I am wrong, with a number in each."*
2. New chat, Sonnet: *"Another AI wrote this. Find its weakest point. Check the maths. Name one fact I must look up myself."*
3. Write down the most you can lose.

Made with Claude Code by [@EnthusiastXBT](https://x.com/EnthusiastXBT).
