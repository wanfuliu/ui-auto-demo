# -*- coding: utf-8 -*-
"""百度搜索用例：适配多线程并行，无冲突"""
import pytest
import yaml
from pathlib import Path
from playwright.sync_api import Page
#from src.pages.baidu_page import BaiduPage
from src.pages.baidu_page import BaiduPage

# 加载环境配置（跨平台路径，Windows/Linux通用）
CONFIG_PATH = Path(__file__).parent.parent.parent / "config" / "staging.yaml"
with open(CONFIG_PATH, "r", encoding="utf-8") as f:
    ENV_CONFIG = yaml.safe_load(f)

# 测试数据参数化：多组数据，并行时多线程同时执行不同数据
@pytest.mark.smoke  # 标记为冒烟用例
# @pytest.mark.parametrize是 pytest 框架中用于实现参数化测试的核心装饰器
@pytest.mark.parametrize("keyword", [   
    "UI自动化 并行执行",
    "Playwright Pytest",
    "Docker 容器化",
    "GitHub Actions CI/CD",
    "Web自动化 从0搭建"
])
def test_baidu_search_parallel(page: Page, keyword: str):
    """核心用例：百度搜索，适配并行执行"""
    # 初始化PO层
    baidu_page = BaiduPage(page)
    # 执行业务操作（独立执行，无共享状态）
    baidu_page.open_home(ENV_CONFIG["base_url"])
    baidu_page.do_search(keyword)
    # 断言结果（聚焦业务，无技术细节）
    assert keyword in page.title(), f"搜索失败：{keyword} 未出现在标题中"