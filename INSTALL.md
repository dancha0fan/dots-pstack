# dots-pstack 安装与接入指南（OpenAI Dots）

## 方式一：Space / Google Drive 挂载（推荐日常使用）

1. 将本仓库中的 `dots-pstack/` 文件夹上传到你的 ChatGPT Space / Library 或 Google Drive 私有目录。
2. 打开 Dots 的自定义指令（Custom Instructions），粘贴 `dots-pstack/INSTRUCTIONS.md` 的内容，并在末尾补一行你的实际入口位置（例如：`默认入口位置：Space 页面 dots-pstack/INDEX.md`）。
3. 新开一个 Dots 会话，发送 `pstack doctor`，确认云电脑、GitHub、Drive 与持久化位置连通情况。

## 方式二：Git 仓库直连

1. 如果你已授权 GitHub 连接器，可直接让 Dots 从本仓库读取 `dots-pstack/INDEX.md` 及对应 `references/`。
2. 个人私有扩展（如有）请参考 `examples/local-overrides.example.md` 放在你自己的私有 Space 或本地配置中，不要提交回开源主仓。

## 卸载或停用

清空 Dots 自定义指令中粘贴的 `INSTRUCTIONS.md` 段落即可立即停用，零后台常驻进程。
