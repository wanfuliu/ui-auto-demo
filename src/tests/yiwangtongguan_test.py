# -*- coding: utf-8 -*-
from playwright.sync_api import Playwright, sync_playwright, expect
from playwright.sync_api import Page

def run(playwright: Playwright) -> None:

# def run(page: Page,playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    context = browser.new_context()
    
    # 测试环境
    page.goto("http://60.10.228.155:9001/#/myiframe/urlPath?src=http://60.10.228.155:9000/api-digital/cas/login?url=LyMvaW5kZXg=&appShow=2")
    # 生产环境
    #page.goto("https://authentication-center-new.ennew.com/login?appid=digitalcity&redirect=http://lkygf.lkennicity.com:9102/#/myiframe/urlPath?src=http%3A%2F%2Flkygf.lkennicity.com%3A9101%2Fapi-digital%2Fcas%2Flogin%3Furl%3DLyMvaW5kZXg%3D&appShow=2&tenantPageName=DigitalCityAuth")

    page.get_by_placeholder("请输入账号").click()
    print ("请输入账号")
    page.get_by_placeholder("请输入账号").fill("18632621512")  # 测试环境
    #page.get_by_placeholder("请输入账号").fill("18610612815")  # 生产环境
    
    page.get_by_placeholder("请输入密码").click()
    print ("请输入密码")
    page.get_by_placeholder("请输入密码").fill("aa12345!!")
    print ("点击登录")
    page.get_by_role("button", name="登录").click()
    
    page.frame_locator("iframe[name=\"iframeToken0\"]").locator("li").filter(has_text="监督受理").locator("img").click()
    
    page.wait_for_load_state("networkidle")
    expect(page.get_by_text("案件管理", exact=True)).to_be_visible()
    page.get_by_text("审核审批").click()
    page.wait_for_load_state("networkidle")
    expect(page.frame_locator("iframe[name=\"iframeToken1\"]").get_by_text("内部流转审批待审核列表", exact=True)).to_be_visible()
    print ("案件处置")
    page.get_by_role("menuitem", name="案件处置").locator("div").nth(1).click()
    expect(page.get_by_text("处置确认")).to_be_visible()
    
    page.get_by_role("button", name="刘万富1，监理组织").click()  # 测试环境
    # page.get_by_role("button", name="刘万富，城市运营中心").click()  # 生产环境


    page.get_by_text("退出").click()
    expect(page.get_by_role("button", name="登录")).to_be_visible()
    print ("退出到登录页面")
    # ---------------------
    context.close()
    browser.close()

with sync_playwright() as playwright:
    run(playwright)
