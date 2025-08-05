# Makefile for Dreamera ComfyUI Workflow Server

.PHONY: help install format lint type-check test clean run dev

help: ## 显示此帮助信息
	@echo "可用命令:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## 安装依赖和开发工具
	pip install -r requirements.txt
	pip install black isort flake8 mypy pre-commit pytest pytest-cov
	pre-commit install

format: ## 格式化代码 (Black + isort)
	black .
	isort .

format-check: ## 检查代码格式 (不修改文件)
	black --check .
	isort --check-only .

lint: ## 运行代码检查 (flake8)
	flake8 app/ comfyui_client/ main.py start.py

type-check: ## 运行类型检查 (mypy)
	mypy app/ comfyui_client/ main.py start.py

test: ## 运行测试
	pytest tests/ -v --cov=app --cov=comfyui_client --cov-report=html --cov-report=term

clean: ## 清理生成的文件
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .coverage htmlcov/ .pytest_cache/ .mypy_cache/

run: ## 运行服务器
	python start.py

dev: ## 开发模式运行 (自动重载)
	python start.py --reload

docker-build: ## 构建Docker镜像
	docker build -t dreamera/comfyui-workflow-server:latest .

docker-run: ## 运行Docker容器
	docker run -p 8000:8000 --env-file .env dreamera/comfyui-workflow-server:latest

quality: format lint type-check ## 运行所有代码质量检查

ci: format-check lint type-check test ## 运行CI流水线检查

all: clean install quality test ## 完整的开发环境设置和检查