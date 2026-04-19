import pandas as pd
import pingouin as pg

# 1. 读取数据
df = pd.read_csv("编程与WCST_混合设计.csv")

# 2. 数据长格式转换 (Wide to Long)
# 方差分析要求数据是长格式的，即"前测"和"后测"要折叠到同一列中
df_long = pd.melt(
    df, 
    id_vars=['subject_id', 'group'], 
    value_vars=['Pre_WCST_PE', 'Post_WCST_PE'], 
    var_name='Time', 
    value_name='WCST_PE_Score'
)

# 3. 运行 2x2 混合方差分析 (Mixed ANOVA)
# dv: 因变量 | within: 组内自变量(时间) | between: 组间自变量(组别) | subject: 被试ID
aov_results = pg.mixed_anova(
    dv='WCST_PE_Score', 
    within='Time', 
    between='group', 
    subject='subject_id', 
    data=df_long
)

# 4. 打印格式化结果
print("================= 2x2 混合方差分析结果 =================")
print(aov_results.round(3))
print("========================================================")

# 指标解读对应表：
# Source 'Time' -> 时间主效应
# Source 'group' -> 组别主效应
# Source 'Interaction' -> 时间与组别的交互作用
# 'F' 为 F值, 'p-unc' 为 p值, 'np2' 为 偏η² (Partial Eta-Squared)