"""
Module 2 — Drill 2: Learner Test File

Write your two pytest test functions below.
The autograder will run these as part of the CI check.
"""

import pandas as pd
import numpy as np
from drill_functions import clean_column, compute_revenue


def test_clean_column():
    # TODO: Create a pd.Series with at least one NaN value
    # TODO: Call clean_column() on it
    # TODO: Assert no NaN values remain in the result
    # TODO: Assert the NaN was filled with the correct median value
    s= pd.Series([5,10,15,np.nan])
    result= clean_column(s)
    assert result.isna().sum()==0
    assert result[3]==10.0


def test_compute_revenue():
    # TODO: Create two small pd.Series (quantity and price)
    # TODO: Call compute_revenue() on them
    # TODO: Assert the result matches the expected element-wise product
    quantity = pd.Series([2,4,6])
    price = pd.Series([10,25,15])

    result = compute_revenue(quantity,price)
    expected_result = pd.Series([20, 100, 90])
    pd.testing.assert_series_equal(result,expected_result)
