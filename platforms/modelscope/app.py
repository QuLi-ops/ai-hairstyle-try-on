"""ModelScope 创空间启动页（Gradio）— 镜像 HF Space 的引导功能。"""
import gradio as gr

MD = """
# AI 发型试戴 / AI Hairstyle Changer

上传自己的照片，在理发之前预览 60+ 种发型与发色。

👉 [**打开完整工具（免费预览，无需注册）**](https://aihairstylechanger.space/?utm_source=modelscope&utm_medium=studio)

## 功能
- 在自己脸上预览发型
- 尝试不同发色（挑染/渐变/纯色）
- 剪发决策辅助
"""

with gr.Blocks(title="AI Hairstyle Changer") as demo:
    gr.Markdown(MD)

demo.launch()
