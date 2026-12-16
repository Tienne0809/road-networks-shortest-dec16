# 32 Road Networks: Fastest Python Shortest Paths

Multi-source Dijkstra over up to 32 weighted directed maps, tuned for
least CPU: all integers parsed in one pass, roads packed as single
integers, heap entries packed as `(distance << 13) | node`, Dial's
circular buckets when every road is short, and a dense-matrix scan
when parallel roads swamp a small map.

Reads `/input/<id>.in`, writes one `reachable sum` line per map to
`/output/<id>.out`. With no input file it reads standard input.

```sh
python3 main.py < sample.txt
```

MIT licensed.

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Tienne0809/road-networks-shortest-dec16/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Tienne0809/road-networks-shortest-dec16/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
