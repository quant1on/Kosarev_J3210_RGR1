import numpy as np
from scipy.stats import rv_continuous

class LolDistribution(rv_continuous):
    def __init__(self, *args, **kwargs):
        super().__init__(a = 0, b = np.inf, *args, **kwargs)

    def _pdf(self, x):
        return 3 * (x ** 2) * np.exp(-(x ** 3))
    
    def _cdf(self, x):
        return 1 - np.exp(- x ** 3)