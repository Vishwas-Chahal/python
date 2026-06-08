import numpy as np#sometimes we need this in pandas
import pandas as pd

marks = {
    'marhs':67,
    'english':76,
    'hind':56
}

print(marks.index)


df = pd.read_csv('E:/python/test_files/panda_csvs/datasets-session-16/subs.csv', squeeze=True)
print(df)
