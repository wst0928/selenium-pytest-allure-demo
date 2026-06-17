# 电商网站登录自动化测试项目

## 项目简介
针对测试环境（https://hmshop-test.itheima.net）的登录功能，基于 **Selenium + Pytest + Allure** 框架实现的 UI 自动化测试项目。

## 技术栈
- Python 3.10
- Pytest
- Selenium WebDriver
- Allure

## 项目结构
```
├── testdemo/
│   └── test_02.py    # 登录功能测试脚本
├── requirements.txt  # 项目依赖
└── README.md         # 项目说明
```

## 如何运行
1. 安装依赖：`pip install -r requirements.txt`
2. 执行测试：`python -m pytest testdemo/test_02.py -v -s --alluredir=./allure-results`
3. 查看报告：`allure serve ./allure-results`