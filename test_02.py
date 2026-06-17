# test_02.py - 自动化登录测试脚本
# 作者: 自动化测试工程师小白
# 描述: 使用Selenium+Pytest+Allure进行网站登录自动化测试并生成测试报告
# 环境: https://hmshop-test.itheima.net/Home/user/login.html

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import allure


# ==================== Fixtures ====================
@pytest.fixture(scope="function")
def setup_driver():
    """
    Fixture: 初始化浏览器驱动（每个测试函数执行前调用）
    """
    with allure.step("初始化Chrome浏览器驱动"):
        driver = webdriver.Chrome()
        driver.maximize_window()
        driver.implicitly_wait(10)
    yield driver
    with allure.step("关闭浏览器"):
        driver.quit()


@pytest.fixture(scope="function")
def open_login_page(setup_driver):
    """
    Fixture: 打开登录页面并返回driver对象
    """
    driver = setup_driver
    with allure.step("访问登录页面"):
        login_url = "https://hmshop-test.itheima.net/Home/user/login.html"
        driver.get(login_url)
        # ✅ 修复：使用 allure.attach()，第一个参数是内容，第二个是名称，第三个是类型
        allure.attach(login_url, name="登录页面URL", attachment_type=allure.attachment_type.TEXT)
    time.sleep(2)
    return driver


# ==================== 测试类 ====================
@allure.feature("用户登录功能")
@allure.story("成功登录场景")
class TestLogin:

    @allure.title("验证用户使用正确账号密码能够成功登录系统")
    @allure.description("测试用户输入正确的用户名、密码和验证码后，能够成功登录并跳转到首页")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.tag("登录", "冒烟测试", "P0")
    def test_login_success(self, open_login_page):
        """
        测试用例: 验证用户能够成功登录系统
        """
        driver = open_login_page

        # 步骤1: 输入用户名
        with allure.step("输入用户名: 17391595232"):
            username_input = driver.find_element(By.CSS_SELECTOR, "#username")
            username_input.clear()
            username_input.send_keys("17391595232")
            print("已输入用户名: 17391595232")

        # 步骤2: 输入密码
        with allure.step("输入密码: 123456"):
            password_input = driver.find_element(By.CSS_SELECTOR, "#password")
            password_input.clear()
            password_input.send_keys("123456")
            print("已输入密码: 123456")

        # 步骤3: 输入验证码
        with allure.step("输入验证码: 8888"):
            verify_code_input = driver.find_element(By.CSS_SELECTOR, "#verify_code")
            verify_code_input.clear()
            verify_code_input.send_keys("8888")
            print("已输入验证码: 8888")

        # 步骤4: 点击登录按钮
        with allure.step("点击登录按钮"):
            login_button = driver.find_element(By.CSS_SELECTOR, ".J-login-submit")
            login_button.click()
            print("已点击登录按钮")

        # 步骤5: 等待加载
        time.sleep(3)

        # 步骤6: 验证登录结果
        with allure.step("验证登录结果"):
            current_url = driver.current_url
            print(f"登录后当前URL: {current_url}")
            # ✅ 修复：使用 allure.attach()
            allure.attach(current_url, name="登录后URL", attachment_type=allure.attachment_type.TEXT)

            # 截图
            try:
                screenshot_bytes = driver.get_screenshot_as_png()
                allure.attach(
                    screenshot_bytes,
                    name="登录结果截图",
                    attachment_type=allure.attachment_type.PNG
                )
            except Exception as e:
                print(f"截图失败: {e}")

            # 断言
            assert "index" in current_url or "home" in current_url.lower(), "登录失败，未跳转到预期页面"
            print("✓ 登录成功！已跳转到首页")
            # ✅ 修复：使用 allure.attach()
            allure.attach("登录成功", name="测试结果", attachment_type=allure.attachment_type.TEXT)


# ==================== 主入口 ====================
if __name__ == "__main__":
    print("=" * 60)
    print("开始执行自动化登录测试")
    print("测试框架: Python + Selenium + Pytest + Allure")
    print("=" * 60)

    pytest.main([
        "-v",
        "-s",
        "--alluredir=./allure-results",
        __file__
    ])

    print("=" * 60)
    print("自动化测试执行完毕")
    print("=" * 60)

    print("\n📊 查看Allure测试报告的方法：")
    print("方法1: 在终端执行命令:")
    print("   allure serve ./allure-results")
    print("\n方法2: 先生成静态报告再打开:")
    print("   allure generate ./allure-results -o ./allure-report --clean")
    print("   allure open ./allure-report")
    print("=" * 60)