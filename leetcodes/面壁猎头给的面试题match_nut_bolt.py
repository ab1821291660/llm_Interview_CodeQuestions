""" There are sets of matched nuts(螺母) and bolts(螺栓). They can only be fastened
together when the sizes of nuts and bolts match. However, you are given n nuts
and n bolts that have been mismatched and shuffled. Your task is to find the
corresponding bolt for each nut, in order to match them together once again

NOTE:
1. You can only compare nuts and bolts; you cannot compare
the sizes between nuts or between bolts.

2. If the bolt is larger than the nut, the nut cannot be fastened. If the nut
is smaller than the bolt, the nut cannot be screwed onto the bolt. Only when
the nut and the bolt are of the same size can they be threaded in and securely
fastened.

TODO:
finish the match_nuts_bolts function
"""

from random import choice, randint, shuffle
from typing import List, Optional, Tuple, Union


class Bolt:
    pass


class Nut:
    def __init__(self, size):
        self._size = size

    def __eq__(self, bolt: Bolt):
        if isinstance(bolt, Bolt):
            return self._size == bolt._size
        raise TypeError("Can only compare nut to bolt")

    def __le__(self, bolt: Bolt):
        if isinstance(bolt, Bolt):
            return self._size <= bolt._size
        raise TypeError("Can only compare nut to bolt")

    def __lt__(self, bolt: Bolt):
        if isinstance(bolt, Bolt):
            return self._size < bolt._size
        raise TypeError("Can only compare nut to bolt")

    def __repr__(self):
        return str(self._size)


class Bolt:
    def __init__(self, size):
        self._size = size

    def __eq__(self, nut: Nut):
        if isinstance(nut, Nut):
            return self._size == nut._size
        raise TypeError("Can only compare bolt to nut")

    def __le__(self, nut: Nut):
        if isinstance(nut, Nut):
            return self._size <= nut._size
        raise TypeError("Can only compare bolt to nut")

    def __lt__(self, nut: Nut):
        if isinstance(nut, Nut):
            return self._size < nut._size
        raise TypeError("Can only compare bolt to nut")

    def __repr__(self):
        return str(self._size)


class NutBoltPair:
    def __init__(self, nut: Nut, bolt: Bolt):
        self._nut = nut
        self._bolt = bolt

    def matched(self):
        return self._nut == self._bolt


def match_nuts_bolts(nuts: List[Nut], bolts: List[Bolt]) -> List[NutBoltPair]:
    """
    param nuts: List of nuts.
    param bolts: List of bolts.
    return: nut and bolt pair list
    """
    ...


def tt(case: List[int], need_shuffle: bool = False) -> str:
    nuts = [Nut(size) for size in case]
    bolts = [Bolt(size) for size in case]
    if need_shuffle:
        shuffle(nuts)
        shuffle(bolts)

    pairs: List[NutBoltPair] = match_nuts_bolts(nuts, bolts)

    try:
        assert pairs == [] or all(pair.matched() for pair in pairs)
        assert len(pairs) == len(case)
        return "successul"
    except AssertionError:
        return "failed"


if __name__ == "__main__":
    cases = [
        [],
        [0],
        [1],
        [0, 0],
        [1, 2],
        [x for x in range(100)],
        [randint(0, 10000) for _ in range(10000)],
        [1 for _ in range(10000)],
        [x for x in range(10000)],
        [x for x in range(10000, -1, -1)],
        [randint(0, 100000) for _ in range(100000)],
        [1 for _ in range(100000)],
        [x for x in range(100000)],
        [x for x in range(100000, -1, -1)],
        [randint(0, 100) for _ in range(100000)],
        [1 for _ in range(100000)],
        [x for x in range(100000)],
        [x for x in range(100000, -1, -1)],
    ]

    needs = [
        False,
        False,
        False,
        False,
        False,
        True,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
        True,
        False,
        False,
        False,
    ]

    for i, (case, need_shuffle) in enumerate(zip(cases, needs)):
        print(f"case {i}:", end="")
        print(tt(case, need_shuffle))

