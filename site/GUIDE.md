# Introduction page maintenance / 介绍页维护

[English README](../README.md) · [中文 README](../README.zh-CN.md)

## Two destinations / 两个入口

- Introduction / 介绍页: https://songhaifan.github.io/frankie-brain/
- App / 应用: https://brain-training-game.vercel.app
- The introduction is a standalone static site. It never builds the app or reads environment files. / 介绍页独立构建，不构建应用，也不读取环境变量文件。
- English is the default; `zh/` is the Chinese version. / 英文默认，中文位于 `zh/`。

## Files to update / 更新哪些文件

| Source / 来源 | What it shows / 内容 |
| --- | --- |
| `docs/readme/assets/grid.png` | The actual 5 by 5 Schulte training grid and original Brain app icon. |
| `site/assets/modules.png` | Choose Schulte Grid or Quick Math. |
| `site/assets/settings.png` | Configure a Schulte session before starting. |
| `site/assets/demo.gif` | Recorded module-to-session sequence. |

- `../README.md` and `../README.zh-CN.md`: product introduction, features, setup, limitations and developer commands. Update both languages together. / 同步维护双语介绍、功能、运行步骤与限制。
- `project.json`: app URL, repository, category, colors, three user steps and the ordered media list. / 应用链接、仓库、分类、颜色、使用步骤与有序素材列表。
- `style.css`: this app's visual treatment within the shared layout. / 统一结构下的项目视觉风格。
- `build.py`: portable standard-library renderer. / 可独立使用的 Python 标准库构建器。

## Replacing screenshots and GIFs / 替换截图和动图

1. Run the current app and capture real, settled UI. Use synthetic or guest data; hide credentials and private content. For GIFs, record a real interaction from start to finish, rather than animating a static screenshot. / 运行当前版本，使用访客或示例数据采集稳定画面；GIF 应录制真实操作，不把静态图伪装成操作录像。
2. Replace the corresponding source file above when its screen changes. These banner assets are shared with the README; replacing them may update both the banner and this page. Keep `docs/readme/source-version.json` and banner provenance accurate. / 界面变化后替换对应文件；共享素材会同时影响 banner，需同步更新来源记录。
3. For a new screen or GIF, add it under `site/assets/` and add an entry to `project.json` → `media` with `src`, bilingual `caption`, and optionally `captured_on` / `source_revision`. The first item is the hero; the full list is the gallery. Use a GIF's first frame as an informative resting frame, keep files small, and provide a still alternative. / 新素材放到 `site/assets/`，登记双语说明、采集时间和版本；第一项为主图，其余进入画廊。GIF 应有可读首帧并保留静态替代图。
4. If app behavior changes, update both READMEs and both `steps` arrays. Native screenshots and shared family artwork must be labelled honestly. / 行为变化时同步更新双语 README 和使用步骤；区分原生截图与系列共享素材。
5. Build and inspect desktop and mobile, in both languages. Check the app link and every image. / 构建后检查桌面、手机和两种语言，验证链接与所有图片。

```sh
python3 site/build.py
python3 -m http.server 8080 --directory _site --bind 127.0.0.1
```

Open http://127.0.0.1:8080/ and http://127.0.0.1:8080/zh/.

## Publishing / 发布

Push the reviewed page changes to `main`. `.github/workflows/pages.yml` publishes only `_site/` to GitHub Pages. App deployment remains separate on Vercel for browser apps; API services and native/local apps retain their own runtime. Never include `.env` files or unrelated work in a page commit. / 推送审核后的页面改动到 `main`，工作流只发布 `_site/`；应用与 API 的部署分别管理，勿提交环境变量文件或其他未完成代码。

If the branch or repository owner changes, update `project.json`, the workflow branch and README introduction links. / 分支或仓库所有者变化时，同步修改配置、工作流与介绍页链接。

## App signature / 应用签名

The app signature uses `public/frankie-signature.svg`, copied from the approved `docs/readme/assets/frankie.svg`. It links to this introduction page. / 应用签名使用已确认的系列 SVG，并链接到介绍页。

## App-specific source and historical captures / 应用源码与既有截图

The original renderer uses `site/content.json` for its bilingual build; the final editorial companion is composed by `redesign.py`. Read the current editorial section below before changing visible content. Historical captures and earlier demo source remain available for provenance, not as a second version of the App. / 原构建器保留双语内容来源，最终知识型介绍由 `redesign.py` 生成；修改可见内容前请阅读下方当前说明。既有截图与旧演示源码保留作来源记录，不在介绍页重复制作应用。

