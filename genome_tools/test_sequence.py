#!/usr/bin/env python
"""
Tests for the library `genome_tools/sequence.py`,
written prior to implementation.
"""
import pytest  # This module is required for testing
from .sequence import *

def test_reverse_complement():
    # This is an example of an assert test on expected input
    assert reverse_complement("ATCG") == "CGAT"

    # This with statement and the following assert are used
    # to ensure that the correct error is raised by the function
    with pytest.raises(ValueError) as error:
        reverse_complement("ATCH")

    assert str(error.value) == "The sequence provided must only contain A,T,C,G" 
