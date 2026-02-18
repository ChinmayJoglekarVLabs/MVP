from app.services.analytics import outliers_iqr
import pandas as pd


def test_outlier_detection():
    df = pd.DataFrame({'x':[1,2,3,100]})
    result = outliers_iqr(df)
    assert 'x' in result
    assert result['x'] >= 1
