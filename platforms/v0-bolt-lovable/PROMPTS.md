# v0 / bolt.new / lovable 画廊上架套件

三个平台共同点：在对话里生成 app → 一键 Publish 到公开社区画廊。画廊页自带站内搜索/浏览流量（v0.app/templates 自述"发现社区最好的 apps"）。
目标产物：一个"AI 发型试戴"启动/演示页，链接到主站（带 UTM）。

## 通用粘贴提示词（三个平台都能用）

```
Build a single-page "AI Hairstyle Try-On" landing app:
- Hero: headline "See any hairstyle on YOUR face before the scissors", subline mentions 60+ styles & colors, free preview, no signup
- Big CTA button "Try it free now" linking to https://aihairstylechanger.space/?utm_source=v0&utm_medium=gallery (open in new tab)
- Section with 3 hairstyle category cards (Short / Medium / Long) each CTA linking to the same URL with utm_content=short|medium|long
- Footer: "Not affiliated - link goes to an external AI tool"
- Clean modern style, no placeholder images, keep it single file if possible
```

> 平台后缀分别把 utm_source 改成 v0 / bolt / lovable。

## 各平台发布路径

| 平台 | 生成入口 | 画廊位置 |
|---|---|---|
| v0 (Vercel 账号) | v0.app 新对话粘贴提示词 | Chat 页 → Publish to community / Templates |
| bolt.new (StackBlitz 账号) | bolt.new 粘贴提示词 | 项目页 → Publish / Share to community |
| lovable (GitHub 账号) | lovable.dev 粘贴提示词 | 项目 → Publish；社区画廊在 Explore |

## 验收
- 每平台画廊页可搜到该 app、按钮可点
- funnel_events 里出现 utm_source=v0|bolt|lovable
