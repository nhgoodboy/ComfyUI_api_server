# Contributing to Dreamera

感谢您对 Dreamera 项目的兴趣！我们欢迎任何形式的贡献，包括但不限于代码、文档、错误报告和功能建议。

## 🤝 贡献方式

### 报告问题
- 使用 [GitHub Issues](https://github.com/your-username/dreamera/issues) 报告 bug
- 在报告问题时，请提供详细的复现步骤和环境信息
- 搜索现有 issues 以避免重复报告

### 提交功能请求
- 使用 GitHub Issues 提交功能请求
- 详细描述您希望添加的功能和使用场景
- 解释为什么这个功能对项目有价值

### 代码贡献

#### 开发环境设置
1. Fork 项目仓库
2. 克隆您的 fork:
   ```bash
   git clone https://github.com/your-username/dreamera.git
   cd dreamera
   ```
3. 创建开发分支:
   ```bash
   git checkout -b feature/your-feature-name
   ```
4. 安装依赖:
   ```bash
   # 安装主服务依赖
   cd comfyui_workflow_server
   pip install -r requirements.txt
   
   # 安装测试系统依赖
   cd ../workflow_test_system
   pip install -r requirements.txt
   ```

#### 代码规范
- 使用 Python 类型注解
- 遵循 PEP 8 代码风格
- 为新功能添加适当的测试
- 确保代码通过现有测试
- 更新相关文档

#### 提交流程
1. 确保您的代码符合项目的代码规范
2. 运行测试确保没有破坏现有功能
3. 提交代码并推送到您的 fork:
   ```bash
   git add .
   git commit -m "feat: add your feature description"
   git push origin feature/your-feature-name
   ```
4. 创建 Pull Request

### 文档贡献
- 改进现有文档的准确性和清晰度
- 添加缺失的文档
- 翻译文档到其他语言
- 修复文档中的错误或过时信息

## 📝 提交信息规范

使用 [Conventional Commits](https://www.conventionalcommits.org/) 格式：

- `feat:` 新功能
- `fix:` 错误修复
- `docs:` 文档更新
- `style:` 代码格式化
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 其他杂项

示例：
```
feat: add support for new image format
fix: resolve memory leak in workflow processing
docs: update API documentation
```

## 🧪 测试

在提交代码之前，请确保：
- 现有测试通过
- 为新功能添加测试
- 测试覆盖重要的边界情况

运行测试：
```bash
# 在项目根目录
cd comfyui_workflow_server
pytest

cd ../workflow_test_system
pytest
```

## 📋 Pull Request 检查清单

在提交 PR 之前，请确保：
- [ ] 代码符合项目风格指南
- [ ] 包含适当的测试
- [ ] 文档已更新（如果需要）
- [ ] 提交信息遵循规范
- [ ] 没有合并冲突
- [ ] 所有 CI 检查通过

## 🎯 贡献重点领域

我们特别欢迎在以下领域的贡献：
- 新的工作流支持
- 性能优化
- 错误处理改进
- 文档和示例
- 测试用例
- 国际化支持

## 💬 交流渠道

- GitHub Issues: 问题报告和功能讨论
- GitHub Discussions: 一般讨论和问答
- Pull Request: 代码审查和技术讨论

## 📄 许可证

通过贡献代码，您同意您的贡献将在 [MIT License](LICENSE) 下发布。

## 🙏 致谢

感谢所有为 Dreamera 项目做出贡献的开发者！您的贡献让这个项目变得更好。

---

如果您有任何问题或需要帮助，请不要犹豫在 GitHub Issues 中提问。我们很乐意帮助新贡献者入门！