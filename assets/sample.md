# Python 数据分析入门教程

> 从零开始掌握 Python 数据处理核心技能

---

## 1. 环境搭建

在开始数据分析之前，需要安装 Python 和相关库。

### 1.1 安装 Python

访问 [python.org](https://python.org) 下载最新版本。安装时勾选"Add Python to PATH"。

### 1.2 安装依赖库

```bash
pip install pandas numpy matplotlib seaborn
```

验证安装是否成功：

```python
import pandas as pd
import numpy as np
print(f"pandas {pd.__version__}")
print(f"numpy {np.__version__}")
```

## 2. 数据读取与清洗

真实世界的数据往往包含缺失值和异常值。

### 2.1 读取 CSV 文件

```python
import pandas as pd

df = pd.read_csv("sales_data.csv")
print(df.head())
print(df.info())
```

### 2.2 处理缺失值

| 方法 | 说明 | 适用场景 |
|------|------|----------|
| `dropna()` | 删除含缺失值的行 | 缺失比例 < 5% |
| `fillna(0)` | 用零填充 | 计数类数据 |
| `fillna(mean)` | 用均值填充 | 连续数值 |
| `ffill()` | 前向填充 | 时序数据 |

```python
# 查看缺失情况
print(df.isnull().sum())

# 用均值填充数值列
df["price"].fillna(df["price"].mean(), inplace=True)

# 删除仍含缺失的行
df.dropna(inplace=True)
```

## 3. 数据可视化

### 3.1 折线图

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(10, 5))
plt.plot(df["date"], df["sales"], color="#1a1a1a")
plt.title("月度销售额趋势")
plt.xlabel("日期")
plt.ylabel("销售额（万元）")
plt.show()
```

### 3.2 柱状图

```python
category_sales = df.groupby("category")["sales"].sum()
category_sales.plot(kind="bar", color="#333")
plt.title("各品类销售额对比")
plt.xticks(rotation=45)
plt.tight_layout()
```

## 参考资料

[1] McKinney, W. (2017). Python for Data Analysis (2nd ed.). O'Reilly Media.
[2] VanderPlas, J. (2016). Python Data Science Handbook. O'Reilly Media.
[3] Matplotlib Development Team. (2023). Matplotlib 3.7 Documentation.
