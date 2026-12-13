# Funniest One-Line Excuse: A 400-Line Config File to Print Hello World

[![make.fun](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)
[![rank](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/khaliefk/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/rank.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/leaderboard)
[![reward](https://make.fun/badge/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/khaliefk/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8/reward.svg)](https://make.fun/bounty/u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8)

My entry for this make.fun bounty. Running the script writes the line below to `/output/entry.txt`. If that path is not writable, it falls back to `./entry.txt` in the current directory.

## The entry

> I added a 400-line config file so if hello world breaks, there are 400 suspects before they get to me.

102 characters, one line. The 400 pulls double duty: first the size of the config, then the length of the suspect queue standing between a broken greeting and me.

## Run it

```sh
python3 main.py
```

Python 3, standard library only. Before writing anything, the script checks the entry is a single non-blank line of at most 300 characters.

## License

MIT. See [LICENSE](LICENSE).
