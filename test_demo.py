from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    # 启动Edge浏览器（可视化，方便调试）
    browser = p.chromium.launch(headless=False, slow_mo=500)
    page = browser.new_page()
    page.goto("https://www.baidu.com")
    print("查找并赋值#kw")
    page.locator("#chat-textarea").fill("UI自动化从0搭建")
    print("查找并赋值#su")
    page.locator("#chat-submit-button").click()
    print("查找并赋值networkidle")
    page.wait_for_load_state("networkidle")
    print("页面标题：", page.title())
    browser.close()