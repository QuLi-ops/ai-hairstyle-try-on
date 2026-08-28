# Snapchat Lens Studio 上架计划

镜头=Snap 内部搜索与发现流里的 listing；官方自带 Hair Color / Hair Simulation 两个模板，改造成本低。
⚠️ 唯一要先验证的：**镜头内的站外导流能力**。Snap 对 lens→网页 的 CTA 有账户等级/政策限制，先按下面顺序验证再投入。

## 步骤（2–3 天）

1. 装 [Lens Studio](https://ar.snap.com/lens-studio)（Mac/Win，免费），登录 Snap 账号
2. 首页模板里打开 **Hair Color**（换发色）或 **Hair Simulation**（换发型）
3. 最小改造（半天）：
   - Hair Color：预设色板改成 6 个热门色（蜜茶棕/黑茶/亚麻灰/酒红/奶油金/雾粉）
   - Hair Simulation：换内置发型资产、调触发手势
4. **导流验证（关键，1 小时）**：在 Lens Studio 检查 Lens 可否加外部链接 CTA：
   - 新版支持 "Website CTA" 组件的账户直接加 `https://aihairstylechanger.space/?utm_source=snapchat&utm_medium=lens`
   - 若无此能力：退而求其次——lens 里放品牌名+可截屏的 snapcode（主站生成 QR 指向 UTM 链接），Snapcode 截屏后长按可跳转
5. Snap 官方测试 → Submit for Review（1–7 天审核）
6. 通过后在 [My Lenses](https://my-lenses.snapchat.com) 拿 lens 直链，配到主站社媒位

## 验收
- Snapchat App 内搜 lens 名可命中
- funnel_events 出现 utm_source=snapchat（若 CTA 可用）
