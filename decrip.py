import pandas as pd
from scipy import stats

# 1. 读取数据
df = pd.read_csv("编程与WCST_混合设计.csv")

# 2. 提取两组的前测持续性错误数 (Pre_WCST_PE)
group_control = df[df['group'] == 0]['Pre_WCST_PE']
group_experimental = df[df['group'] == 1]['Pre_WCST_PE']

# 3. 运行独立样本 t 检验
t_stat, p_val = stats.ttest_ind(group_control, group_experimental)

# 4. 打印格式化结果
print("========== 基线同质性 t 检验结果 ==========")
print(f"控制组均值: {group_control.mean():.2f}, 标准差: {group_control.std():.2f}")
print(f"实验组均值: {group_experimental.mean():.2f}, 标准差: {group_experimental.std():.2f}")
print(f"t({len(df) - 2}) = {t_stat:.2f}, p = {p_val:.3f}")
print("===========================================")