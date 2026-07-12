# SD1.5 DoRA LoRA 模型（Kohya 格式）

本目录存放由 LoRA Studio 训练、并经 **PEFT DoRA → Kohya DoRA** 转换后的可用 LoRA 权重，适用于 ComfyUI / Auto1111 / Civitai。

## 模型清单

| 文件 | 基座 | Rank/Alpha | 触发词 | 说明 |
|------|------|-----------|--------|------|
| `lora_animal.safetensors` | SD1.5 | 4 / 8 | `single_realistic_animal_studio` | 写实动物，棚拍毛发质感 |
| `lora_daily.safetensors` | SD1.5 | 4 / 8 | `daily_single_household_goods,studio_product_shot` | 日用品 / 电商产品 |
| `lora_empty.safetensors` | SD1.5 | 4 / 8 | `empty_city_street_scene` | 城市空镜 / 街景 |
| `lora_forest.safetensors` | SD1.5 | 4 / 8 | `forest_closeup_nature` | 森林自然近景 |
| `lora_minimal_solid_outfit.safetensors` | SD1.5 | 4 / 8 | `minimal_solid_outfit_model` | 休闲上衣（重训版，灰背景棚拍） |
| `lora_realistic.safetensors` | SD1.5 | 4 / 8 | `realistic_empty_seascape` | 海边 / 海景空镜 |
| `lora_renwu.safetensors` | SD1.5 | 4 / 8 | `hsy1girl` | 人物（hsy1girl） |
| `lora_shanshui.safetensors` | SD1.5 | 4 / 8 | `realistic natural mountain landscape photography` | 山水 / 自然山景 |
| `lora_simple.safetensors` | SD1.5 | 4 / 8 | `simple_casual_outfit_model` | 休闲上衣（初版） |

## 训练配置

- 类型：DoRA
- 基座模型：SD1.5
- Rank / Alpha：4 / 8
- 分辨率：512
- 训练步数：500
- 格式：Kohya DoRA（`_lora_down` / `_lora_up` / `_dora_scale`）

## 使用方式

- **ComfyUI**：`LoraLoader` 加载对应 `.safetensors`，prompt 中加入触发词。
- **Auto1111 / Forge**：放入 `models/Lora/`，prompt 用 `<lora:文件名:1>` 并加触发词。

## 备注

- 原始 PEFT 权重（LoRA Studio 直出）未纳入本目录；如需可另行添加。
- 模型文件直接提交（未启用 Git LFS，单文件约 3.5MB，远低于 GitHub 100MB 限制）。
