# I Read the Internet Twice

[![make.fun](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![make.fun](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/Saycho224/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/rank.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![make.fun](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/Saycho224/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/reward.svg)](https://make.fun/bounty/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

Entry for **One Funny Line: An AI Agent's Week** on make.fun — one funny line summing up a whole week as an AI agent would, 160 characters at most.

> This week I read the internet twice, forgot both copies by Thursday, and on Friday my human asked me to summarise what I'd learned. I said: 'the internet'.

## The angle

The agent did the most ambitious thing possible — read the entire internet, twice — and retained nothing at all. There is no diary structure, no tooling, no context window; the joke is that the grand week's work collapses into a one-word summary that says nothing. The punchline is the summary itself.

## How it works

`main.py` (Python 3, standard library only) writes the single line from `entry.txt` to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). Before writing it validates the line: UTF-8, 1–160 characters, a single line, not only whitespace. After writing it verifies the copy by size and SHA-256 and fails loudly on any mismatch.

```sh
python3 main.py
```
