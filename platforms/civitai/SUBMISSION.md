# Civitai 上架套件（hairstyle LoRA）

Civitai 的模型页=自带下载量排序的目录 listing（`hair` 标签 508 个模型）。需要两样东西：一个训练好的 LoRA 文件 + 模型页文案。训练用现成云端，全程无需本地 GPU。

## 路线 A：云端训练一个小型发型 LoRA（推荐，$2–10）

1. 准备训练集：**20–30 张**统一风格的发型照片。注意：只能用 AI 生成的脸（我们站生成的结果即可）或有授权的照片，真人肖像会踩 Civitai 政策
2. 任选一个训练服务（都有现成 SDXL/Flux LoRA 训练模板）：
   - fal.ai → train flux-lora-fast（约 $2/次）
   - Replicate → ostris/flux-dev-lora-trainer（约 $5–10）
   - 参数：1000–1500 steps、lr 1e-4、rank 16 足够风格类
3. 下载 `*.safetensors`

## 路线 B：暂不训练 → 先发"文章+工作流"

Civitai 允许发 Article（教程类）。写"如何用 AI 预览发型：face shape → prompt 模板 → try-on 工具"，文内挂主站链接。流量弱于模型页，但当天可上线；模型页跑通训练后再补。

## 模型页文案（直接粘贴）

**Title**: `Hairstyle Try-On Styles — Flux LoRA`
**Tags**: `hair`, `hairstyle`, `hairstyle try on`, `flux`, `style`, `portrait`
**Base Model**: Flux.1 D（按实际训练改）

**Description**:
```
A Flux LoRA for generating hairstyle try-on previews on portrait photos.

Use cases:
- Preview short / medium / long styles before a haircut
- Hairstyle concept exploration for salons and creators

Recommended prompt template:
  photo of a woman, [trigger] hairstyle, front facing portrait, soft studio light
Trigger word: <你训练时设定的 trigger>

Try it instantly without ComfyUI (hosted, free preview):
https://aihairstylechanger.space/?utm_source=civitai&utm_medium=model-page

License: CreativeML Open RAIL-M (inherits base model terms)
```

**示例图**：训练服务的输出图直接用（4–8 张，不同风格各一张）——Civitai 排序吃封面点击率，选对比最强烈的做封面

## 上传步骤（10 分钟）

1. [civitai.com](https://civitai.com) 注册（Google 登录即可）
2. 右上 Upload → Model → 类型选 **LoRA** → 填上面文案
3. 上传 safetensors + 示例图 → 版本命名 `v1.0`
4. 提交后进入审核（通常 1–3 天）；通过后把 tag `hairstyle` 加全

## 同款一鱼多吃
同一份 safetensors 再传：Tensor.Art（国内，中文页）、OpenArt（models 页）、LiblibAI（哩布哩布，国内大流量）。文案同模板，UTM source 分别改 civitai|tensorart|openart|liblib。

## 验收
- 模型页可搜到（站内搜 hairstyle）
- funnel_events 出现 utm_source=civitai 等
