import math
from typing import List
from fastmcp import FastMCP


# 创建一个 FastMCP 服务器实例，变量名 mcp 非常重要，
# FastMCP Cloud 会用这个对象来启动服务器
mcp = FastMCP(name="Calculator MCP Server")


# ========== 基础四则运算 ==========

@mcp.tool
def add(a: float, b: float) -> float:
    """计算 a + b"""
    return a + b


@mcp.tool
def subtract(a: float, b: float) -> float:
    """计算 a - b"""
    return a - b


@mcp.tool
def multiply(a: float, b: float) -> float:
    """计算 a * b"""
    return a * b


@mcp.tool
def divide(a: float, b: float) -> float:
    """计算 a / b，当 b 为 0 时抛出错误"""
    if b == 0:
        raise ValueError("除数 b 不能为 0")
    return a / b


# ========== 指数和对数运算 ==========

@mcp.tool
def power(base: float, exponent: float) -> float:
    """计算 base 的 exponent 次幂，即 base^exponent"""
    return math.pow(base, exponent)


@mcp.tool
def sqrt(x: float) -> float:
    """计算 x 的平方根，x 必须 >= 0"""
    if x < 0:
        raise ValueError("被开方数 x 必须 >= 0")
    return math.sqrt(x)


@mcp.tool
def cbrt(x: float) -> float:
    """计算 x 的立方根"""
    return math.cbrt(x) if hasattr(math, 'cbrt') else math.pow(x, 1/3)


@mcp.tool
def log(x: float, base: float = math.e) -> float:
    """计算以 base 为底 x 的对数，默认以 e 为底（自然对数）"""
    if x <= 0:
        raise ValueError("真数 x 必须 > 0")
    if base <= 0 or base == 1:
        raise ValueError("底数 base 必须 > 0 且 != 1")
    return math.log(x, base)


@mcp.tool
def ln(x: float) -> float:
    """计算 x 的自然对数（以 e 为底）"""
    if x <= 0:
        raise ValueError("真数 x 必须 > 0")
    return math.log(x)


@mcp.tool
def log10(x: float) -> float:
    """计算 x 的常用对数（以 10 为底）"""
    if x <= 0:
        raise ValueError("真数 x 必须 > 0")
    return math.log10(x)


@mcp.tool
def log2(x: float) -> float:
    """计算 x 的以 2 为底的对数"""
    if x <= 0:
        raise ValueError("真数 x 必须 > 0")
    return math.log2(x)


# ========== 三角函数（角度以弧度为单位） ==========

@mcp.tool
def sin(x: float) -> float:
    """计算 x 的正弦值，x 为弧度"""
    return math.sin(x)


@mcp.tool
def cos(x: float) -> float:
    """计算 x 的余弦值，x 为弧度"""
    return math.cos(x)


@mcp.tool
def tan(x: float) -> float:
    """计算 x 的正切值，x 为弧度"""
    return math.tan(x)


@mcp.tool
def asin(x: float) -> float:
    """计算 x 的反正弦值（arcsin），返回弧度，x 必须在 [-1, 1] 范围内"""
    if x < -1 or x > 1:
        raise ValueError("x 必须在 [-1, 1] 范围内")
    return math.asin(x)


@mcp.tool
def acos(x: float) -> float:
    """计算 x 的反余弦值（arccos），返回弧度，x 必须在 [-1, 1] 范围内"""
    if x < -1 or x > 1:
        raise ValueError("x 必须在 [-1, 1] 范围内")
    return math.acos(x)


@mcp.tool
def atan(x: float) -> float:
    """计算 x 的反正切值（arctan），返回弧度"""
    return math.atan(x)


@mcp.tool
def atan2(y: float, x: float) -> float:
    """计算 atan2(y, x)，返回点 (x, y) 的极角（弧度），范围 [-π, π]"""
    return math.atan2(y, x)


@mcp.tool
def degrees_to_radians(degrees: float) -> float:
    """将角度转换为弧度"""
    return math.radians(degrees)


@mcp.tool
def radians_to_degrees(radians: float) -> float:
    """将弧度转换为角度"""
    return math.degrees(radians)


# ========== 双曲函数 ==========

@mcp.tool
def sinh(x: float) -> float:
    """计算 x 的双曲正弦值"""
    return math.sinh(x)


@mcp.tool
def cosh(x: float) -> float:
    """计算 x 的双曲余弦值"""
    return math.cosh(x)


