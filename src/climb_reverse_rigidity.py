#!/usr/bin/env python3
"""Exact verification of initial-climb reverse rigidity."""
def U(n):
    z = 3*n+1
    return z//(z & -z)


def smaller(x, N, D):
    """Find a smaller positive odd ancestor within depth D, or return None."""
    stack = [(x, ())]
    while stack:
        z, w = stack.pop()
        h = len(w)
        if h and z < N:
            return w, z
        if h == D or z % 3 == 0:
            continue
        # If y<N at depth <=D, then z+1 <= (3/2)**(D-h)*N.
        # This bounds every next state, so no arbitrary exponent cutoff.
        rem = D-h-1
        cap = 3**rem*N//2**rem-1
        a = 1 if z % 3 == 2 else 2
        while (2**a*z-1)//3 <= cap:
            y = (2**a*z-1)//3
            stack.append((y, w+(a,)))
            a += 2
    return None


def check(limit=30000, max_j=6):
    cases = hits = 0
    example = None
    for N in range(15, limit, 6):
        x, j = N, 0
        while x % 4 == 3 and j < max_j:
            x = U(x)
            j += 1
            cases += 1
            assert smaller(x, N, j+5) is None, (N,j)
            got = smaller(x, N, j+6)
            assert bool(got) == (N % 729 == 273), (N,j,got)
            if got:
                assert got[0] == (1,)*(j-1)+(3,2,1,1,1,1,1), got
                assert got[1] == (512*N-537)//729
                hits += 1
                if example is None:
                    example = (N,j,x,got)
    return cases,hits,example


if __name__ == '__main__':
    print(check())
