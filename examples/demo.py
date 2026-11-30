# -*- coding: utf-8 -*-
"""taichu 示例：路径自举，直接运行即可演示合成→分解→封印→篡改现形→谱链。"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import math  # noqa: E402

from taichu import TamperError, Taichu  # noqa: E402


def main() -> int:
    t = Taichu().add_mode(3, 1.0, 0.0).add_mode(7, 0.5, math.pi / 6)
    sig = t.synthesize(64)
    spec, fp = t.seal(sig)
    print(f"合成 64 点信号，谱分解：amp3={spec[3][0]} amp7={spec[7][0]}")
    print(f"残差 {t.residual(sig, spec):.2e}，指纹 {fp[:16]}…")

    tampered = list(sig)
    tampered[10] += 0.01
    try:
        t.verify_signal(tampered, fp)
        print("未检出篡改（不应发生）")
    except TamperError as e:
        print(f"篡改现形：{e}")

    chain = t.seal_chain([sig, sig, sig])
    print(f"谱链三环核验：{t.verify_chain([sig, sig, sig], chain)}")
    try:
        t.verify_chain([sig, sig, sig], chain[:2])
    except TamperError as e:
        print(f"断链现形：{e}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
