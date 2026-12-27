# 江户川乱步奖

**https://croissantkeeper.github.io/edogawa-rampo-prize/**

江户川乱步奖从 1955 年到今天的全部获奖作，中英双语：故事、作者生平、舞台地图、影视化、同场落选的作品，和那一年的日本。

*Every winner of the Edogawa Rampo Prize since 1955, in Chinese and English: the case, the author, a map of where it is set, screen versions, the books that lost, and Japan in that year. No solutions are given away.*

本站是读者自己做的，与日本推理作家协会和讲谈社无关。获奖记录以[日本推理作家协会官网](http://www.mystery.or.jp/prize/)为准。

*An unofficial site by a reader, not connected with the Mystery Writers of Japan or Kodansha.*

## 文件

- `data/awards.json`：历届获奖与候选作，取自日本推理作家协会官网各回页面。
- `data/titles.tsv`：中英文书名与作者名。带 `*` 的有中文版，其余为暂译。
- `data/<编号>.json`：81 个作品页的内容与出处，文件名就是页面编号（同届第二部为 `-2`）。其中 3、11、15、31-2、39、41、44-2、47、51、60、68 直接改 json；其余由 `data/src/` 生成，改了 json 会被覆盖。
- `data/src/作品一.txt`、`作品二.txt`、`年.txt`、`人.txt`、`链接.json`：作品正文、那一年的大事、“前后的人”注记和出处。改完运行 `python data/src/make.py`，再运行 `python build.py`。
- `data/editions.json`：各回选考日、应征数、评委。
- 地点的 `k`：`book` 原作舞台，`fict` 虚构（位置仅示意），`tv` 影视外景等，`none` 没有固定位置。
- `data/japan.txt`：日本海岸线，含奄美到八重山诸岛，取自 Natural Earth（公有领域）。
- `src/index.html`：页面。运行 `python build.py` 生成 `dist/index.html`（需要 fonttools 和 Noto Serif SC 可变字体）。

写作约定：不剧透；时代背景若牵涉谜底，只在官方链接旁提醒，不写明。日文原文只链接官方页面，不转载。

字体：页面内嵌思源宋体（Noto Serif SC）的裁剪版，SIL Open Font License 1.1。

推送到 `main` 后，GitHub Actions 会把 `dist/` 发布到网页。`dist/index.html` 要在本机生成好再提交。
