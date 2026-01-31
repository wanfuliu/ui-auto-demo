# -*- coding: utf-8 -*-
"""百度首页PO层：元素和操作分离，适配并行"""
from playwright.sync_api import Page, Locator

class BaiduPage:
    def __init__(self, page: Page):
        # 页面元素定位器（统一管理，改一处生效）
        self.page = page
        self.search_input: Locator = page.locator("#chat-textarea")    # 百度页面搜索框
        self.search_btn: Locator = page.locator("#chat-submit-button") # 百度搜索按钮

    def open_home(self, base_url: str) -> None:
        """打开首页：每个用例独立传参，避免并行共享状态"""
        self.page.goto(base_url, wait_until="networkidle", timeout=30000)

    def do_search(self, keyword: str) -> None:
        """执行搜索：封装操作，用例直接调用"""
        self.search_input.fill(keyword, timeout=30000)
        self.search_btn.click(timeout=30000)
        self.page.wait_for_load_state("networkidle")