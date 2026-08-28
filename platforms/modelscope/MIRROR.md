# ModelScope 创空间镜像（HF Space 的中国版）

目标：把 HF 的启动页镜像到 modelscope.cn/studios，多一个带站内搜索的平台入口。
链接带 UTM：`https://aihairstylechanger.space/?utm_source=modelscope&utm_medium=studio`

## 步骤（约 20 分钟）

1. 注册/登录 [modelscope.cn](https://modelscope.cn)（手机号即可）
2. 访问 https://modelscope.cn/studios → 「创建创空间」→ 命名 `ai-hairstyle-changer`，SDK 选 **Gradio**
3. 在创空间设置页拿访问令牌（账号设置 → 访问令牌）
4. 本地执行：

```bash
git clone https://YOUR_MODELSCOPE_USERNAME:YOUR_TOKEN@modelscope.cn/studios/YOUR_USERNAME/ai-hairstyle-changer.git
cd ai-hairstyle-changer
# 把本目录的 app.py 和 requirements.txt 拷进去
git add -A && git commit -m "init launcher" && git push
```

5. 回到网页端等 build 完成（Gradio 环境自动装依赖）
6. 在创空间首页/标签里给空间补中英文标签：`AI试发型` `hairstyle` `image-editing`

## 验收
- 空间页可打开、链接可点
- 一周后看 funnel_events 里 utm_source=modelscope