@mcp.tool
def tanh(x: float) -> float:
    """计算 x 的双曲正切值"""
    return math.tanh(x)


# ========== 阶乘和组合数学 ==========

@mcp.tool
def factorial(n: int) -> int:
    """计算 n 的阶乘，n 必须 >= 0"""
    if n < 0:
        raise ValueError("n 必须 >= 0")
    return math.factorial(n)


@mcp.tool
def combination(n: int, k: int) -> int:
    """计算组合数 C(n, k) = n! / (k! * (n-k)!)，n >= k >= 0"""
    if n < 0 or k < 0 or k > n:
        raise ValueError("n >= k >= 0 必须成立")
    return math.comb(n, k) if hasattr(math, 'comb') else math.factorial(n) // (math.factorial(k) * math.factorial(n - k))


@mcp.tool
def permutation(n: int, k: int) -> int:
    """计算排列数 P(n, k) = n! / (n-k)!，n >= k >= 0"""
    if n < 0 or k < 0 or k > n:
        raise ValueError("n >= k >= 0 必须成立")
    return math.perm(n, k) if hasattr(math, 'perm') else math.factorial(n) // math.factorial(n - k)


# ========== 其他常用数学函数 ==========

@mcp.tool
def abs_value(x: float) -> float:
    """计算 x 的绝对值"""
    return abs(x)


@mcp.tool
def floor(x: float) -> int:
    """向下取整，返回不大于 x 的最大整数"""
    return math.floor(x)


@mcp.tool
def ceil(x: float) -> int:
    """向上取整，返回不小于 x 的最小整数"""
    return math.ceil(x)


@mcp.tool
def round_number(x: float, ndigits: int = 0) -> float:
    """四舍五入到指定小数位数，ndigits 为小数位数"""
    return round(x, ndigits)


@mcp.tool
def gcd(a: int, b: int) -> int:
    """计算 a 和 b 的最大公约数"""
    return math.gcd(a, b)


@mcp.tool
def lcm(a: int, b: int) -> int:
    """计算 a 和 b 的最小公倍数"""
    return abs(a * b) // math.gcd(a, b) if a != 0 and b != 0 else 0


# ========== 统计函数 ==========

@mcp.tool
def mean(numbers: List[float]) -> float:
    """计算一组数字的算术平均值"""
    if not numbers:
        raise ValueError("数字列表不能为空")
    return sum(numbers) / len(numbers)


@mcp.tool
def median(numbers: List[float]) -> float:
    """计算一组数字的中位数"""
    if not numbers:
        raise ValueError("数字列表不能为空")
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    if n % 2 == 0:
        return (sorted_nums[n//2 - 1] + sorted_nums[n//2]) / 2
    else:
        return sorted_nums[n//2]


@mcp.tool
def variance(numbers: List[float]) -> float:
    """计算一组数字的方差（总体方差）"""
    if not numbers:
        raise ValueError("数字列表不能为空")
    if len(numbers) == 1:
        return 0.0
    mu = mean(numbers)
    return sum((x - mu) ** 2 for x in numbers) / len(numbers)


@mcp.tool
def std_dev(numbers: List[float]) -> float:
    """计算一组数字的标准差（总体标准差）"""
    return math.sqrt(variance(numbers))


@mcp.tool
def sum_list(numbers: List[float]) -> float:
    """计算一组数字的和"""
    return sum(numbers)


@mcp.tool
def product_list(numbers: List[float]) -> float:
    """计算一组数字的乘积"""
    if not numbers:
        return 1.0
    result = 1.0
    for num in numbers:
        result *= num
    return result


# ========== 高级数学函数 ==========

@mcp.tool
def exp(x: float) -> float:
    """计算 e 的 x 次幂，即 e^x"""
    return math.exp(x)


@mcp.tool
def erf(x: float) -> float:
    """计算 x 的误差函数（error function）"""
    return math.erf(x)


@mcp.tool
def gamma(x: float) -> float:
    """计算 x 的伽马函数值，x 必须 > 0"""
    if x <= 0:
        raise ValueError("x 必须 > 0")
    return math.gamma(x)


if __name__ == "__main__":
    # 本地开发调试用的启动方式
    # 会在 http://127.0.0.1:8000/mcp 暴露 MCP 端点
    mcp.run(transport="http", host="0.0.0.0", port=8000)