| Changed app area / 应用变化 | Update / 对应更新 |
| --- | --- |
| `src/index.css`, `src/components/ui/Typography.tsx`, `Button.tsx` | Match colors, typography and 4px button radius in `site/style.css`. The current tokens are Klein blue `#002FA7`, surface `#F4F4F4`, border `#E0E0E0`. / 同步真实设计语言。 |
| `src/components/games/schulte/schulteCore.ts`, `SchulteBoard.tsx`, `src/components/games/SchulteGame.tsx` | Update the sequence/variant explanations in `content.json` and lightweight `demo.js` if the actual rules change. The demo is deliberately unsaved and has no session timer. / 规则变更时更新概念说明及不保存成绩的介绍演示。 |
| `src/components/games/MathGame.tsx` | Update the 60-second duration, difficulty descriptions and missing-operand examples in `content.json`. / 同步时长、难度与缺项题示例。 |
| `src/components/SchulteReplay.tsx`, `SchulteStats.tsx`, `MathStats.tsx` | Update replay speeds, analytics descriptions and the replay screenshot. / 同步回放速度与分析功能说明。 |
| `src/components/BrainTrainer.tsx` storage | Update the browser/origin storage explanation if persistence or sync changes. / 存储或同步机制变化时更新说明。 |

New captures from the real deployed UI on 2026-11-06:

- `site/assets/schulte-current.png`: Schulte → Settings → Default. / 舒尔特默认设置。
- `site/assets/grid-current.png`: Schulte → Advanced → 3 → close Advanced → Start → wait for countdown. Hero uses this image. / 3×3 真实练习，亦用作主图。
- `site/assets/math-current.png`: Quick Math → Medium → Start (60s), before entering an answer. / 中等心算开始画面。
- `site/assets/replay-current.png`: finish the 3×3 round → Replay. This is a walkthrough, not a benchmark. / 完成方格后打开回放，用时不作为性能参考。

These four files are copied explicitly by `build.py`; changing `project.json` alone does not change the new narrative/gallery. `modules.png` and `demo.gif` remain existing authentic app captures. If replacing media or adding a feature story, update `build.py`, bilingual captions and this table together. Never capture private history. / 新页面主图与画廊由构建器明确配置，替换时同步双语说明和此表。

`site/AUDIT.md` records the source paths and concept reference. Recheck references when changing a claim; the page describes practice tasks, not measured IQ or health benefits. / 源码及参考资料记录于审计文件，勿把练习成绩写成智商或健康效果。


## Signature wordmark

Use the approved `docs/readme/assets/frankie.svg` for the intro header, copied to `media/signature.svg`. Keep the product name separate; do not replace Frankie with a typed font. Guitar tints the SVG via a CSS mask to match the instrument palette. The app uses the identical approved `public/frankie-signature.svg`. Refresh screenshots if the visible app header changes.

## Editorial companion (2026-12-02, current direction)

The introduction now adds the knowledge behind the App. It opens with exactly one immersive real App capture and the App link; the remaining chapters explain rule construction, score interpretation, event reconstruction and browser-origin persistence. The user explicitly superseded the practice-led draft: no playable grids, arithmetic inputs, screenshot galleries or recording chapters remain in the narrative.

`RESEARCH.md` is the claim ledger, with exact app-source references and primary external citations. `DESIGN.md` describes the independent reading design. `redesign.py` composes both languages after the original build, preserving metadata, approved branding and family links. `landing.css` owns the reading layout and light/dark tokens; `landing.js` only opens disclosures for deep links. CSS/JS URLs use content hashes.

Preserved anchors: `#screens` is the opening App visual; `#games` and `#demo` lead to the task-rules essay; `#use` discusses what a score means; `#start` opens source/local-running details. Existing screenshots and `demo.gif` remain unchanged in `site/assets/` for provenance, but only `grid-current.png` appears in the page body. Do not restore the old UI toys when updating the original renderer or `demo.js`.

When app algorithms or persistence change, audit `RESEARCH.md`, the bilingual text in `redesign.py` and the direct source links together. Distinguish confirmed implementation from interpretation; do not invent author motives, Schulte origin history, timing guarantees or cognitive/health outcomes. Test both language routes, reading links, `#start`, one main image, zero practice controls, focus, contrast and responsive overflow at desktop/390px/320px. No application or native iOS files are modified.


## One canonical Brain product site (current)

Web and iOS now share this EN/ZH introduction at
https://songhaifan.github.io/frankie-brain/. There is no separate iOS Pages
publication or redirect. The visible brand is Brain; Web/iOS navigation denotes
variants. `#ios` explains native active-interval timing, `#ios-replay` explains
recorded layouts and touch boundaries, and `#ios-start` opens native source/Xcode
instructions inside the shared source disclosure. Link native source to GitHub,
never the retired native Pages host. Browser and native data remain separate.

The build is self-contained: native findings and pinned source links live in
`redesign.py` and `RESEARCH.md`; never read a sibling checkout during CI. Keep
exactly one real opening capture and no duplicated native App UI. Audit Swift
source links when native implementation changes. Preserve lifecycle/termination,
atomic-write/failure and browser-origin boundaries; do not promise App Store
distribution, sync or recovery. Validate both languages at 1440/390/320 with dark
and reduced-motion preferences, Web/iOS links and all three native anchors before
publishing a site-only commit through the existing Pages workflow.
