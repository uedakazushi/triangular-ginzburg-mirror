# 一穴トーラスの三角形と Ginzburg 正則性

2026-12-18 / v0.2　公開研究草稿。正本はこのリポジトリの main。

[研究方針](00_research_plan.md) → [作業指示](AGENTS.md) → [主原稿](papers/triangular-ginzburg-mirror.tex)・[研究ノート](notes/mirror.md) の順に参照する。

## 結果

- 一穴トーラス上の原始円の三角形から得るテンソルは、巡回行列式が正ならば C = a²+b²+c²−abc ≤ 0 と Ginzburg 正則性が同値。階数一局所系を許す。[捻りと消滅](papers/sections/helix.tex)・[有限和](papers/sections/triangles.tex)・[数値型の判定](papers/sections/arithmetic.tex)。C < 0 の場合、Xie–Li (1.2) の座標条件を変異軌道上で満たせるかは縮約代表と三つの隣で判定可能。原始円を許す軌道のうちその割合は、縮約代表の最大成分の上限 N に対し 1/N と同じオーダー。
- [345 型と平面三次曲線](papers/sections/cubic.tex)では、4 行 5 列の一次式行列の最大小行列式が幾何学的整な三次曲線をスキームとして定める場合に、正則性と曲線上の全点での階数 3 が同値。節点型の十五項族の同値類を決定。非局所自由な境界では始点 1、道長 5 の次元が 227 となる。
- [球面捻りの積](papers/sections/dynamics.tex)による正則性の判定と圏論的エントロピー。整三次曲線上の次数 3 ≤ b ≤ 12 の階数一捩れなし層と平面偏極から作る (3,b,2b−3) 型では、初回の逆反復での次数 −1 の射の次元が、直線束で 0、それ以外で 3。正の最小値を実現する型は代数的には 344、原始円では 345（変異と置換を除く）。

証明を記載した段階。非局所自由な境界の一部は下の有限整数計算を使用する。独立査読・形式証明・初出性の最終確認は未了。一般の 345 型の係数分類や六次元の wrapped 圏の同定は主張しない。
存在分類の参照元は [公開稿 v1.1](https://github.com/nonyan/triangular-ginzburg-classification/tree/v1.1)。

## 組版と検算

LuaTeX-ja と和文フォントを含む TeX Live、latexmk を使用する。リポジトリ直下から実行する。

```sh
latexmk
python3 code/boundary.py
python3 code/torus.py
```

- [boundary.py](code/boundary.py) は Python 3.11 以上の標準ライブラリだけを使用。345 型の節点の一形と尖点の二形について 1180 行 1200 列の整数行列を再構成し、単元ピボット 973 個を検証する。さらに b = 3,…,12 の各々につき節点・尖点の計 3 通りの関係式で切断次数 1 の全 9 成分を整数上で検証する。
- [torus.py](code/torus.py) は追加で SymPy を使用（1.14.0 で検証）。十五項の台、基底変換、最大小行列式、左核の恒等式と標数 2・長さ 10 までの Hilbert 関数を検算する。こちらは全次数証明には不要。
- PDF と SyncTeX の出力先は `build/`。VS Code ではリポジトリ直下を開いて推奨の LaTeX Workshop を用いる。生成物は追跡しない。
