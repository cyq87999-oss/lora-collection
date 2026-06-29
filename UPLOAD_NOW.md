# 立即上传指南 — 美女人物 LoRA

## 文件
- **LoRA**: `/Users/qy/CodeBuddy/Claw/outputs/lora_release/girl/lora_final.pt` (42KB)
- **文案**: `/Users/qy/CodeBuddy/Claw/outputs/lora_release/girl/README.md`
- **封面图**: 待训练完成后我会生成并补充

---

## 上传播放（30 秒/个）

### 1️⃣ Liblib AI
```
1. 打开 https://www.liblib.ai/ → 已登录
2. 创作中心 → 上传模型
3. 选择文件 → girl/lora_final.pt
4. 类型: LoRA / 基础模型: SD 1.5
5. 标题: 美女人物写实风 LoRA v1.0
6. 描述（直接复制）:
```

> 美女人物写实风 LoRA，基于 SD 1.5 训练，20 张高清人像数据，200 步精细微调。
> 适合生成写实风格中国美女肖像，细节丰富，光影自然。
>
> ✨ 推荐参数
> - LoRA 权重: 0.7-0.9
> - 采样步数: 20-30
> - CFG Scale: 7-8
>
> 📝 示例提示词:
> (a beautiful Chinese woman:1.2), detailed face, photorealistic, <lora:girl_v1:0.8>

```
7. 标签: 美女人物 写实人像 portrait Chinese
8. 定价: 14.9 元
9. 封面: 暂时用默认，稍后我会补发预览图
10. 提交发布
```

### 2️⃣ Civitai
```
1. 打开 https://civitai.com/ → 已登录
2. Create → Model
3. Type: LoRA / Base Model: SD 1.5
4. Upload: girl/lora_final.pt
5. Name: Chinese Women Realistic Portrait LoRA
6. Description → 直接用上面的描述（翻译成英文）
```

> Realistic Chinese woman portrait LoRA. Trained on 20 high-quality face photos with 200 steps fine-tuning.
> Generate photorealistic portraits of Asian women with detailed faces and natural lighting.
>
> Recommended: weight 0.7-0.9, steps 20-30, CFG 7-8

```
7. Tags: portrait, realistic, chinese, woman, face, photorealistic
8. Price: $1.99 (或 FREE 免费引流)
9. Publish
```

### 3️⃣ GitHub
```
1. 打开 https://github.com/ → 已登录
2. 创建新仓库: lora-collection
3. 上传 girl/lora_final.pt + README.md
4. 写 README:
```

# LoRA Collection

## 美女人物写实风 LoRA
| 下载 | 预览 |
|------|------|
| [lora_final.pt](./girl/lora_final.pt) | (预览图稍后补充) |

**平台链接:**
- Liblib: [美女人物写实风 LoRA](https://www.liblib.ai/)
- Civitai: [Chinese Woman Portrait LoRA](https://civitai.com/)

---

## 关于训练进度
- ✅ girl → 已完成，现在就能上传
- ⏳ landscape → 训练中（MPS 慢，预计还要 30-60 分钟）
- ⏳ battlefield → 等待中（landscape 完成后自动开始）

## 上传顺序建议
1. [现在] 先传 美女人物 到 Liblib + Civitai
2. [训练完] 我补齐 landscape + battlefield 的 LoRA + 预览图
3. [统一] 统一发到 GitHub 仓库
