<h1 align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/brand/icon-dark.svg"><img src=".github/brand/icon-light.svg" width="56" height="56" alt=""></picture><br>Frankie Brain</h1>

<p align="center"><b>Short Schulte-grid and arithmetic sessions for practicing attention, speed and accuracy.</b></p>

<p align="center">用舒尔特方格与快速算术练习，训练注意力、速度和准确度。</p>

<p align="center"><a href="https://brain-training-game.vercel.app">Open app / 打开应用</a> · <a href="docs/guide.md">Guide / 指南</a> · <a href="https://github.com/SonghaiFan/frankie-brain/issues">Issues</a></p>

<p align="center"><img src="docs/readme/assets/current-mobile.png" width="320" alt="Frankie Brain — actual application interface"></p>

## Quick Start / 本地运行

Requires Node.js and npm. No model API key is needed to run either training module locally (`.env.example` only holds optional template placeholders).

需要 Node.js 与 npm。本地运行两个训练模块无需任何模型 API key（`.env.example` 仅保留可选模板占位项）。

```sh
git clone https://github.com/SonghaiFan/frankie-brain.git
cd frankie-brain
npm ci
npm run dev
```

Open `http://localhost:3000` (or the URL printed by Vite). All results and custom presets are stored in browser local storage.

打开 `http://localhost:3000`（或 Vite 输出的地址）。训练记录与自定义预设保存在当前浏览器的本地存储中。

## Practice and replay / 练习与回放

In a Schulte round, find the next target on a shuffled grid. Changing the grid size or sequence changes the task you are timing. Quick Math builds division questions by multiplying a divisor and an integer quotient before hiding one part.

舒尔特方格记录完成指定序列所用的时间，速算记录正确题数。Brain · iOS 在切到后台时暂停计时，并记录点击前的棋盘，让回放能还原当时看到的格子。

