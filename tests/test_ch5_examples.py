import numpy as np
import pytest
from mlmath.ch5 import transport,nearest_polygon
from web.app import run,CASES
@pytest.mark.parametrize('s,d,expected,cost', [([1000,800],[800,600],(2,3),64000),([800,600],[800,600],(2,2),64000),([600,600],[800,600],(3,2),54000)])
def test_transport(s,d,expected,cost):
    r=transport([[50,80],[100,40]],s,d)
    assert r['plan'].shape==expected
    assert r['total_cost']==pytest.approx(cost)
    assert r['verification']['pass_']
def test_transport_arbitrary():
    r=transport([[1,9,9],[9,1,9],[9,9,1]],[2,3,4],[2,3,4]);assert r['total_cost']==9
@pytest.mark.parametrize('p,expected', [([3,2],[1,1]),([.4,.5],[.4,.5]),([-2,.5],[0,.5])])
def test_polygon(p,expected):
    r=nearest_polygon(p,[[1,0],[0,1],[-1,0],[0,-1]],[1,1,0,0]);assert np.allclose(r['nearest'],expected,atol=1e-3);assert r['verification']['pass']
def test_invalid():
    with pytest.raises(ValueError):transport([[1]],[1,2],[3])
    with pytest.raises(ValueError):nearest_polygon([0,0],[[1,0],[0,1],[1,1]],[1,1,1])
def test_api():
    for key in ['5a','5b']:assert run(key,CASES[key][1])['results']
