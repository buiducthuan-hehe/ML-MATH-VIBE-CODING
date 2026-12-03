"""Pilot: multiply two matrices, verify hand oracle and invalid shapes."""
import numpy as np
from mlmath.ch1 import multiply

def run():
    A=[[1,2],[3,4]]; B=[[2,0],[1,2]]; expected=[[4,4],[10,8]]
    actual=multiply(A,B)
    assert np.array_equal(actual,expected)
    assert np.array_equal(actual,np.array(A)@np.array(B))
    try: multiply(A,[[1,2]])
    except ValueError: boundary=True
    else: boundary=False
    assert boundary
    return {'A':A,'B':B,'manual_oracle':expected,'actual':actual.tolist(),'invalid_shape_rejected':boundary}
if __name__=='__main__':
    import json
    print(json.dumps(run(),indent=2))
