# SzegedCN
[![Beamer](https://img.shields.io/badge/LaTeX-Beamer-008080?logo=latex)](https://ctan.org/pkg/beamer)
[![XeLaTeX](https://img.shields.io/badge/Compiler-XeLaTeX-4747BA)](https://ctan.org/pkg/xetex)
[![License](https://img.shields.io/badge/License-LPPL%201.3c-4747BA)](LICENSE)
[![PDF](https://img.shields.io/badge/PDF-Preview-4747BA)](docs/SzegedCN-demo.pdf)
[![Overleaf](https://img.shields.io/badge/Overleaf-Open%20Online-47A141?logo=overleaf&logoColor=white)](https://www.overleaf.com/docs?snip_uri=https%3A%2F%2Fgithub.com%2FRulakas%2FSzegedCN%2Farchive%2Frefs%2Fheads%2Fmain.zip)
[![Stars](https://img.shields.io/github/stars/Rulakas/SzegedCN?style=flat&logo=github&color=4747BA)](https://github.com/Rulakas/SzegedCN/stargazers)

面向中文学术报告和课程教学的Beamer主题，基于Szeged样式和dolphin配色的中文优化版本。

提供经典导航布局、中文字体适配、自适应间距、帧号、语义色框及标题标志，支持4:3（推荐使用）和16:9。

<p align="center">
  <img src="docs/assets/SzegedCN-layout-anatomy.svg" width="85%">
</p>

## 使用

安装TeX Live或MiKTeX（含Beamer、CTeX及主题所需宏包），将 `beamerthemeSzegedCN.sty` 放在主文件同一目录。使用 XeLaTeX 编译两次：

```sh
xelatex main.tex
xelatex main.tex
```

也可在 Overleaf 中选择 XeLaTeX。宽屏使用 `aspectratio=169`，默认优先使用思源黑体，缺失时自动回退。

```latex
\documentclass[10pt,aspectratio=43,fontset=none]{ctexbeamer}
\usetheme{SzegedCN}

\begin{document}
\begin{frame}{标题}
  正文内容。
\end{frame}
\end{document}
```

## 常用设置

在加载主题后设置：

| 命令 | 用途 |
| --- | --- |
| `\CNSetFrameLogo{assets/shu-logo.png}` | 标题右侧显示标志 |
| `\CNSetFrameLogos{assets/shu-emblem.png,assets/shu-logo.png}` | 并排显示多个标志 |
| `\CNClearFrameLogo` | 清除标志 |
| `\CNHideFrameNumbers` | 隐藏页码 |
| `\CNHideSubnavigation` | 隐藏二级导航 |
| `\CNMinimalNavigation` | 隐藏原生导航工具栏 |
| `\CNSetMargin{.075\paperwidth}` | 设置内容边距 |
| `\CNTopAligned` / `\CNAdaptiveFrames` | 固定顶部对齐 / 恢复自适应 |
| `\CNRegularFrameTitles` / `\CNBoldFrameTitles` | 设置标题字重 |

单页可用 `[cnnologo]` 隐藏标志。修改首选中文字体时，在加载主题前设置 `\def\CJKPreferredFont{Source Han Sans SC}`。

可选色框：

```latex
\begin{CNWarningBox}{注意}
  适用条件或限制。
\end{CNWarningBox}

\begin{CNSuccessBox}{结论}
  主要结果。
\end{CNSuccessBox}
```

`\CNModernBlocks` 可将原生 `alertblock`、`exampleblock` 切换为上述样式；`\CNFlatBlocks` 恢复默认样式。

`main.tex` 提供完整用例。

## 来源与许可

- 上游：[Beamer](https://github.com/josephwright/beamer)，[Szeged](https://github.com/josephwright/beamer/blob/main/base/themes/theme/beamerthemeSzeged.sty)（Till Tantau）、[dolphin](https://github.com/josephwright/beamer/blob/main/base/themes/color/beamercolorthemedolphin.sty)（Manuel Carro）。
- SzegedCN 源码：LPPL 1.3c，见 [LICENSE](LICENSE)。
- `assets/` 内上海大学标志来自学校官方，版权属于原权利人（上海大学）；标志不适用源码许可证。

## 其他
生成式人工智能使用披露：使用ChatGPT6.2，完成了关于标志对齐放置、字体网格对齐优化的具体实现；幻灯片制作Prompt和配套亦为其在人类指引下完成。
