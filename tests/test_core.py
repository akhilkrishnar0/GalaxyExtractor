import numpy as np
from GalaxyExtractor.core import GalaxyExtractor

def test_shape():
    x=np.random.rand(100,100)
    y=galclean(x)
    assert y.shape==x.shape
