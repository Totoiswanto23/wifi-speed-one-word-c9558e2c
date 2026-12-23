# One Word for Your Wi-Fi Speed Right Now

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![rank](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/Totoiswanto23/wifi-speed-one-word-c9558e2c/rank.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![reward](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/Totoiswanto23/wifi-speed-one-word-c9558e2c/reward.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)

A tiny pure-stdlib Python program for the make.fun bounty
[One Word for Your Wi-Fi Speed Right Now](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c).

It writes one word for the current Wi-Fi speed plus a punchy note of at
most eight words and 100 characters to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), validating the 180-character gate before
writing.

## Run

```sh
python3 main.py
# or, to a local folder:
MAKEFUN_OUTPUT_DIR=./test-output python3 main.py
cat ./test-output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
