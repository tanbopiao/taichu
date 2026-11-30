# -*- coding: utf-8 -*-
"""taichu_cli — 太初振荡谱命令行：self 自检 6 断言 + demo 演示。

用法：
    python taichu_cli.py self   # 六断言自检
    python taichu_cli.py demo   # 演示：合成→分解→封印→篡改现形→谱链
"""

import math
import sys

from taichu import TamperError, Taichu


def build() -> Taichu:
    return Taichu().add_mode(3, 1.0, 0.0).add_mode(7, 0.5, math.pi / 6)


def self_test() -> int:
    checks: list[tuple[str, bool]] = []

    # 1. 双基元合成 64 点，谱分解振幅精确还原
    t = build()
    sig = t.synthesize(64)
    spec = t.analyze(sig)
    checks.append(("合成谱振幅还原", abs(spec[3][0] - 1.0) < 1e-6 and abs(spec[7][0] - 0.5) < 1e-6))

    # 2. 谱重构残差趋零（analyze/reconstruct 互逆）
    checks.append(("谱重构残差趋零", t.residual(sig, spec) < 1e-6))

    # 3. 指纹 64 位十六进制且同谱同指纹
    _, fp = t.seal(sig)
    _, fp2 = t.seal(t.synthesize(64))
    checks.append(("指纹稳定且64位", fp == fp2 and len(fp) == 64))

    # 4. 篡改一个采样点，核验现形为 False
    tampered = list(sig)
    tampered[10] += 0.01
    checks.append(("篡改现形为False", t.verify(t.analyze(tampered), fp) is False))

    # 5. 篡改信号触发 TamperError（篡改现形）
    raised = False
    try:
        t.verify_signal(tampered, fp)
    except TamperError:
        raised = True
    checks.append(("篡改抛TamperError", raised))

    # 6. 三信号谱链封印可核验，抽环即断链现形
    s2 = Taichu().add_mode(5, 2.0).synthesize(48)
    chain = t.seal_chain([sig, s2, sig])
    ok_chain = t.verify_chain([sig, s2, sig], chain)
    broke = False
    try:
        t.verify_chain([sig, s2, sig], chain[:2])
    except TamperError:
        broke = True
    checks.append(("谱链核验与断链现形", ok_chain and broke))

    all_ok = True
    for name, ok in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}")
        all_ok = all_ok and ok
    print(f"self: {sum(ok for _, ok in checks)}/{len(checks)} assertions passed")
    return 0 if all_ok else 1


def demo() -> int:
    t = build()
    sig = t.synthesize(64)
    spec, fp = t.seal(sig)
    print(f"合成 64 点信号，分解得谱：{sorted(spec.keys())} 个周波分量")
    print(f"主分量 amp3={spec[3][0]} amp7={spec[7][0]}，指纹 {fp[:16]}…")
    tampered = list(sig)
    tampered[10] += 0.01
    try:
        t.verify_signal(tampered, fp)
    except TamperError as e:
        print(f"篡改一个采样点 → {e}")
    chain = t.seal_chain([sig, sig])
    print(f"谱链两环封印，核验结果：{t.verify_chain([sig, sig], chain)}")
    return 0


def main() -> int:
    cmd = sys.argv[1] if len(sys.argv) > 1 else "self"
    if cmd == "self":
        return self_test()
    if cmd == "demo":
        return demo()
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main())
