"""Which big painted picture covers each tile of a map.

A map keeps three of these (ground, water, obstacles). They used to be plain dicts of (x, y) -> chunk, and with 451
maps and 8.7 million tiles that came to 24.5 million entries: more than 4 GB of the game's memory, all of it saying
the same few thousand chunks over and over. This holds the chunks once, and two bytes a tile saying which one.

It reads and writes like the dict it replaces (get, [], in, items, pop, clear, len), and hands back the very same
chunk dict that went in, so changing a chunk's sprite through it still works.
"""
from array import array
from collections.abc import MutableMapping


class ChunkGrid(MutableMapping):
    __slots__ = ("w", "h", "chunks", "cells", "_ids", "_n")

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.clear()

    # ---------------------------------------------------------------- filling
    def _index(self, chunk):
        i = self._ids.get(id(chunk))
        if i is None:
            self.chunks.append(chunk)
            i = self._ids[id(chunk)] = len(self.chunks)     # 0 means nothing there
        return i

    def _open(self):
        if self.cells is None:
            self.cells = array("H", bytes(2 * self.w * self.h))

    def fill(self, chunk, ax, ay, w, h):
        """Lay one chunk over a rectangle, clipped to the map. The later chunk wins, as it did with the dicts."""
        x0, y0, x1, y1 = max(0, ax), max(0, ay), min(self.w, ax + w), min(self.h, ay + h)
        if x0 >= x1 or y0 >= y1:
            return
        self._open()
        run = array("H", [self._index(chunk)]) * (x1 - x0)
        for y in range(y0, y1):
            self.cells[y * self.w + x0:y * self.w + x1] = run
        self._n = None

    def __setitem__(self, xy, chunk):
        x, y = xy
        if not (0 <= x < self.w and 0 <= y < self.h):
            raise KeyError(xy)
        self._open()
        self.cells[y * self.w + x] = self._index(chunk)
        self._n = None

    def __delitem__(self, xy):
        if self.get(xy) is None:
            raise KeyError(xy)
        self.cells[xy[1] * self.w + xy[0]] = 0
        self._n = None

    def clear(self):
        self.chunks, self.cells, self._ids, self._n = [], None, {}, 0

    # ---------------------------------------------------------------- reading
    def at(self, x, y):
        if self.cells is None or x < 0 or y < 0 or x >= self.w or y >= self.h:
            return None
        i = self.cells[y * self.w + x]
        return self.chunks[i - 1] if i else None

    def get(self, xy, default=None):
        c = self.at(xy[0], xy[1])
        return default if c is None else c

    def __getitem__(self, xy):
        c = self.at(xy[0], xy[1])
        if c is None:
            raise KeyError(xy)
        return c

    def __contains__(self, xy):
        return self.at(xy[0], xy[1]) is not None

    def __iter__(self):
        if self.cells is not None:
            for i, v in enumerate(self.cells):
                if v:
                    yield i % self.w, i // self.w

    def __len__(self):
        if self._n is None:
            self._n = len(self.cells) - self.cells.count(0)
        return self._n

    # ---------------------------------------------------------------- copies and the saved world
    def __copy__(self):
        out = ChunkGrid(self.w, self.h)
        out.chunks = list(self.chunks)
        out.cells = None if self.cells is None else array("H", self.cells)
        out._ids = dict(self._ids)
        out._n = self._n
        return out

    def __getstate__(self):
        return self.w, self.h, self.chunks, None if self.cells is None else self.cells.tobytes()

    def __setstate__(self, state):
        self.w, self.h, self.chunks, raw = state
        self.cells = None
        if raw is not None:
            self.cells = array("H")
            self.cells.frombytes(raw)
        self._ids = {id(c): i for i, c in enumerate(self.chunks, 1)}
        self._n = None if raw is not None else 0
