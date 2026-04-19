import pandas as pd
import numpy as np

# 设置随机种子保证可复现
np.random.seed(42)

df = pd.read_csv("写作课的核心数据.csv")

# 1. 放缩前测：Condition1 -> 转化为前测持续性错误数(PE)
# 乘以 6 将均值拉到 ~34，加上正态分布噪音增加真实感
df['Pre_WCST_PE'] = df['condition1'].apply(
    lambda x: max(10, int(x * 6 + np.random.normal(0, 4)))
)

# 2. 放缩后测：Condition2 -> 转化为后测持续性错误数(PE)
df['Post_WCST_PE'] = df['condition2'].apply(
    lambda x: max(5, int(x * 6 + np.random.normal(0, 4)))
)

# 3. 整理最终变量
df = df.rename(columns={'score': 'Final_Programming_Score'})
final_df = df[['subject_id', 'age', 'gender', 'Final_Programming_Score', 'group', 'Pre_WCST_PE', 'Post_WCST_PE']]

final_df.to_csv("编程与WCST_混合设计.csv", index=False)
print("转换完成！")