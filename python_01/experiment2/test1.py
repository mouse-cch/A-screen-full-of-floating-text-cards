import math


def taxi_fare_calculator():
    """
    出租车计费系统
    """
    # 计费规则参数
    STARTING_FARE = 10.0  # 起步价
    STARTING_DISTANCE = 3.0  # 起步里程
    UNIT_PRICE = 2.5  # 每公里单价
    WAITING_UNIT = 5.0  # 等待计费单位（分钟）
    WAITING_PRICE = 2.5  # 每单位等待时间费用

    print("=== 出租车计费系统 ===")

    # 获取行驶里程
    while True:
        try:
            distance = float(input("请输入行驶里程（公里）: "))
            if distance < 0:
                print("里程不能为负数，请重新输入！")
                continue
            break
        except ValueError:
            print("请输入有效的数字！")

    # 获取等待时间
    while True:
        try:
            waiting_time = float(input("请输入等待时间（分钟）: "))
            if waiting_time < 0:
                print("等待时间不能为负数，请重新输入！")
                continue
            break
        except ValueError:
            print("请输入有效的数字！")

    # 计算里程费用
    if distance <= STARTING_DISTANCE:
        # 不超过起步里程，只收起步价
        distance_fare = STARTING_FARE
        extra_distance = 0
    else:
        # 计算超出部分（向上取整）
        extra_distance = distance - STARTING_DISTANCE
        # 向上取整：不足1公里按1公里计算
        extra_distance_ceil = math.ceil(extra_distance)
        distance_fare = STARTING_FARE + extra_distance_ceil * UNIT_PRICE

    # 计算等待费用
    # 向下取整到5分钟的倍数：使用整数除法
    waiting_units = int(waiting_time) // int(WAITING_UNIT)
    waiting_fare = waiting_units * WAITING_PRICE

    # 计算总费用
    total_fare = distance_fare + waiting_fare

    # 输出详细计费信息
    print("\n=== 费用明细 ===")
    print(f"行驶里程: {distance} 公里")
    if distance > STARTING_DISTANCE:
        print(f"  - 起步里程({STARTING_DISTANCE}公里): {STARTING_FARE}元")
        print(
            f"  - 超出里程({extra_distance_ceil}公里): {extra_distance_ceil} × {UNIT_PRICE} = {extra_distance_ceil * UNIT_PRICE}元")
    else:
        print(f"  - 起步里程内: {STARTING_FARE}元")

    print(f"等待时间: {waiting_time} 分钟")
    if waiting_units > 0:
        print(f"  - 等待计费单位({waiting_units}个): {waiting_units} × {WAITING_PRICE} = {waiting_fare}元")
    else:
        print("  - 不足5分钟，不收取等待费用")

    print(f"总费用: {total_fare} 元")

    return total_fare


# 测试函数
def test_calculator():
    """
    测试函数，验证计费规则
    """
    test_cases = [
        (2.5, 0),  # 不足3公里，无等待
        (3.0, 0),  # 刚好3公里，无等待
        (4.2, 0),  # 超出1.2公里，按2公里计
        (5.1, 0),  # 超出2.1公里，按3公里计
        (3.0, 3),  # 3公里，等待3分钟（不足5分钟）
        (3.0, 7),  # 3公里，等待7分钟（按5分钟计）
        (4.5, 12),  # 综合测试
    ]

    print("=== 计费规则测试 ===")
    for i, (distance, waiting) in enumerate(test_cases, 1):
        print(f"\n测试案例 {i}: 里程{distance}公里, 等待{waiting}分钟")
        # 这里可以调用计费函数或直接计算预期结果
        # 实际应用中可以直接调用 taxi_fare_calculator() 函数


# 运行程序
if __name__ == "__main__":
    # 运行计费系统
    fare = taxi_fare_calculator()

    # 可选：运行测试案例
    # test_calculator()