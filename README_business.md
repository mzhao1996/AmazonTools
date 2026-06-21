# AI Business Analyst

这是一个基于 LangChain 和 OpenAI 的智能商业分析助手。它能够理解用户的商业问题，并自主选择使用最合适的分析工具来提供专业的商业分析和建议。

## 功能特点

- 智能理解商业问题
- 自动选择合适的分析工具
- 市场分析
- 财务分析
- 竞争对手分析
- 商业战略规划
- 交互式对话界面

## 安装步骤

1. 克隆此仓库
2. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```
3. 创建 `.env` 文件并添加你的 OpenAI API 密钥：
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

## 使用方法

运行以下命令启动商业分析助手：
```bash
python business_analyst.py
```

### 使用示例

1. 市场分析：
```
Your business question: Analyze the market for electric vehicles in China, including market size, growth trends, and opportunities.
```

2. 财务分析：
```
Your business question: Analyze these financial metrics: Revenue: $10M, Profit Margin: 15%, Operating Costs: $7M, and provide recommendations for improvement.
```

3. 竞争对手分析：
```
Your business question: Analyze our main competitor Tesla in the electric vehicle market, including their strengths, weaknesses, and market position.
```

4. 商业战略：
```
Your business question: We want to enter the electric vehicle market in China. Please provide a strategic plan including market entry strategy, resource requirements, and timeline.
```

AI 助手会自动理解您的商业问题，并选择合适的分析工具来处理。您可以用自然语言描述您的需求，不需要记住特定的命令。

## 分析工具说明

1. 市场分析工具
   - 市场规模和增长分析
   - 市场趋势识别
   - 机会和风险评估
   - 市场进入建议

2. 财务分析工具
   - 财务健康状况评估
   - 关键财务比率分析
   - 现金流分析
   - 盈利能力分析
   - 投资建议

3. 竞争对手分析工具
   - 竞争对手概览
   - 竞争优势分析
   - 市场定位分析
   - SWOT分析
   - 战略建议

4. 商业战略工具
   - 现状分析
   - 战略目标设定
   - 行动计划制定
   - 资源需求规划
   - 实施时间表
   - 成功指标设定

## 注意事项

- 确保你有有效的 OpenAI API 密钥
- 需要稳定的网络连接
- 建议使用 Python 3.8 或更高版本
- 输入 'quit' 可以退出程序
- 提供的分析结果仅供参考，重要决策请咨询专业顾问 