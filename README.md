# 公开思考空间

这是一个以 **Obsidian + Enveloppe 插件** 为多终端写作入口、以本仓库 `content/` 为唯一线上内容源、由 **GitHub Actions** 自动校验并用 **Quartz 5** 构建、最终发布到 **GitHub Pages** 的项目。

```text
任意终端的 Obsidian（Enveloppe 插件）
  → 直接提交到 GitHub 仓库的 content/
  → GitHub Actions（配置校验、单元测试、安全扫描、Quartz 5 构建）
  → GitHub Pages
```

站点地址：<https://zxqcs.github.io/personal-site/>

本项目不再依赖本地 `PublicVault`，也不再使用本地同步、发布与回滚脚本。`content/` 下的文章即线上内容的唯一来源，日常只需在任意终端的 Obsidian 中维护通过 Enveloppe 发布的笔记。

本项目构建固定使用 Node.js 24。Node.js 25 在 Quartz 构建中可能出现异常内存增长，因此本地构建与 GitHub Actions 统一使用 Node 24。

日常发布、下架与多终端配置见 [PUBLISHING.md](PUBLISHING.md)；架构与安全边界见 [ARCHITECTURE.md](ARCHITECTURE.md) 和 [SECURITY.md](SECURITY.md)。

Quartz 上游：<https://github.com/jackyzha0/quartz/tree/v5>
