# -*- coding: utf-8 -*-
"""解决page夹具找不到问题，手动实现Playwright页面夹具"""
import pytest
from playwright.sync_api import sync_playwright, Page

@pytest.fixture(scope="function")  # 每个用例独立创建，适配并行
def page():
    with sync_playwright() as p:
        # 本地调试用可视化模式（headless=False），Linux无GUI用headless=True
        browser = p.chromium.launch(headless=False, slow_mo=100)
        page = browser.new_page()
        yield page  # 提供给用例使用
        page.close()
        browser.close()