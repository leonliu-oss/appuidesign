# 按需：HTML 原型到 SwiftUI 原生交接

这是一条在 HTML/iPhone 原型完成并确认后才触发的可选工作流。它不改变低保真、视觉方案、Image Gen 或 HTML Demo 的设计流程，也不要求每次做原型都提前考虑 SwiftUI 实现。

## 触发条件与输入

只有用户明确要求“转成 SwiftUI”“做成原生 iOS”“生成 Xcode 工程”或类似目标时，才调用这条分支。先确认以下输入已经存在：

- 已确认的 HTML 手机原型，而不是桌面布局或单张效果图。
- 已确认的整屏高保真图、`design.md` 或 `design/decisions.md`，以及页面和状态清单。
- 原型中使用的图片、图标、颜色、字体、间距、圆角、材质和主要交互证据。
- 若需要真实构建，确认 Xcode 15+、Swift 5.9+ 和目标 iOS 版本可用。

如果用户只要求继续做原型，不读取或调用这条原生交接流程，也不创建 SwiftUI 文件。

## 两个 Skill 的职责顺序

### 1. `stitch-swiftui-components`：先转换结构

先读取并调用 `stitch-swiftui-components`。它负责把移动 HTML、URL 或 Stitch Mobile screen 转成 SwiftUI 的基础结构：

- 先验证来源是窄屏、纵向、触控优先的移动布局；桌面布局需要先重新设计。
- 将 HTML/CSS 的 `flex`、`grid`、滚动、固定底栏、overlay 和表单映射到 `VStack`、`HStack`、`ZStack`、`LazyVGrid`、`ScrollView`、`TabView`、`NavigationStack`、`Sheet` 和 SwiftUI 输入控件。
- 把真实 CSS 令牌提炼到 `ThemeTokens`、语义 `Color` 和 light/dark Color Set；找不到令牌时说明推断来源，不凭空换色。
- 按页面和可复用组件拆分 `.swift` 文件，保留 `Models/MockData.swift`、Preview 数据和 `Assets.xcassets` 结构。
- 只把 HTML 作为结构与视觉参考，从头写原生 SwiftUI，不把整屏 PNG 铺成假 App。

Stitch、URL 和本地 HTML 都要经过同一套结构转换。只有 Stitch 来源需要 Stitch API；本地 HTML 和 URL 路线不应因为没有 Stitch 账号而中断。转换产物先作为“结构初稿”，不代表已经通过 SwiftUI 专业审查。

### 2. `swiftui-expert-skill`：再做原生还原与审查

基础结构生成后，再读取并调用 `swiftui-expert-skill`。它负责让代码可维护、可构建、符合 SwiftUI 和 Apple API 习惯，并在不改变已确认视觉方向的前提下修正实现问题：

- 先设计数据流，明确拥有状态、注入状态和 `@Binding` 边界；把频繁变化的依赖收拢到最小视图子树。
- 使用稳定的 `ForEach` identity、正确的 `@State`/`@Observable`/`@Bindable`、环境注入和 Preview mock 数据。
- 查阅与当前任务相关的 `latest-apis` 和 Topic Router 参考，替换硬废弃 API；版本敏感 API 使用 `#available` 与合理 fallback。
- 检查安全区、显示比例、可调整布局、键盘、列表、导航、Sheet、深色外观、本地化、Dynamic Type、VoiceOver 和触控目标。
- 将已确认的 Apple 流体行为还原为 SwiftUI 动画：按压即时反馈、可打断弹簧、速度连续性、合理 transition、`accessibilityReduceMotion` 分支和必要的材质层级。
- 只在确有证据时提出性能优化；需要时再拆分 View、减少无效刷新、检查图片解码与 Instruments 证据。
- 只有用户明确要求时才采用 Liquid Glass；不能因为“Apple 风格”自行引入版本敏感 API。

## 设计还原合同

SwiftUI 实现以以下顺序作为权威依据：

1. 用户确认的高保真效果图：确定视觉结果。
2. HTML 原型与动作帧：确定页面关系、状态和交互行为。
3. `design.md` 与设计令牌：确定颜色、字体、间距、圆角、材质和状态值。
4. 两个 Skill 的规则与 Apple 官方文档：确定 SwiftUI API、可访问性和平台实现方式。

当 SwiftUI 系统组件与效果图存在差异时，优先保持用户任务、层级、文案和状态语义，再选择最接近的原生实现；不要为“看起来像 iOS”而偷偷改变已经确认的产品逻辑。无法由浏览器证明的 VoiceOver、Dynamic Type、触觉、系统手势和真实设备性能必须标为待原生验证。

## 原生交付与验收

默认交付以下内容：

- 可打开的 Xcode/SwiftUI 项目或明确的 Swift 文件交接目录。
- 根入口、页面 View、可复用组件、模型/Preview 数据、Theme tokens 和颜色资源。
- 页面与状态映射表，包含默认、空、加载、失败、成功、取消和返回路径。
- 高保真图与 SwiftUI 截图的逐页对照记录。
- 已构建、已运行、已验证和仍待真实设备验证的能力清单。

至少检查：

1. 项目能构建，入口、导航和页面状态可以打开。
2. light/dark 外观、长文本、大字和窄屏不破坏核心任务。
3. 按压、Sheet、拖拽、返回、取消、保存和失败恢复与 HTML 原型保持同一语义。
4. `ForEach`、状态持有、版本门控、可访问性标签和 reduced motion 没有违反 `swiftui-expert-skill` 的硬性检查项。
5. 重要页面与确认效果图进行截图对照；没有证据的原生能力不标记为通过。

若 Stitch 或 SwiftUI Expert Skill 未安装，说明缺失并停止对应阶段；不能假装已经完成转换或原生审查。若用户只需要代码结构，可交付第一阶段结果并明确第二阶段尚未完成。
