# Rampo Spines

[中文](README.zh.md)

**https://croissantkeeper.github.io/rampo-spines/**

> The waking world is a dream. The dream at night is true.
>
> <span lang="ja">うつし世はゆめ　よるの夢こそまこと</span> — Edogawa Rampo

The Edogawa Rampo Prize is the door through which many Japanese mystery writers came in: Kyōtarō Nishimura, Keigo Higashino, Natsuo Kirino, Jun Ikeido. This site puts all 81 winners since 1955 on one shelf, in English and Chinese.

![The front page: a row of spines under a map of Japan](docs/home-en.png)

## What you can do

- **Pull out a spine.** Older books are darker, a gap is a year with no winner, and each notch is a time the author was shortlisted and lost.
- **Look by map.** Find books by where they are set, or by where their authors come from. Invented places are marked as invented.
- **Read a page.** Each one follows the same order: the case, the author’s way to the prize, changes of title, Japan in that year, screen versions, places, the author, the people before and after, and the books that lost.

No page gives away a solution. For the Japanese texts, the site links to the publishers and to the prize’s official pages.

| By map | A book |
|---|---|
| ![Counts of books by prefecture](docs/map-en.png) | ![The page for Roots of Withered Grass](docs/book-en.png) |

## Where it comes from

Winners, shortlists and judges come from the [Mystery Writers of Japan](http://www.mystery.or.jp/prize/), who run the prize. Lives, screen versions and events of the year rest mostly on Japanese Wikipedia, and the story outlines on publishers’ descriptions. Every page lists its sources. Titles marked “our translation” are ours. For ten books the setting has not been found yet; a slash marks the gap. Corrections are welcome as issues.

This is a reader’s site. It is not connected with the Mystery Writers of Japan or Kodansha.

## Building it

One HTML file, no framework. You need Python, `fonttools`, and the Noto Serif SC variable font.

```sh
python data/src/make.py          # text files -> data/*.json
python build.py [path/to/font]   # data + src/index.html -> dist/index.html
```

| Path | What it holds |
|---|---|
| `data/awards.json`, `data/editions.json` | Winners, shortlists, judges, entries |
| `data/src/` | The writing for 70 of the book pages, and the script that turns it into JSON |
| `data/<id>.json` | One file per book page. Eleven are written by hand (3, 11, 15, 31-2, 39, 41, 44-2, 47, 51, 60, 68); the rest are generated |
| `src/index.html` | The page itself |
| `dist/index.html` | The built site. Commit it: pushing to `main` publishes `dist/` |

The coastline is from Natural Earth (public domain). The embedded font is a subset of Noto Serif SC, under the SIL Open Font License 1.1.
