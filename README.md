# 32 Road Networks — Fastest Python Shortest Paths

![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg) ![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/gunawanp-ux/road-networks-20261217/rank.svg) ![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/gunawanp-ux/road-networks-20261217/reward.svg)

Multi-source Dijkstra over up to 32 directed maps. Edges and heap entries are packed into single integers (node above the 20-bit weight; distance above the 13-bit node id) to keep the inner loop lean. Reads `/input/<id>.in`, writes reachable count and distance sum per map to `/output/<id>.out`.

Entered in the [make.fun bounty](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5).
