# App UI Design

为对 UI/UX 有追求、希望自己的 App 或小程序拥有高级审美与细腻体验的人打造。结合产品定位、使用场景与优秀设计参考，探索有差异的视觉方向，统一配色、字体、图片、组件、材质与动效，完成从低保真布局到高保真设计和可交互 HTML Demo 的完整流程，并整理开发交接资料。按目标平台应用相应规范，可按需继续交接 SwiftUI、Android 或小程序实现。0.9.0 包含 Apple 原生流体交互规格、视觉研究与主题推导、原生交接分支和动作帧验收参考。

当前版本：**0.9.0**。默认按用户指定的目标市场、语言和平台设计。公开仓库为 [leonliu-oss/appuidesign](https://github.com/leonliu-oss/appuidesign)，Skill 标识为 `appuidesign`。

Codex 快速安装：`npx skills add leonliu-oss/appuidesign --skill appuidesign -g -a codex`。其他软件按下方命令选择目标。WorkBuddy 用户可按下方说明从最新源码生成 ZIP 后导入。安装入口适配不代表已在各软件中完成全流程实测，见 [验证记录](docs/compatibility-validation.md)。

## 页面案例

以下为用户提供的 Packwise 与 NourishSet 案例索引。完整截图属于二进制素材；SkillHub 发布包会自动排除这些素材，避免被平台跳过。

### Packwise · 旅行打包清单

行程首页展示目的地封面、打包进度与继续打包入口；物品页支持搜索、分类查看，以及管理已有或可借用的旅行用品。

| 页面 | 内容 |
| --- | --- |
| 行程首页 | 西雅图目的地封面、打包进度与继续打包入口 |
| 我的物品 | 搜索、分类查看，以及管理已有或可借用的旅行用品 |

### NourishSet · 饮食规划

计划页集中展示购物预算、备餐时间、每日餐单与营养目标；购物页按食材类别展示待购物品、数量和预估价格。

| 页面 | 内容 |
| --- | --- |
| 饮食计划 | 购物预算、备餐时间、每日餐单与营养目标 |
| 购物清单 | 按食材类别展示待购物品、数量与预估价格 |

案例用于展示界面设计，示例金额、行程和食材不代表真实用户数据，也不表示正式服务已接入。完整源码包的 `assets/examples/manifest.json` 保存文件来源与 SHA-256 记录；SkillHub 包不包含案例素材及清单。

## 工作流程

1. 理解产品，列出主要页面和每页任务。
2. 规划页面上、中、下内容、信息层级、图片位置、首屏密度与手势边界。
3. 制作覆盖全部主要页面的灰阶低保真，等待布局确认。
4. 研究目标平台竞品，推导三种有依据的视觉主题、配色、材质与动效方案，等待方向选择。
5. 使用 Image Gen，按已确认布局逐页生成整屏效果图，迭代并确认整套设计。
6. 固化 Apple 原生流体交互规格：即时反馈、跟手、可打断弹簧、速度交接、惯性、橡皮筋边界和 reduced 设置。
7. 从确认图提炼设计规范，开发 HTML/CSS/JS 可交互 Demo。
8. 对照效果图、动作帧和真实交互检查视觉、流程与运动行为，整理开发交接包。

原型完成后，如果用户明确要求原生 iOS，再按需执行：先用 `stitch-swiftui-components` 将确认后的移动 HTML 转成 SwiftUI 结构，再用 `swiftui-expert-skill` 做状态、布局、可访问性、性能、API 和视觉还原审查。这个分支不参与前面的原型设计决策。

默认有三个确认点：低保真布局、视觉方案、高保真效果图。用户可以明确调整流程。已确认阶段和选择记录在项目的 `design/decisions.md`，避免重复确认。

## 安装

### 通用命令：Codex、Claude Code、Cursor 等

需要 Node.js、npm、Git 和可访问 GitHub 的环境。使用 [Skills CLI](https://github.com/vercel-labs/skills) 明确指定目标 Agent；`-g` 表示用户级安装，省略则安装到当前项目。CLI 负责按宿主选择目录，不必手动维护多份路径。

```bash
# Codex
npx skills add leonliu-oss/appuidesign --skill appuidesign -g -a codex

# Claude Code
npx skills add leonliu-oss/appuidesign --skill appuidesign -g -a claude-code

# 只安装到指定软件，可单独选择其中一个
npx skills add leonliu-oss/appuidesign --skill appuidesign -g -a codex -a claude-code
```

需要非交互安装时，在命令末尾添加 `-y`；首次运行 npx 也可能询问是否下载 Skills CLI。建议保留 `-a`：不指定时，CLI 可能根据交互环境或 Agent 检测自动选择多个目标，其中部分目标不支持全局安装，产生与 appuidesign 无关的警告。

Cursor、Gemini CLI、CodeBuddy 等以 CLI 当前支持列表为准。CodeBuddy 和 WorkBuddy 是不同安装目标，不用 `-a codebuddy` 代替 WorkBuddy 导入。

安装后开启新会话，确认可发现 `appuidesign`，并能读取 `references/agent-compatibility.md` 和 `assets/style-explorer.html`。旧版本若通过 Git 克隆安装，先检查旧的 `iphone-ui` 目录，选择保留原方式或备份后迁移，避免两份同名技能同时加载。

### WorkBuddy：上传 ZIP

1. 获取本仓库最新源码，在仓库根目录运行 `python3 scripts/package_skill.py`，使用生成的 `dist/appuidesign-0.9.0-workbuddy.zip`；`dist/SHA256SUMS` 可用于核对文件完整性。
2. 打开 **专家·技能·连接器 → 技能 → 添加技能 → 上传技能**，选择 ZIP 导入。
3. 在已安装列表确认技能启用，开启新会话，要求使用 `appuidesign` 并读取宿主适配说明。

入口依据 [WorkBuddy 官方文档](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)。当前 ZIP 尚需在实际 WorkBuddy 中验证导入与运行，不宣称已上架市场。Claude Code 的本地技能安装与 Claude 网页端上传也不属于同一个入口。

### 手动安装：完整目录

需要 Git 和支持本地 Skills 的 Agent。完整克隆仓库，以保留脚本、模板和参考文件。以下为原有 Codex 安装方式；自定义安装根目录或其他宿主请使用其实际扫描目录：

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
git clone https://github.com/leonliu-oss/appuidesign.git \
  "${CODEX_HOME:-$HOME/.codex}/skills/appuidesign"
```

Claude Code 用户级目录为 `~/.claude/skills/appuidesign`。其他宿主按官方约定放置整个 `appuidesign` 目录，不只复制 `SKILL.md`。

本仓库公开，下载与克隆无需申请仓库权限。若目标目录已经存在，先检查并备份已有修改，不要直接覆盖或删除。安装后确认 `SKILL.md`、`agents`、`references`、`scripts` 和 `assets` 均存在；在新对话中调用技能。

### 更新、卸载与打包

通过 Skills CLI 安装的版本，使用其命令管理：

```bash
npx skills update appuidesign -g
npx skills remove appuidesign -g
```

手动 Git 安装先检查 `git status`，工作区干净时使用 `git pull --ff-only`。ZIP 安装下载新版本后在宿主管理界面更新；若不支持原位更新，先保留项目成果，再卸载旧技能并导入新版。不要混用不同安装方式更新同一份技能。

在完整仓库根目录打包（Python 3.10+，仅标准库）：

```bash
python3 scripts/package_skill.py
```

输出到 `dist/`：WorkBuddy 包的根目录直接包含 `SKILL.md`；另附包含 `appuidesign/` 顶层目录的便携包，供需要目录形式的导入器使用，以及 `SHA256SUMS`。两份包来自同一源码，包含脚本、参考资料和素材，不包含 Git 元数据、环境文件或本地构建目录。脚本不会上传或发布，默认拒绝覆盖同版本文件。

平台专用包使用 `python3 scripts/package_skill.py --skillhub` 或 `python3 scripts/package_skill.py --alipay`。这两种模式排除案例素材与二进制文件；支付宝模式另外检查每个文件不超过 512 KB、源码总量不超过 3 MB，并要求资源均为 UTF-8 文本。图标作为独立商品素材提供，不放入平台专用包。平台限制以各自上传页面的当前要求为准。

## 使用示例

在产品项目目录中向 Agent 发送以下通用请求。Codex 可用 `$appuidesign`，Claude Code 可用 `/appuidesign`（插件安装时以其实际命名空间为准）；WorkBuddy 在技能列表启用后用名称调用。

```text
使用 appuidesign 技能，为我的 iPhone App 设计原型。
产品描述：[填写目标用户、核心任务和已有需求，或提供文档路径]
先梳理主要页面，制作完整低保真供我确认，再选择视觉方案、生成整屏效果图。
效果图确认后开发可交互 Demo，并交付 SwiftUI 开发所需的设计与状态规格。
```

已有设计时，提供文件路径和已确认的版本。技能会沿用确认记录，局部修正不需要重走全部流程。

## 交付内容

- 可打开的 HTML 手机原型及独立素材。
- `design.md` 设计规范、设计变量、页面与状态规格。
- 已确认的整屏效果图及版本记录。
- 基准视口的截图与验证证据。
- SwiftUI 交接说明与 ZIP 包。

具体内容取决于已完成的阶段。默认交付浏览器原型，不自动创建 Xcode 工程，不承诺 HTML 自动转换为原生代码。不同 iPhone 尺寸、大字和原生键盘等适配要求写入交接文档，交由原生实现验证。

## 环境与工具

| 用途 | 条件 |
| --- | --- |
| 设计与文件生成 | 能加载完整 Skill 并读取和写入项目文件的 Agent |
| 整屏效果图 | 已配置、支持参考图输入并能保存结果的图像生成工具；有对应 Skill 时读取其说明 |
| 方案对比页 | Python 3.10+；仓库内附生成器与 HTML 模板 |
| 浏览器截图 | 宿主浏览器工具，或 Node.js 22+ 与本机 Chrome、Chromium 或 Edge |
| 视觉验收 | 能实际查看参考图与原型截图的模型或看图工具 |

安装本技能不会自动安装上述工具，也不会为其他 Agent 提供 Codex 的内置工具。生成器和截图脚本用法见 [工具说明](references/tools.md)，各阶段的能力要求见 [宿主适配](references/agent-compatibility.md)。生图不可用时可保留低保真、已选视觉方案和逐页提示词，停在效果图阶段；不用网页截图冒充生成效果图，也不默认跳过确认继续开发。

Apple 设计约束贯穿流程。已安装的 `ios-ui-ux-reviewer` 可提供规则参考，仓库也包含后备规则快照；版本敏感规则需要核对 Apple 当前官方文档。浏览器验证不等于真实 iOS 设备验证。

## 文件说明

- [SKILL.md](SKILL.md)：技能入口和阶段约束。
- [布局与高保真](references/layout-and-hifi.md)：布局、视觉选择和整屏生成要求。
- [Apple 原生感流体设计](references/apple-fluid-design.md)：高保真原型的动效、材质、排版和无障碍基线。
- [竞品研究与主题推导](references/visual-research-and-themes.md)：视觉研究、主题假设与三方向比较方法。
- [SwiftUI 原生交接](references/swiftui-native-handoff.md)：按需的 HTML → SwiftUI 两阶段转换与验收规则。
- [图片规划](references/imagery.md)：图片用途与素材约束。
- [iPhone 交互规则](references/iphone-patterns.md)：交互与状态设计。
- [验收说明](references/review.md)：视觉与流程检查。
- [SwiftUI 交接](references/swiftui-handoff.md)：交付包和原生适配要求。
- [来源记录](UPSTREAM.md)：上游来源与修改范围。

## 来源与许可

基于 `oil-oil/oil-ui` 0.18.1 的部分开源工具改编，非 Oil UI 官方版本。保留 MIT [LICENSE](LICENSE) 和来源记录，不自动同步上游。iPhone 专用流程及参考文件的改编范围见 [UPSTREAM.md](UPSTREAM.md)。