[Brain · iOS build guide / 原生版运行指南](https://github.com/SonghaiFan/frankie-brain-ios#readme)

## Architecture & Structure / 技术栈与目录结构

Built with React, TypeScript, Vite, Tailwind CSS, Motion, Visx charts, `use-sound`, and `canvas-confetti`.

采用 React、TypeScript、Vite、Tailwind CSS、Motion、Visx 图表、`use-sound` 与 `canvas-confetti` 构建。

- `src/components/games/` — `SchulteGame.tsx`, `MathGame.tsx`, and Schulte board/menu/core logic under `schulte/`.<br>`src/components/games/` — 舒尔特方格（`SchulteGame.tsx`）、快速算术（`MathGame.tsx`）以及 `schulte/` 核心与棋盘组件。
- `src/components/charts/` — Visx-based `HistoryStepChart`, `NumberBarChart`, and `ReactionBoxPlotChart`.<br>`src/components/charts/` — 基于 Visx 的历史步进图、数字柱状图与反应时间箱线图。
- `src/components/` — `BrainTrainer`, `GameShell`, `ResultScreen`, `SchulteReplay`, `HistorySection`, stats views, and UI primitives (`ui/`).<br>`src/components/` — 训练容器、结果页、舒尔特回放、历史统计与基础 UI 组件（`ui/`）。
- `src/utils/` & `src/types.ts` — Schulte preset configuration (`schulteConfig.ts`) and shared TypeScript types.<br>`src/utils/` 与 `src/types.ts` — 舒尔特预设配置与共享类型定义。
- `docs/` & `site/` — [Project guide](docs/guide.md), README assets, and the standalone GitHub Pages generator.<br>`docs/` 与 `site/` — [项目指南](docs/guide.md)、README 素材以及独立的 GitHub Pages 生成脚本。

## Development & Testing / 开发与测试

| Command / 命令 | Script / 实际脚本 | Description / 说明 |
| --- | --- | --- |
| `npm run dev` | `vite --port=3000 --host=0.0.0.0` | Start Vite dev server on port 3000 / 在 3000 端口启动开发服务器 |
| `npm run lint` | `tsc --noEmit` | Run TypeScript type checking / 执行 TypeScript 类型检查 |
| `npm run build` | `vite build` | Build the production bundle into `dist/` / 构建生产包到 `dist/` |
| `npm run preview` | `vite preview` | Preview the production build locally / 本地预览生产构建结果 |
| `npm run clean` | `rm -rf dist` | Remove the `dist/` build output / 清理 `dist/` 构建产物 |

## Contributing / 参与贡献

1. Fork this repository and create a branch from `main`.<br>Fork 本仓库并从 `main` 创建开发分支。
2. Run `npm run lint` and `npm run build` to verify TypeScript types and the production bundle.<br>提交前运行 `npm run lint` 与 `npm run build`，确保类型检查和构建通过。
3. Open a pull request explaining the change and how it was verified.<br>发起 Pull Request，说明改动内容与验证方式。

## License / 许可证

Original code is licensed under the [MIT License](LICENSE). Third-party assets retain their own licenses; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

原创代码采用 [MIT 许可证](LICENSE)。第三方素材保留各自许可，详见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

---

<!-- series-footer:start -->

<p align="center">
<a href="https://github.com/SonghaiFan/frankie-dictionary"><picture data-monochrome="frankie-dictionary"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-dictionary-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-dictionary.png" width="32" height="32" alt="Blue Dictionary" title="Blue Dictionary" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-mbti"><picture data-monochrome="frankie-mbti"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-mbti-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-mbti.png" width="32" height="32" alt="Frankie MBTI" title="Frankie MBTI" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-cards"><picture data-monochrome="frankie-cards"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-cards-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-cards.png" width="32" height="32" alt="Frankie Cards" title="Frankie Cards" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-onitama"><picture data-monochrome="frankie-onitama"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-onitama-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-onitama.png" width="32" height="32" alt="Frankie Onitama" title="Frankie Onitama" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-tarot"><picture data-monochrome="frankie-tarot"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-tarot-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-tarot.png" width="32" height="32" alt="Frankie Tarot" title="Frankie Tarot" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-owspace-api"><picture data-monochrome="frankie-owspace-api"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-owspace-api-badge-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-owspace-api-badge.png" width="32" height="32" alt="OWSPACE Archive" title="OWSPACE Archive · API" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-poker"><picture data-monochrome="frankie-poker"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-poker-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-poker.png" width="32" height="32" alt="Frankie Poker" title="Frankie Poker" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-werewolf"><picture data-monochrome="frankie-werewolf"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-werewolf-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-werewolf.png" width="32" height="32" alt="Werewolf Local" title="Werewolf Local" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-guitar"><picture data-monochrome="frankie-guitar"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-guitar-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-guitar.png" width="32" height="32" alt="Frankie Guitar" title="Frankie Guitar" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-generative-art"><picture data-monochrome="frankie-generative-art"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-generative-art-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-generative-art.png" width="32" height="32" alt="Frankie Generative Art Gallery" title="Frankie Generative Art Gallery" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-brain"><picture data-monochrome="frankie-brain"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-brain-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-brain.png" width="32" height="32" alt="Frankie Brain" title="Frankie Brain" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-list"><picture data-monochrome="frankie-list"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-list-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-list.png" width="32" height="32" alt="Frank’s Life List" title="Frank’s Life List" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-stocks"><picture data-monochrome="frankie-stocks"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-stocks-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-stocks.png" width="32" height="32" alt="Frankie Stocks" title="Frankie Stocks" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-tarot-api"><picture data-monochrome="frankie-tarot-api"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-tarot-api-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-tarot-api.png" width="32" height="32" alt="Frankie Tarot API" title="Frankie Tarot · API" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-goal"><picture data-monochrome="frankie-goal"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-goal-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-goal.png" width="32" height="32" alt="Frankie Goal" title="Frankie Goal" /></picture></a>
</p>

<p align="center"><sub>Frankie series · Made by <a href="https://github.com/SonghaiFan">Songhai Fan</a></sub></p>

<!-- series-footer:end -->

<p align="right"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/brand/signature-dark.svg"><img src=".github/brand/signature-light.svg" width="90" alt="Frankie"></picture></p>
