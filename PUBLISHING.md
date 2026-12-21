# 发布指南

## 写作与发布的关系

现在采用多终端直发架构：在任意终端的 Obsidian 中写笔记，通过 **Enveloppe** 插件把带 `publish: true` 的笔记直接提交到 GitHub 仓库 `personal-site` 的 `content/` 目录。GitHub Actions 会自动完成配置校验、单元测试、安全扫描、Quartz 5 构建并部署到 GitHub Pages。

```text
Obsidian（Enveloppe）→ GitHub content/ → GitHub Actions → GitHub Pages
```

本仓库的 `content/` 是唯一线上内容源，不再从本地 `PublicVault` 复制，也不需要运行本地发布、发布前检查或回滚脚本。Private Vault 不属于这条链路，不要把 Private Vault 或其文件放入用于发布的 Obsidian 仓库。

自动安全扫描只能拦截常见秘密模式、敏感文件名和符号链接，不能识别图片、PDF 或普通文字中的所有隐私信息。发布前仍需亲自检查内容是否适合公开。

## 新终端配置要点

1. 安装 Obsidian 与 Enveloppe 插件。把仅用于公开内容的 Obsidian 仓库同步到新终端；不要同步 Private Vault。
2. 在 Enveloppe 中配置 GitHub 仓库：
   - 仓库：`zxqcs/personal-site`
   - 分支：`main`
   - 仓库内目标目录：`content`
   - 发布条件：笔记 frontmatter 中带 `publish: true` 才上传
   - 如插件支持，启用“远程删除同步”，以便在本地取消发布或删除笔记时清理 `content/` 中对应文件
3. 生成仅授权 `zxqcs/personal-site` 仓库 `Contents: Read and write` 权限的 GitHub Fine-grained PAT。Token 只保存在本机 Obsidian/Enveloppe 配置或系统凭据存储中，**不要**把含 Token 的配置、`.obsidian/`、`.env` 或任何凭据提交到公开仓库。
4. 在新终端首次同步后，确认只新增/修改了预期笔记，没有带上本机配置、Private Vault 文件或符号链接。

公共仓库的 GitHub Pages 与 Actions 无需在新终端重复设置。

## 日常发布

1. 在 Obsidian 中写笔记，检查标题、链接、图片和任何可能涉及隐私的内容。
2. 在笔记 frontmatter 中加入：

   ```yaml
   publish: true
   ```

3. 通过 Enveloppe 上传。插件会把符合条件的笔记写入仓库的 `content/` 并提交到 `main`。
4. 打开 [GitHub Actions](https://github.com/zxqcs/personal-site/actions)，确认最新一次构建和部署成功，再访问 [网站首页](https://zxqcs.github.io/personal-site/) 检查新文章、搜索、WikiLink、RSS（`index.xml`）、站点地图（`sitemap.xml`）及不存在页面的 404 响应。GitHub Pages 更新可能有短暂缓存延迟。

如果 Actions 失败，先看对应步骤日志：常见原因是配置校验失败、单元测试失败、内容触发了安全扫描，或 Quartz 构建失败。不要在未解决原因的情况下绕过安全检查。

## 下架文章

有两种方式：

- **保留原稿但下架**：把该笔记 frontmatter 中的 `publish` 改为 `false`，等待 Enveloppe 同步删除 `content/` 中的对应文件并提交。
- **删除原稿**：直接在 Obsidian 中删除笔记，等待 Enveloppe 同步删除 `content/` 中的对应文件并提交。

确认清理提交已推送到 `main`，并检查 Actions 成功重新部署。若远端 `content/` 仍有残留文件，可在 Obsidian/Enveloppe 中重新同步，或在 GitHub 上确认后删除对应文件并提交；不要留下已下架但仍会生成页面的文件。

若怀疑已经公开了敏感信息，先撤销或轮换凭据，并视为已泄露。仅下架文章或回滚网站不能清除 Git 历史、fork、缓存或日志；涉及历史清理前应按 [SECURITY.md](SECURITY.md) 先做安全评估。

## 保护 `index.md`

`content/index.md` 是网站首页与主要导航入口。请始终保留它并保持 `publish: true`，不要误删、改名或改成 `publish: false`，也不要在同步时让其他同名笔记覆盖它。修改首页导航后同样需要检查 Actions 与线上页面。

## 本地检查（可选）

日常发布由 GitHub Actions 自动执行以下检查；如需在本地复现，可在仓库根目录运行：

```bash
python3 scripts/validate_config.py
python3 -m unittest discover -s tests -v
python3 scripts/security_scan.py content
```

如需本地构建 Quartz，请先确认 `node --version` 为 `v24.x`（Node.js 24），然后运行：

```bash
npm ci
npx quartz plugin install
node quartz/bootstrap-cli.mjs build
python3 scripts/security_scan.py public
```

本地构建只用于预览或排查问题，不再需要提交 `public/`，也不需要用本地脚本推送发布。

## 回滚已发布内容

Git 历史就是发布历史。如需回滚某次内容变更，可在 GitHub 上对相应提交使用 Revert，或本地执行 `git revert <提交ID>` 后按流程提交并推送，由 GitHub Actions 重新部署。不要用强制推送改写公开历史。
