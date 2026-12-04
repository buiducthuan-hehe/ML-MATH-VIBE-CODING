"""Regression cases discovered in the final review; no mocked results."""
import numpy as np
import pytest
from scipy.stats import hypergeom
from mlmath import ch1,ch2,ch3,ch4,ch5,ch6

def test_matrix_dimension():
    with pytest.raises(ValueError): ch1.matrix([1,2])

def test_norm_order():
    with pytest.raises(ValueError): ch2.norms([1,2],p=0)

def test_zero_delta():
    with pytest.raises(ValueError): ch3.gradient(lambda x:sum(x*x),[1.,2.],h=0)

def test_hypergeometric_sampler():
    s=ch4.sample('hypergeometric',20000,N=10,K=2,m=3)
    assert np.all((s>=0)&(s<=2))
    assert abs(s.mean()-hypergeom.mean(10,2,3))<.025

def test_invalid_step_mode():
    with pytest.raises(ValueError): ch5.optimize(lambda x:x@x,lambda x:2*x,[1.],mode='typo')

def test_singleton_stats():
    with pytest.raises(ValueError): ch6.stats([1])
