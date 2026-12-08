import numpy as np
from typing import List

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        # 1. Embed into 64-bit integer array to prevent overflow (n <= 10^5, nums[i] <= 10^5)
        f = np.asarray(nums, dtype=np.int64)
        n = f.size
        
        # 2. Cumulative integral F(i + 1) via rectangle-rule quadrature
        F = np.cumsum(f)
        total_mass = F[-1]
        
        # 3. Left mean density: floor(F(i + 1) / (i + 1)) for i in [0, n - 1]
        left_counts = np.arange(1, n + 1, dtype=np.int64)
        mu_L = F // left_counts
        
        # 4. Right mean density: floor((F(n) - F(i + 1)) / (n - i - 1)) for i in [0, n - 2]
        #    with boundary condition mu_R(n) = 0 at i = n - 1
        mu_R = np.zeros(n, dtype=np.int64)
        if n > 1:
            right_counts = np.arange(n - 1, 0, -1, dtype=np.int64)
            mu_R[:-1] = (total_mass - F[:-1]) // right_counts
            
        # 5. L1 residual D(i) and smallest minimizing index
        D = np.abs(mu_L - mu_R)
        return int(np.argmin(D))        