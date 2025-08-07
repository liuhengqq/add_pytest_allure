import allure
import logging

# 设置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def add(a, b):
    logger.info(f"正在执行加法：{a} + {b}")
    return a + b

@allure.feature("加法功能")
@allure.story("基础加法运算")
def test_add_two_positive_numbers():
    with allure.step("加 1 和 2"):
        result = add(1, 2)
        logger.info(f"加法结果：{result}")
        assert result == 3

@allure.feature("加法功能")
@allure.story("带负数的加法")
def test_add_negative_number():
    with allure.step("加 -1 和 3"):
        result = add(-1, 3)
        logger.info(f"加法结果：{result}")
        assert result == 2
