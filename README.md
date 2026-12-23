# taichu
> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
[Taixuan Sequence] Taichu - Primordial-Begin oscillation spectrum

## 定名语义
太初，万有之始、气之先动：一元既动，生波成谱，谱者万相之影。
Taichu - Primordial-Begin oscillation spectrum：以最小振荡基元生成一切信号，谱可还原其初。

## 定名语义与工程映射

| 道统语义 | 工程语义 |
|---|---|
| 太初基元 | 振荡模式（freq/amp/phase 三参数），`add_mode` |
| 一动生波 | 确定性信号合成，`synthesize(n)` |
| 万相归谱 | 频谱分解 `{freq: (amp, phase)}`，`analyze` |
| 谱还原初 | 谱重构与残差度量，`reconstruct` / `residual` |
| 谱指纹 | 规范化 sha256 封印，`seal` / `fingerprint` / `verify` |
| 篡改现形 | 指纹不符即 `TamperError`，`verify_signal` |
| 谱链环环相扣 | 逐环哈希链封印，`seal_chain` / `verify_chain`，断链现形 |

## 快速开始

```bash
python -m unittest discover -v   # 12 测全绿
python taichu_cli.py self        # 六断言自检
python taichu_cli.py demo        # 演示
python examples/demo.py          # 路径自举示例
```

```python
from taichu import Taichu
t = Taichu().add_mode(3, 1.0, 0.0).add_mode(7, 0.5)
sig = t.synthesize(64)          # 合成
spec, fp = t.seal(sig)          # 分解 + 指纹封印
assert t.verify(spec, fp)       # 核验通过；篡改即现形
```

## 六件套清单

| 件 | 文件 |
|---|---|
| 核心 | `taichu.py` |
| 测试 | `test_taichu.py`（12 例） |
| CLI | `taichu_cli.py`（self 六断言 + demo） |
| 示例 | `examples/demo.py` |
| 回归 | `tests/regression.md`（R1–R3） |
| 说明 | `README.md`（本文件） |

## Usage

无需安装，仅依赖 Python 标准库；克隆后按「快速开始」验证即可。

## 保存价值与利用方案

价值：太初仓以最小完备的方式固化「模式合成—谱分解—指纹封印—链式核验」闭环，
是体系内一切"确定性生成 + 防篡改核验"叙事的最小教学件与验收样版。
利用：①作为新仓六件套长成的参考骨架；②谱链封印可直接复用于快照/账本类仓的完整性核验；
③合成—分解互逆性质可作为其他数值仓回归测试的对照基准。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is taichu?**
taichu (taichu) — 太初，万有之始、气之先动：一元既动，生波成谱，谱者万相之影。 Taichu - Primordial-Begin oscillation spectrum：以最小振荡基元生成一切信号，谱可还原其初。. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python -m unittest discover -v   # 12 测全绿
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
