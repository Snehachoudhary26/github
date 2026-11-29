import numpy as np

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        # S_0: Initial equivalence partition at bottom of lattice Pi_n.
        # E is the n x n matrix whose active rows are the orthogonal indicator
        # eigenvectors (lambda = 1 eigenspace of P = D^{-1}A, or ker(L)).
        # Initially, G_0 has n isolated components, so E_0 = I_n.
        E = np.eye(n, dtype=bool)

        # F is the symmetric n x n restriction adjacency matrix defining the
        # forbidden upper order ideal in the partition lattice.
        F = np.zeros((n, n), dtype=bool)
        for x, y in restrictions:
            F[x, y] = True
            F[y, x] = True

        # Canonical representative map pi: {0, ..., n-1} -> active basis row in E
        rep = list(range(n))

        def find_rep(node: int) -> int:
            while rep[node] != node:
                rep[node] = rep[rep[node]]
                node = rep[node]
            return node

        result: list[bool] = []
        for u, v in requests:
            ru, rv = find_rep(u), find_rep(v)

            if ru == rv:
                # Already in the same eigenspace component: identity transition T(S_j) = S_j
                result.append(True)
                continue

            # Orthogonality condition in Boolean semiring ({0, 1}, OR, AND):
            # Join is valid iff <f_{ru}, e_{rv}> = sum_k (F[ru, k] AND E[rv, k]) == 0
            if np.any(F[ru] & E[rv]):
                # Join enters forbidden region: state remains unchanged
                result.append(False)
            else:
                # Monotonic join on partition lattice: merge basis vectors
                # e_{ru} <- e_{ru} OR e_{rv}, f_{ru} <- f_{ru} OR f_{rv}
                E[ru] |= E[rv]
                F[ru] |= F[rv]
                E[rv] = False  # Basis row rv absorbed; rank(E) decreases by 1
                rep[rv] = ru
                result.append(True)

        return result        