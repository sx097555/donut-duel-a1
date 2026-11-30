#!/usr/bin/env python3
"""Donut Duel entry: a 1 kg high-protein-flour donut recipe.

Writes the complete recipe to /output/entry.txt (1-1000 chars, UTF-8).
"""
import os

RECIPE = """一公斤高蛋白甜甜圈（约24个）
【用量】高筋面粉1000克、干酵母10克、细砂糖80克、鸡蛋2个（约100克）、全脂牛奶450毫升、无盐黄油80克、细盐12克。
【揉面】面粉、酵母、糖、盐、鸡蛋、牛奶混合，揉10分钟至光滑；加软化黄油再揉8分钟，拉出薄膜。
【发酵】一次发酵28℃、60分钟至2倍大，表面盖保鲜膜防干；排气分24个、滚圆，二次发酵32℃、40分钟，手指轻按缓慢回弹即完成。
【油炸】油温175℃，每面炸90秒至金黄，捞出沥油5分钟。
【糖霜一·香草糖霜】糖粉120克+牛奶30毫升+香草精3毫升，搅匀淋面。
【糖霜二·巧克力甘纳许】黑巧克力100克+淡奶油80毫升，隔水融化，蘸面撒彩针。
【不翻车】①油温低于170℃会吸油变腻，用温度计守住175℃；②发酵不到位会发硬，手指轻按缓慢回弹才算好；③炸好趁热撒糖、凉透再淋糖霜，松软能保持一整天。"""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {len(RECIPE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
