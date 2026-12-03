import numpy as np
import pytest
from flow.pilot.pilot import run as pilot
from experiments.evidence import run
from mlmath.ch1 import rref,det_elim

def test_pilot():
    assert pilot()['invalid_shape_rejected']

def test_list_input_regression():
    assert rref([[1,2,3],[2,4,6]])[1]==[0]
    assert det_elim([[1,2],[3,4]])==pytest.approx(-2)

@pytest.fixture(scope='module')
def evidence(): return run()

@pytest.mark.parametrize('chapter',list('123456'))
def test_independent_exercises(evidence,chapter):
    for name,result in evidence[chapter].items():
        if isinstance(result,dict) and 'passed' in result:
            assert result['passed'], (chapter,name,result)
