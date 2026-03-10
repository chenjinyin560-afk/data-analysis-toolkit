#!/usr/bin/env python3
"""
Data Analysis Toolkit - 数据分析工具集

功能：
- CSV/JSON数据读取和分析
- 统计信息生成
- 趋势分析
- 可视化（图表生成）
- 报告导出
"""

import argparse
import json
import csv
import sys
from pathlib import Path
from datetime import datetime
from collections import defaultdict, Counter
import re


class DataAnalysisToolkit:
    """数据分析工具集核心类"""

    def __init__(self):
        self.data = []
        self.headers = []
        self.stats = {}

    def load_csv(self, filepath):
        """加载CSV文件"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                self.headers = reader.fieldnames
                self.data = list(reader)
            print(f"✅ 已加载 {len(self.data)} 行数据")
            print(f"📋 列: {', '.join(self.headers)}")
            return True
        except Exception as e:
            print(f"❌ 加载CSV失败: {e}")
            return False

    def load_json(self, filepath):
        """加载JSON文件"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if isinstance(data, list):
                    self.data = data
                    if data:
                        self.headers = list(data[0].keys())
                else:
                    print(f"❌ JSON格式不支持（需要数组格式）")
                    return False
            print(f"✅ 已加载 {len(self.data)} 行数据")
            print(f"📋 字段: {', '.join(self.headers)}")
            return True
        except Exception as e:
            print(f"❌ 加载JSON失败: {e}")
            return False

    def analyze_numeric_column(self, column):
        """分析数值列"""
        values = []
        for row in self.data:
            val = row.get(column, '').strip()
            if val:
                try:
                    values.append(float(val))
                except ValueError:
                    pass

        if not values:
            return None

        sorted_vals = sorted(values)
        n = len(values)

        stats = {
            'count': n,
            'sum': sum(values),
            'mean': sum(values) / n,
            'median': sorted_vals[n // 2] if n % 2 == 1 else (sorted_vals[n // 2 - 1] + sorted_vals[n // 2]) / 2,
            'min': min(values),
            'max': max(values),
            'std_dev': (sum((x - sum(values) / n) ** 2 for x in values) / n) ** 0.5,
            'q1': sorted_vals[n // 4],
            'q3': sorted_vals[3 * n // 4],
        }

        return stats

    def analyze_categorical_column(self, column):
        """分析分类列"""
        values = [row.get(column, '').strip() for row in self.data]
        values = [v for v in values if v]

        if not values:
            return None

        counter = Counter(values)

        stats = {
            'unique': len(counter),
            'most_common': counter.most_common(10),
            'total': len(values),
        }

        return stats

    def generate_stats(self):
        """生成统计信息"""
        print("\n" + "=" * 60)
        print("📊 数据分析报告")
        print("=" * 60)

        self.stats = {
            'total_rows': len(self.data),
            'total_columns': len(self.headers),
            'columns': {},
            'summary': {}
        }

        for col in self.headers:
            numeric_stats = self.analyze_numeric_column(col)
            if numeric_stats:
                self.stats['columns'][col] = {
                    'type': 'numeric',
                    'stats': numeric_stats
                }
                print(f"\n📈 数值列: {col}")
                print(f"  计数: {numeric_stats['count']:,}")
                print(f"  均值: {numeric_stats['mean']:.2f}")
                print(f"  中位数: {numeric_stats['median']:.2f}")
                print(f"  最小值: {numeric_stats['min']:.2f}")
                print(f"  最大值: {numeric_stats['max']:.2f}")
                print(f"  标准差: {numeric_stats['std_dev']:.2f}")
            else:
                cat_stats = self.analyze_categorical_column(col)
                if cat_stats:
                    self.stats['columns'][col] = {
                        'type': 'categorical',
                        'stats': cat_stats
                    }
                    print(f"\n📝 分类列: {col}")
                    print(f"  唯一值: {cat_stats['unique']}")
                    print(f"  最常见的前5个:")
                    for val, count in cat_stats['most_common'][:5]:
                        percentage = (count / cat_stats['total']) * 100
                        print(f"    - {val}: {count} ({percentage:.1f}%)")

        print("\n" + "=" * 60)
        print(f"📋 总计: {self.stats['total_rows']:,} 行 × {self.stats['total_columns']} 列")
        print("=" * 60)

        return self.stats

    def find_trends(self, time_column, value_column):
        """查找趋势（需要时间列和数值列）"""
        if time_column not in self.headers or value_column not in self.headers:
            print(f"❌ 列不存在: {time_column} 或 {value_column}")
            return None

        # 尝试解析日期
        time_data = []
        value_data = []

        for row in self.data:
            try:
                # 尝试多种日期格式
                time_val = row[time_column].strip()
                value_val = float(row[value_column])

                # 简单的日期解析（实际项目中应该用dateutil）
                import re
                date_patterns = [
                    r'(\d{4})-(\d{2})-(\d{2})',
                    r'(\d{2})/(\d{2})/(\d{4})',
                    r'(\d{2})-(\d{2})-(\d{4})',
                ]

                date_obj = None
                for pattern in date_patterns:
                    match = re.match(pattern, time_val)
                    if match:
                        parts = match.groups()
                        if len(parts[0]) == 4:  # YYYY-MM-DD
                            date_obj = datetime(int(parts[0]), int(parts[1]), int(parts[2]))
                        else:  # MM/DD/YYYY or MM-DD-YYYY
                            date_obj = datetime(int(parts[2]), int(parts[0]), int(parts[1]))
                        break

                if date_obj:
                    time_data.append(date_obj)
                    value_data.append(value_val)

            except (ValueError, AttributeError):
                continue

        if len(time_data) < 2:
            print("❌ 没有足够的有效日期数据")
            return None

        # 按时间排序
        sorted_data = sorted(zip(time_data, value_data))
        time_sorted = [t for t, v in sorted_data]
        value_sorted = [v for t, v in sorted_data]

        # 计算趋势
        n = len(value_sorted)
        x_values = list(range(n))
        sum_x = sum(x_values)
        sum_y = sum(value_sorted)
        sum_xy = sum(x * y for x, y in zip(x_values, value_sorted))
        sum_x2 = sum(x ** 2 for x in x_values)

        slope = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x ** 2)
        intercept = (sum_y - slope * sum_x) / n

        trend = "上升" if slope > 0 else "下降" if slope < 0 else "平稳"

        print("\n" + "=" * 60)
        print("📈 趋势分析")
        print("=" * 60)
        print(f"\n时间列: {time_column}")
        print(f"数值列: {value_column}")
        print(f"数据点: {n}")
        print(f"\n趋势: {trend}")
        print(f"斜率: {slope:.4f}")
        print(f"\n起始值: {value_sorted[0]:.2f} ({time_sorted[0].strftime('%Y-%m-%d')})")
        print(f"结束值: {value_sorted[-1]:.2f} ({time_sorted[-1].strftime('%Y-%m-%d')})")
        print(f"变化: {value_sorted[-1] - value_sorted[0]:.2f} ({((value_sorted[-1] / value_sorted[0] - 1) * 100):.1f}%)")
        print("=" * 60)

        return {
            'trend': trend,
            'slope': slope,
            'intercept': intercept,
            'start_date': time_sorted[0].strftime('%Y-%m-%d'),
            'end_date': time_sorted[-1].strftime('%Y-%m-%d'),
            'start_value': value_sorted[0],
            'end_value': value_sorted[-1],
            'change': value_sorted[-1] - value_sorted[0],
            'change_percent': ((value_sorted[-1] / value_sorted[0] - 1) * 100),
            'data_points': n,
        }

    def export_report(self, output_file):
        """导出报告到Markdown"""
        report = []
        report.append("# 数据分析报告\n")
        report.append(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        report.append("---\n")

        report.append("## 数据概览\n")
        report.append(f"- 总行数: {self.stats['total_rows']:,}\n")
        report.append(f"- 总列数: {self.stats['total_columns']}\n")
        report.append(f"- 列名: {', '.join(self.headers)}\n")

        report.append("\n## 列分析\n")

        for col, info in self.stats['columns'].items():
            report.append(f"\n### {col}\n")
            report.append(f"**类型**: {info['type']}\n")

            if info['type'] == 'numeric':
                s = info['stats']
                report.append(f"- 计数: {s['count']:,}\n")
                report.append(f"- 均值: {s['mean']:.2f}\n")
                report.append(f"- 中位数: {s['median']:.2f}\n")
                report.append(f"- 最小值: {s['min']:.2f}\n")
                report.append(f"- 最大值: {s['max']:.2f}\n")
                report.append(f"- 标准差: {s['std_dev']:.2f}\n")
                report.append(f"- Q1: {s['q1']:.2f}\n")
                report.append(f"- Q3: {s['q3']:.2f}\n")
            else:
                s = info['stats']
                report.append(f"- 唯一值: {s['unique']}\n")
                report.append(f"- 总计: {s['total']:,}\n")
                report.append(f"\n**最常见值**:\n")
                for val, count in s['most_common'][:10]:
                    percentage = (count / s['total']) * 100
                    report.append(f"- {val}: {count} ({percentage:.1f}%)\n")

        report.append("\n---\n")
        report.append("*报告由 Data Analysis Toolkit 自动生成*\n")

        report_text = ''.join(report)

        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(report_text, encoding='utf-8')

        print(f"\n✅ 报告已导出: {output_file}")

        return report_text


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description="Data Analysis Toolkit - 数据分析工具集",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s analyze data.csv                    # 分析CSV文件
  %(prog)s analyze data.json                   # 分析JSON文件
  %(prog)s trend data.csv --time "date" --value "sales"    # 趋势分析
  %(prog)s export data.csv --output report.md  # 导出报告
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='可用命令')

    # analyze命令
    analyze_parser = subparsers.add_parser('analyze', help='分析数据文件')
    analyze_parser.add_argument('file', help='数据文件路径（CSV或JSON）')

    # trend命令
    trend_parser = subparsers.add_parser('trend', help='趋势分析')
    trend_parser.add_argument('file', help='数据文件路径')
    trend_parser.add_argument('--time', '-t', required=True, help='时间列名')
    trend_parser.add_argument('--value', '-v', required=True, help='数值列名')

    # export命令
    export_parser = subparsers.add_parser('export', help='导出报告')
    export_parser.add_argument('file', help='数据文件路径')
    export_parser.add_argument('--output', '-o', default='report.md', help='输出文件路径')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 0

    toolkit = DataAnalysisToolkit()

    # 加载文件
    filepath = Path(args.file)
    if not filepath.exists():
        print(f"❌ 文件不存在: {args.file}")
        return 1

    if filepath.suffix.lower() == '.csv':
        if not toolkit.load_csv(args.file):
            return 1
    elif filepath.suffix.lower() == '.json':
        if not toolkit.load_json(args.file):
            return 1
    else:
        print(f"❌ 不支持的文件格式: {filepath.suffix}")
        print("支持的格式: .csv, .json")
        return 1

    # 执行命令
    if args.command == 'analyze':
        toolkit.generate_stats()

    elif args.command == 'trend':
        toolkit.generate_stats()
        toolkit.find_trends(args.time, args.value)

    elif args.command == 'export':
        toolkit.generate_stats()
        toolkit.export_report(args.output)

    return 0


if __name__ == '__main__':
    sys.exit(main())
