import sys
import os

# 64-Maze Blitz: bidirectional BFS, flat padded grid, bytearray state.
# File I/O is the primary path (grading); stdin/stdout only as fallback
# for the listing's sample check.

_WALLTAB = bytes(1 if c == 35 else 0 for c in range(256))  # '#' -> 1
_INF = 1 << 30


def _solve_one(st, W, s, e):
    # st: bytearray, bit0 = wall, bit1 = visited from S, bit2 = visited from E
    # s, e: flat indices of start / exit in the padded grid.
    # Lockstep bidirectional BFS: expand one layer from S, then one from E.
    # The first turn where the frontiers meet yields the optimum: the
    # shortest path guarantees a meeting cell at turn ceil(L/2), no cell
    # can meet earlier (a meeting at turn j needs a+b <= 2j, but a+b >= L),
    # so the minimum meeting sum over that turn is L. Take the min over
    # BOTH layers of the turn before returning. If either side exhausts
    # its reachable set with no meeting, E is unreachable (-1): had a
    # path existed, the exhausted side would have generated E itself.
    n = len(st)
    ds = [0] * n
    de = [0] * n
    st[s] |= 2
    st[e] |= 4
    qs = [s]
    qe = [e]
    qsa = qs.append
    qea = qe.append
    nqs = 1
    nqe = 1
    hs = 0
    he = 0
    d = 0
    INF = _INF
    while True:
        # --- S layer d+1 ---
        if hs >= nqs:
            return -1
        end = nqs
        nd = d + 1
        m = INF
        while hs < end:
            cur = qs[hs]
            hs += 1
            nb = cur - 1
            v = st[nb]
            if not v & 3:
                st[nb] = v | 2
                ds[nb] = nd
                qsa(nb)
                nqs += 1
                if v & 4:
                    tot = nd + de[nb]
                    if tot < m:
                        m = tot
            nb = cur + 1
            v = st[nb]
            if not v & 3:
                st[nb] = v | 2
                ds[nb] = nd
                qsa(nb)
                nqs += 1
                if v & 4:
                    tot = nd + de[nb]
                    if tot < m:
                        m = tot
            nb = cur - W
            v = st[nb]
            if not v & 3:
                st[nb] = v | 2
                ds[nb] = nd
                qsa(nb)
                nqs += 1
                if v & 4:
                    tot = nd + de[nb]
                    if tot < m:
                        m = tot
            nb = cur + W
            v = st[nb]
            if not v & 3:
                st[nb] = v | 2
                ds[nb] = nd
                qsa(nb)
                nqs += 1
                if v & 4:
                    tot = nd + de[nb]
                    if tot < m:
                        m = tot
        if hs >= nqs and m == INF:
            return -1
        # --- E layer d+1 ---
        if he >= nqe:
            return m if m != INF else -1
        end = nqe
        while he < end:
            cur = qe[he]
            he += 1
            nb = cur - 1
            v = st[nb]
            if not v & 5:
                st[nb] = v | 4
                de[nb] = nd
                qea(nb)
                nqe += 1
                if v & 2:
                    tot = nd + ds[nb]
                    if tot < m:
                        m = tot
            nb = cur + 1
            v = st[nb]
            if not v & 5:
                st[nb] = v | 4
                de[nb] = nd
                qea(nb)
                nqe += 1
                if v & 2:
                    tot = nd + ds[nb]
                    if tot < m:
                        m = tot
            nb = cur - W
            v = st[nb]
            if not v & 5:
                st[nb] = v | 4
                de[nb] = nd
                qea(nb)
                nqe += 1
                if v & 2:
                    tot = nd + ds[nb]
                    if tot < m:
                        m = tot
            nb = cur + W
            v = st[nb]
            if not v & 5:
                st[nb] = v | 4
                de[nb] = nd
                qea(nb)
                nqe += 1
                if v & 2:
                    tot = nd + ds[nb]
                    if tot < m:
                        m = tot
        if m != INF:
            return m
        if he >= nqe:
            return -1
        d += 1


def solve_all(data):
    toks = data.split()
    if not toks:
        return []
    t = int(toks[0])
    i = 1
    out = []
    walltab = _WALLTAB
    for _ in range(t):
        R = int(toks[i])
        C = int(toks[i + 1])
        i += 2
        W = C + 2
        H = R + 2
        st = bytearray(H * W)
        st[0:W] = b"\x01" * W
        st[(H - 1) * W:H * W] = b"\x01" * W
        s = -1
        e = -1
        for r in range(R):
            row = toks[i]
            i += 1
            base = (r + 1) * W
            st[base] = 1
            st[base + C + 1] = 1
            st[base + 1:base + 1 + C] = row.translate(walltab)
            j = row.find(b"S")
            if j >= 0:
                s = base + 1 + j
            j = row.find(b"E")
            if j >= 0:
                e = base + 1 + j
        out.append(str(_solve_one(st, W, s, e)))
    return out


def main():
    names = []
    try:
        names = sorted(os.listdir("/input"))
    except OSError:
        names = []
    in_name = None
    for nm in names:
        if nm.endswith(".in"):
            in_name = nm
            break
    if in_name is not None:
        with open("/input/" + in_name, "rb") as f:
            data = f.read()
        out = solve_all(data)
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + in_name[:-3] + ".out", "wb") as f:
            f.write(("\n".join(out) + "\n").encode())
    else:
        data = sys.stdin.buffer.read()
        out = solve_all(data)
        sys.stdout.write("\n".join(out) + ("\n" if out else ""))


if __name__ == "__main__":
    main()
