# taichu 回归用例（Regression）

## R1 谱分解回归
合成（双基元，64 点）→ analyze 分解 → reconstruct 重构，与原信号最大残差须 < 1e-6；
主分量振幅 amp3=1.0、amp7=0.5 还原误差 < 1e-6。任何改动后重跑，防止分解精度回退。

## R2 指纹回归
同一信号两次 seal 指纹必须一致（64 位十六进制）；篡改任一采样点后指纹必变，
verify 现形为 False，verify_signal 抛 TamperError（篡改现形）。防止指纹规范化逻辑被改坏。

## R3 谱链回归
三信号 seal_chain 封印后 verify_chain 须通过；篡改中间信号或抽掉任一环，
verify_chain 必须抛 TamperError（篡改现形 / 断链现形）。防止链式封印逻辑被弱化。

回归方式：`python -m unittest discover -v` 全绿 + `python taichu_cli.py self` 六断言全过。
