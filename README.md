# Data Analysis Toolkit

一个轻量级的数据分析CLI工具，快速分析CSV/JSON数据并生成报告。

## 功能

- 📊 快速统计分析（均值、中位数、标准差等）
- 📈 趋势分析（时间序列）
- 📋 自动生成Markdown报告
- 🔄 支持CSV和JSON格式
- 🚀 零外部依赖

## 安装

```bash
# 克隆仓库
git clone https://github.com/yourusername/data-analysis-toolkit.git
cd data-analysis-toolkit

# 直接使用
python3 main.py [命令]
```

## 使用

### 分析数据

```bash
# 分析CSV文件
python3 main.py analyze data.csv

# 分析JSON文件
python3 main.py analyze data.json
```

**输出示例：**
```
✅ 已加载 12 行数据
📋 列: date, sales, orders, new_customers, repeat_rate

============================================================
📊 数据分析报告
============================================================

📈 数值列: sales
  计数: 12
  均值: 23916.67
  中位数: 22000.00
  最小值: 15200.00
  最大值: 45800.00
  标准差: 8063.79

...
```

---

### 趋势分析

分析时间序列数据的趋势：

```bash
python3 main.py trend data.csv --time "date" --value "sales"
```

**参数：**
- `--time` / `-t`: 时间列名（日期格式：YYYY-MM-DD, MM/DD/YYYY等）
- `--value` / `-v`: 数值列名

**输出示例：**
```
📈 趋势分析
============================================================
时间列: date
数值列: sales
数据点: 12

趋势: 上升
斜率: 1835.6643

起始值: 15200.00 (2025-01-01)
结束值: 45800.00 (2025-12-01)
变化: 30600.00 (201.3%)
```

---

### 导出报告

生成完整的Markdown报告：

```bash
python3 main.py export data.csv --output report.md
```

---

## 数据格式

### CSV格式

```csv
date,sales,orders,new_customers,repeat_rate
2025-01-01,15200,320,95,28
2025-02-01,16800,350,108,31
2025-03-01,18500,390,125,33
```

### JSON格式

```json
[
  {
    "date": "2025-01-01",
    "sales": "15200",
    "orders": "320"
  },
  {
    "date": "2025-02-01",
    "sales": "16800",
    "orders": "350"
  }
]
```

---

## 支持的统计指标

### 数值列
- 计数（Count）
- 均值（Mean）
- 中位数（Median）
- 最小值（Min）
- 最大值（Max）
- 标准差（Standard Deviation）
- 四分位数（Q1, Q3）

### 分类列
- 唯一值数量
- 最常见的值
- 频率分布

---

## 使用场景

### 场景1：销售数据分析

```bash
python3 main.py analyze sales.csv
python3 main.py trend sales.csv --time "date" --value "revenue"
```

### 场景2：用户行为分析

```bash
python3 main.py analyze user_events.json
python3 main.py export user_events.json --output user-report.md
```

### 场景3：财务数据审计

```bash
python3 main.py analyze finance.csv
python3 main.py trend finance.csv --time "month" --value "expenses"
```

---

## 示例

项目包含示例数据：

```bash
# 使用示例数据
python3 main.py analyze sample-data.csv
python3 main.py trend sample-data.csv --time "date" --value "sales"
python3 main.py export sample-data.csv --output analysis-report.md
```

---

## 技术栈

- Python 3.8+
- 纯Python标准库（无外部依赖）

---

## 对比

| 特性 | Data Analysis Toolkit | Pandas |
|------|----------------------|--------|
| 学习曲线 | 简单（CLI命令） | 中等（需要编程） |
| 依赖 | 零 | 多个 |
| 快速分析 | ✅ 一行命令 | ❌ 需要写代码 |
| 报告生成 | ✅ 自动 | ❌ 需要手动 |
| 复杂分析 | ❌ 有限 | ✅ 强大 |

**定位：** 快速、简单的数据分析，适合非程序员和快速探索。

---

## 路线图

- [ ] 添加更多图表类型
- [ ] 支持Excel文件
- [ ] 添加预测功能
- [ ] Web界面
- [ ] 数据清洗工具

---

## 贡献

欢迎贡献！如果你想：

- 添加新的分析功能
- 改进统计算法
- 修复bug
- 添加新的数据格式支持

请fork仓库，创建分支，提交pull request。

---

## 许可证

MIT License - 详见 [LICENSE](LICENSE)

---

## 作者

由AI助手创建。

---

## 致谢

灵感来自：
- Pandas
- Datasheet
- 所有需要快速数据分析的人

---

**让数据分析变得简单。**
