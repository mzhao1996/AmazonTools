# AI Language Assistant

这是一个基于 LangChain 和 OpenAI 的智能语言助手。它能够理解用户的自然语言请求，并自主选择使用语法检查或翻译功能来帮助用户。

## 功能特点

- 智能理解用户意图
- 自动选择合适的工具
- 英语语法检查
- 英文到中文的翻译
- 提供文化背景说明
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

运行以下命令启动语言助手：
```bash
python grammar_checker.py
```

### 使用示例

1. 语法检查：
```
Your request: Please check the grammar of this sentence: "I goes to school yesterday."
```

2. 翻译请求：
```
Your request: Can you translate this to Chinese: "The early bird catches the worm."
```

3. 混合请求：
```
Your request: Check the grammar of this sentence and then translate it to Chinese: "I goes to school yesterday."
```

AI 助手会自动理解您的请求，并选择合适的工具来处理。您可以用自然语言描述您的需求，不需要记住特定的命令。

## 注意事项

- 确保你有有效的 OpenAI API 密钥
- 需要稳定的网络连接
- 建议使用 Python 3.8 或更高版本
- 输入 'quit' 可以退出程序 