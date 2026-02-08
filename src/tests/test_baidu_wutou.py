# -*- coding: utf-8 -*-
"""百度搜索用例：适配多线程并行，无冲突（已集成headless无头模式，两种场景可选）"""
import pytest
import yaml
from pathlib import Path
from playwright.sync_api import Page, sync_playwright  # 新增sync_playwright导入（用于无头模式配置）
from src.pages.baidu_page import BaiduPage

# 加载环境配置（跨平台路径，Windows/Linux通用）
CONFIG_PATH = Path(__file__).parent.parent.parent / "config" / "staging.yaml"
with open(CONFIG_PATH, "r", encoding="utf-8") as f:
    ENV_CONFIG = yaml.safe_load(f)

# 场景1：适配并行执行（推荐，结合Playwright夹具，自动适配Linux容器无GUI环境）
# 核心：通过fixture控制无头模式，不修改用例核心逻辑，完美兼容本地并行和容器执行
@pytest.fixture(scope="function")  # 每个用例独立创建浏览器，避免并行冲突
def page_headless():
    """自定义headless无头模式夹具，Linux容器执行专用（无GUI），本地调试可临时改为headless=False"""
    with sync_playwright() as p:
        # headless=True：无头模式（不弹出浏览器，适合Linux容器/后台执行）
        # headless=False：可视化模式（弹出浏览器，适合本地调试）
        browser = p.chromium.launch(headless=True, slow_mo=100, timeout=30000)
        page = browser.new_page()
        yield page  # 提供给用例使用
        page.close()
        browser.close()

# 测试数据参数化：多组数据，并行时多线程同时执行不同数据
@pytest.mark.smoke  # 标记为冒烟用例
@pytest.mark.parametrize("keyword", [
    "UI自动化 并行执行",
    "Playwright Pytest",
    "Docker 容器化",
    "GitHub Actions CI/CD",
    "Web自动化 从0搭建"
])
def test_baidu_search_parallel(page_headless: Page, keyword: str):  # 改用自定义无头模式夹具page_headless
    """核心用例：百度搜索，适配并行执行+headless无头模式（Linux容器首选）"""
    # 初始化PO层
    baidu_page = BaiduPage(page_headless)  # 传入无头模式的page实例
    # 执行业务操作（独立执行，无共享状态，无头模式后台运行）
    baidu_page.open_home(ENV_CONFIG["base_url"])
    baidu_page.do_search(keyword)
    # 断言结果（聚焦业务，无技术细节）
    assert keyword in page_headless.title(), f"搜索失败：{keyword} 未出现在标题中"

# 场景2：简单调试版（无需自定义夹具，直接在PO层/用例中控制，适合快速测试）
@pytest.mark.smoke
def test_baidu_search_headless_demo():
    """简单版：直接在测试用例中集成headless无头模式（无需依赖夹具）"""
    with sync_playwright() as p:
        # 启动无头模式浏览器（不弹出窗口，后台执行）
        browser = p.chromium.launch(headless=True, slow_mo=100)
        page = browser.new_page()
        # 初始化PO层并执行业务
        baidu_page = BaiduPage(page)
        baidu_page.open_home(ENV_CONFIG["base_url"])
        baidu_page.do_search("Playwright headless模式")
        # 断言
        assert "Playwright headless模式" in page.title()
        # 关闭浏览器（必做，避免资源泄露）
        page.close()
        browser.close()

# 关键说明（贴合本文档流程，必看）
# 1.  本地调试：将上述headless=True改为headless=False，即可弹出浏览器查看执行过程
# 2.  容器执行：必须保持headless=True（Linux无GUI环境），否则会启动失败
# 3.  并行兼容：场景1的夹具模式（page_headless）完美适配pytest-xdist并行，与本文档阶段2的并行配置完全匹配
# 4.  与Dockerfile适配：本文档Dockerfile中已配置无GUI执行环境，使用场景1的用例可直接在容器中并行执行，无需额外修改