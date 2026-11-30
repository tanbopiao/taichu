# -*- coding: utf-8 -*-
"""taichu — 太初·原初振荡谱 (Primordial-Begin oscillation spectrum)

道统语义：太初者，万有之始，气之先动。一元既动，生波成谱；谱者，万相之影。
工程语义：以「频率/振幅/相位」三参数定义最小振荡基元；
         信号由基元合成而来，亦可分解还谱——合成、分解、指纹封印、链式核验四事闭环。
         谱指纹不符即篡改现形，链环不接即断链现形。

仅依赖标准库。
"""

from __future__ import annotations

import hashlib
import json
import math

__all__ = ["Taichu", "TamperError"]


class TamperError(Exception):
    """谱指纹不符（篡改现形）或链环断裂（断链现形）时抛出。"""


class Taichu:
    """太初振荡谱：确定性振荡基元的合成、分解、封印与核验。"""

    ZERO_LINK = "0" * 64

    def __init__(self, precision: int = 9):
        if precision < 1:
            raise ValueError("precision 须为正整数")
        self.precision = precision
        self.modes: list[tuple[float, float, float]] = []

    # ---------- 基元 ----------

    def add_mode(self, freq: int, amp: float, phase: float = 0.0) -> "Taichu":
        """登记一个原初振荡基元：freq 周波数（非负整数），amp 振幅（非负），phase 初相。"""
        if not isinstance(freq, int) or freq < 0:
            raise ValueError("freq 须为非负整数")
        if amp < 0:
            raise ValueError("amp 须非负")
        self.modes.append((float(freq), float(amp), float(phase)))
        return self

    # ---------- 合成 ----------

    def synthesize(self, n: int) -> list[float]:
        """由基元合成 n 点周期信号：s[k] = Σ A·cos(2πfk/n + φ)。"""
        if n <= 0:
            raise ValueError("n 须为正整数")
        return [
            sum(a * math.cos(2.0 * math.pi * f * k / n + p) for f, a, p in self.modes)
            for k in range(n)
        ]

    # ---------- 分解 ----------

    def analyze(self, signal: list[float]) -> dict[int, tuple[float, float]]:
        """将信号分解为振荡谱：{freq: (amp, phase)}，覆盖 0..n//2 全部整数周波。"""
        n = len(signal)
        if n < 2:
            raise ValueError("signal 至少需要 2 个采样点")
        spectrum: dict[int, tuple[float, float]] = {}
        half = n // 2
        for f in range(half + 1):
            re = sum(signal[k] * math.cos(2.0 * math.pi * f * k / n) for k in range(n))
            im = sum(signal[k] * math.sin(2.0 * math.pi * f * k / n) for k in range(n))
            if f == 0 or (n % 2 == 0 and f == half):
                amp = abs(re) / n
                phase = 0.0 if re >= 0 else math.pi
            else:
                amp = 2.0 * math.hypot(re, im) / n
                phase = -math.atan2(im, re)
            spectrum[f] = (round(amp, self.precision), round(phase, self.precision))
        return spectrum

    def reconstruct(self, spectrum: dict[int, tuple[float, float]], n: int) -> list[float]:
        """由谱重构信号，与 analyze 互为逆操作。"""
        if n <= 0:
            raise ValueError("n 须为正整数")
        out = [0.0] * n
        for f, (amp, phase) in spectrum.items():
            for k in range(n):
                out[k] += amp * math.cos(2.0 * math.pi * f * k / n + phase)
        return out

    def residual(self, signal: list[float], spectrum: dict[int, tuple[float, float]]) -> float:
        """原信号与谱重构信号的最大绝对偏差。"""
        rebuilt = self.reconstruct(spectrum, len(signal))
        return max(abs(a - b) for a, b in zip(signal, rebuilt))

    # ---------- 封印与核验 ----------

    def fingerprint(self, spectrum: dict[int, tuple[float, float]]) -> str:
        """谱的规范化 sha256 指纹：同谱同指纹，一字之改指纹必变。"""
        canonical = json.dumps(
            {str(f): list(v) for f, v in sorted(spectrum.items())},
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        )
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    def seal(self, signal: list[float]) -> tuple[dict[int, tuple[float, float]], str]:
        """封印：分析成谱并出具指纹。"""
        spectrum = self.analyze(signal)
        return spectrum, self.fingerprint(spectrum)

    def verify(self, spectrum: dict[int, tuple[float, float]], fingerprint: str) -> bool:
        """核验谱指纹：一致为 True，被篡改则现形为 False。"""
        return self.fingerprint(spectrum) == fingerprint

    def verify_signal(self, signal: list[float], fingerprint: str) -> dict[int, tuple[float, float]]:
        """核验原始信号：指纹不符即抛 TamperError（篡改现形）。"""
        spectrum = self.analyze(signal)
        if self.fingerprint(spectrum) != fingerprint:
            raise TamperError("谱指纹不符，篡改现形")
        return spectrum

    # ---------- 谱链 ----------

    def seal_chain(self, signals: list[list[float]]) -> list[dict[str, str]]:
        """谱链封印：逐环哈希链接，环环相扣，断一环则全链现形。"""
        chain: list[dict[str, str]] = []
        prev = self.ZERO_LINK
        for signal in signals:
            spectrum = self.analyze(signal)
            fp = self.fingerprint(spectrum)
            link = hashlib.sha256((prev + fp).encode("utf-8")).hexdigest()
            chain.append({"fingerprint": fp, "link": link})
            prev = link
        return chain

    def verify_chain(self, signals: list[list[float]], chain: list[dict[str, str]]) -> bool:
        """谱链核验：任一信号被篡改（篡改现形）或链环被动过（断链现形）即抛 TamperError。"""
        if len(signals) != len(chain):
            raise TamperError("信号数与链环数不符，断链现形")
        prev = self.ZERO_LINK
        for signal, record in zip(signals, chain):
            spectrum = self.analyze(signal)
            fp = self.fingerprint(spectrum)
            if fp != record["fingerprint"]:
                raise TamperError("谱指纹不符，篡改现形")
            link = hashlib.sha256((prev + fp).encode("utf-8")).hexdigest()
            if link != record["link"]:
                raise TamperError("链环断裂，断链现形")
            prev = link
        return True
