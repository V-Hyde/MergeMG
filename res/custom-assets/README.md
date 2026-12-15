# 自定义素材目录说明

> 本目录是**给人看的语义化素材**。引擎真正读取的是 `../raw-assets/` 下以 UUID 命名的文件。
> 这两个目录通过 `manifest.json` 建立映射，由 `sync-assets.py` 负责同步。
> **请只编辑本目录的文件**，不要直接改 `raw-assets/`。

## 11 级水果合成顺序

`fruits/fruit01.png` → `fruit11.png` 依次对应游戏中的合成链：

葡萄 → 樱桃 → 橘子 → 柠檬 → 猕猴桃 → 西红柿 → 桃 → 菠萝 → 椰子 → 西瓜 → 大西瓜

## 素材清单

### 核心水果（合成主链 · 游戏内实际掉落）  `fruits/`

| 文件 | 说明 | 尺寸 | 引擎文件 (UUID) |
| --- | --- | --- | --- |
| `fruits/fruit01.png` | 葡萄 | 52x52 | `ad16ccdc-975e-4393-ae7b-8ac79c3795f2.png` |
| `fruits/fruit02.png` | 樱桃 | 80x80 | `0cbb3dbb-2a85-42a5-be21-9839611e5af7.png` |
| `fruits/fruit03.png` | 橘子 | 108x108 | `d0c676e4-0956-4a03-90af-fee028cfabe4.png` |
| `fruits/fruit04.png` | 柠檬 | 119x119 | `74237057-2880-4e1f-8a78-6d8ef00a1f5f.png` |
| `fruits/fruit05.png` | 猕猴桃 | 153x152 | `132ded82-3e39-4e2e-bc34-fc934870f84c.png` |
| `fruits/fruit06.png` | 西红柿 | 183x183 | `03c33f55-5932-4ff7-896b-814ba3a8edb8.png` |
| `fruits/fruit07.png` | 桃 | 193x193 | `665a0ec9-6c43-4858-974c-025514f2a0e7.png` |
| `fruits/fruit08.png` | 菠萝 | 258x258 | `84bc9d40-83d0-480c-b46a-3ef59e603e14.png` |
| `fruits/fruit09.png` | 椰子 | 308x308 | `5fa0264d-acbf-4a7b-8923-c106ec3b9215.png` |
| `fruits/fruit10.png` | 西瓜 | 308x309 | `564ba620-6a55-4cbe-a5a6-6fa3edd80151.png` |
| `fruits/fruit11.png` | 大西瓜 | 408x408 | `5035266c-8df3-4236-8d82-a375e97a0d9c.png` |

### 水果小图标（24×41）  `fruits-small/`

| 文件 | 说明 | 尺寸 | 引擎文件 (UUID) |
| --- | --- | --- | --- |
| `fruits-small/fruit01.png` | 葡萄 | 24x41 | `86a35167-1a64-4346-ac38-44ea77b43861.png` |
| `fruits-small/fruit02.png` | 樱桃 | 24x41 | `554774b4-b2c1-4539-9786-b4e42401abc4.png` |
| `fruits-small/fruit03.png` | 橘子 | 24x41 | `69b660e0-4cf7-4586-af31-27cc48947b8d.png` |
| `fruits-small/fruit04.png` | 柠檬 | 24x41 | `8e5d5af5-708e-4a2b-967d-5765b8411e4f.png` |
| `fruits-small/fruit05.png` | 猕猴桃 | 24x41 | `68241990-57fc-43aa-bf28-edc78c6808ff.png` |
| `fruits-small/fruit06.png` | 西红柿 | 24x41 | `aed1aa25-ff42-45fd-a79c-f099e49de29e.png` |
| `fruits-small/fruit07.png` | 桃 | 24x41 | `9742ffbb-2412-47bd-bcbb-00967c943edb.png` |
| `fruits-small/fruit08.png` | 菠萝 | 24x41 | `c21d0b8e-3640-486c-afb5-636deed5f6b8.png` |
| `fruits-small/fruit09.png` | 椰子 | 24x41 | `4bbcda1e-9eb4-4f56-94f8-b72a7422260c.png` |
| `fruits-small/fruit10.png` | 西瓜 | 24x41 | `8ea9800f-272d-4494-99d4-e53d5599eefe.png` |

### 水果角标（38×40）  `fruits-icon/`

| 文件 | 说明 | 尺寸 | 引擎文件 (UUID) |
| --- | --- | --- | --- |
| `fruits-icon/fruit01.png` | 葡萄 | 38x40 | `954e1838-6f16-4b94-855a-e2edabe0a97b.png` |
| `fruits-icon/fruit02.png` | 樱桃 | 38x40 | `17e2847d-2998-4ef4-96d5-eefe31137c30.png` |
| `fruits-icon/fruit03.png` | 橘子 | 38x40 | `6f8e281b-5650-4b5e-a1fe-397521d705d0.png` |
| `fruits-icon/fruit04.png` | 柠檬 | 38x40 | `be48cbf7-99c4-4a84-8f46-d121ac8bd575.png` |
| `fruits-icon/fruit05.png` | 猕猴桃 | 38x40 | `e49accbe-a5e2-4d4c-9249-4ce926d9b997.png` |
| `fruits-icon/fruit06.png` | 西红柿 | 38x40 | `ff04abf0-e33f-4321-be10-9490ce3b6547.png` |
| `fruits-icon/fruit07.png` | 桃 | 38x40 | `8006b403-caef-4f84-9d19-f3aad560db3d.png` |
| `fruits-icon/fruit08.png` | 菠萝 | 38x40 | `e527d98d-fe10-4e39-a9fe-e600554e0c43.png` |
| `fruits-icon/fruit09.png` | 椰子 | 38x40 | `3e5fe49c-0083-4a31-b7e9-df83ffbaeab0.png` |
| `fruits-icon/fruit11.png` | 大西瓜 | 38x40 | `00fc415f-8c49-4e58-877d-075cc11bae4a.png` |

### 果汁飞溅特效（319×292）  `juice/`

| 文件 | 说明 | 尺寸 | 引擎文件 (UUID) |
| --- | --- | --- | --- |
| `juice/juice01.png` | 葡萄汁 | 319x292 | `4e19a181-af6e-4ef1-8adc-6babec1773c0.png` |
| `juice/juice02.png` | 樱桃汁 | 319x292 | `dbdf0ff3-7b61-490f-955a-7984336c571a.png` |
| `juice/juice03.png` | 橘子汁 | 319x292 | `643437d2-b6fa-406a-813d-568749e085d2.png` |
| `juice/juice04.png` | 柠檬汁 | 319x292 | `2d5160a3-03a4-4f60-9354-3b4e772008b1.png` |
| `juice/juice05.png` | 猕猴桃汁 | 319x292 | `a798cd25-4145-4b0b-bffd-472f42977e9f.png` |
| `juice/juice06.png` | 西红柿汁 | 319x292 | `a98f13b0-c9f9-45c1-a728-466e72938bbc.png` |
| `juice/juice07.png` | 桃汁 | 319x292 | `bb85caad-191e-40b6-b95d-7eb5da61503f.png` |
| `juice/juice08.png` | 菠萝汁 | 319x292 | `b791fe71-a679-4bb6-b434-89872b64590a.png` |
| `juice/juice09.png` | 椰子汁 | 319x292 | `b139d8b5-98b3-441d-a0ef-3d1739a54f67.png` |
| `juice/juice10.png` | 西瓜汁 | 319x292 | `ea74bb16-a964-4553-b051-74e2b6823e74.png` |

### 界面元素  `ui/`

| 文件 | 说明 | 尺寸 | 引擎文件 (UUID) |
| --- | --- | --- | --- |
| `ui/continue.png` | 继续按钮 | 163x163 | `a7de1099-ffab-450b-8db5-54b51514fd54.png` |
| `ui/default-splash.png` | 默认占位图 | 2x2 | `0275e94c-56a7-410f-bd1a-fc7483f7d14a.png` |
| `ui/gift-box.png` | 礼包 | 216x216 | `4756311b-4364-4160-bc7e-299876f49770.png` |
| `ui/gift-icon.png` | 福利图标 | 216x216 | `8c52a851-9969-4702-9997-0a2ca9f43773.png` |
| `ui/hand1.png` | 手势1 | 89x89 | `c15f3ea5-f9a0-4e70-b5b3-565ede11df1c.png` |
| `ui/hand2.png` | 手势2 | 89x89 | `b31f518e-342c-453f-8246-0e061947e3e6.png` |
| `ui/home.png` | 主页图标 | 92x92 | `55076d53-f1fd-40fd-97fc-3a14ca11a10a.png` |
| `ui/prize.png` | 奖杯 | 68x60 | `e9c8144d-05c4-4201-b69a-1594a0888b1a.png` |
| `ui/single-color.png` | 纯色块 | 2x2 | `a8027877-d8d6-4645-97a0-52d4a0123dba.png` |
| `ui/treasure-box.png` | 宝箱 | 121x113 | `bcb2c9bc-a01c-409c-8984-4712446e1f05.png` |

### 背景与装饰  `background/`

| 文件 | 说明 | 尺寸 | 引擎文件 (UUID) |
| --- | --- | --- | --- |
| `background/banner.png` | 横幅 | 720x139 | `bd585caf-7451-49a1-b2c5-d0f89ed0c6bd.png` |
| `background/bg-main.png` | 游戏主背景 | 720x1280 | `856267d0-6891-4660-a28a-3eb110bf6395.png` |
| `background/dashed-line.png` | 虚线 | 711x8 | `4b19a79e-5566-42aa-bf99-75ec53f78a94.png` |
| `background/table.png` | 桌面 | 720x127 | `ebdc0e91-9eb2-40b6-8211-5061a73bb542.png` |

### 特效  `effects/`

| 文件 | 说明 | 尺寸 | 引擎文件 (UUID) |
| --- | --- | --- | --- |
| `effects/confetti.png` | 彩带 | 26x40 | `4482cf48-850b-4221-b0de-ae7559aeb54c.png` |
| `effects/flower.png` | 花朵 | 256x256 | `53e8e9ea-a7ad-4d7d-ba2f-2068f3e65ef6.png` |
| `effects/ice-circle.png` | 冰环 | 523x500 | `187640ff-894f-47fb-b3a1-874e0688f231.png` |
| `effects/ring-inner.png` | 内环 | 89x89 | `b0dd9862-1b33-4857-87f3-0d45f325f63b.png` |
| `effects/ring-outer.png` | 外环 | 224x224 | `9ed91ad5-dc75-48f7-b1dd-30dc29048969.png` |

### 数字与计分图集  `digits/`

| 文件 | 说明 | 尺寸 | 引擎文件 (UUID) |
| --- | --- | --- | --- |
| `digits/digit1.png` | 数字1 | 28x22 | `5f932042-0f42-44fa-9f47-e3ea49850807.png` |
| `digits/digit2.png` | 数字2 | 25x15 | `137b8bd7-03dc-47be-94d1-efd7ac5d0a74.png` |
| `digits/digit3.png` | 数字3 | 23x12 | `e944e1cb-fa9f-48c7-90c4-c05fef3176fc.png` |
| `digits/digit4.png` | 数字4 | 18x14 | `ff18081c-bd9d-48b9-8459-f6916cd20c0e.png` |
| `digits/digit5.png` | 数字5 | 31x20 | `190ae658-5d64-44b1-ba46-6e85eb3063f9.png` |
| `digits/digit6.png` | 数字6 | 18x27 | `d77514d7-e7ca-4c9e-b0f8-fe61b8e79382.png` |
| `digits/digit7.png` | 数字7 | 31x20 | `e3eb16da-9ad7-4234-9970-89162d72e3bf.png` |
| `digits/number-huge.png` | 数字图集-超大 | 1090x100 | `ebc8d774-5965-416e-96f8-8b44c552570f.png` |
| `digits/number-large.png` | 数字图集-大 | 690x60 | `ccecca49-49b4-4c77-97cc-701fdb6f39d9.png` |
| `digits/number-medium.png` | 数字图集-中 | 760x100 | `a5313013-8d03-4fb7-8ef7-e940c227cc61.png` |
| `digits/number-small.png` | 数字图集-小 | 660x60 | `d4dbb246-a76f-470f-8c62-40758dc478f6.png` |
| `digits/success-number.png` | 成功数字图集 | 430x44 | `868c3162-bc78-4c7f-a8a7-0cb2282700f6.png` |

### 音效  `audio/`

| 文件 | 说明 | 尺寸 | 引擎文件 (UUID) |
| --- | --- | --- | --- |
| `audio/explode.mp3` | 爆炸音效 | — | `bb54cc4f-da05-430f-be09-a0dab6473562.mp3` |
| `audio/merge.mp3` | 合成音效 | — | `d2cb5a4f-1334-4eab-8578-a76aa028644e.mp3` |
| `audio/sound1.mp3` | 音效1 | — | `f26ac5a6-b8e1-480f-b741-cf0608b83bb0.mp3` |
| `audio/sound2.mp3` | 音效2 | — | `d314aef5-920d-44f4-aa26-423c3664acc6.mp3` |
| `audio/success.mp3` | 合成成功音效 | — | `a74390ae-6d68-48d1-ad36-f652a43b8694.mp3` |

## 如何替换素材

1. 用图片工具编辑本目录中对应的文件（**保持文件名、后缀、尺寸不变**）。
2. 在项目根目录执行同步：

   ```bash
   python res/custom-assets/sync-assets.py
   ```

3. 只改了某一个水果？可以只同步它：

   ```bash
   python res/custom-assets/sync-assets.py --file fruits/fruit01.png
   ```

4. 刷新浏览器并强制清缓存（`Ctrl+F5`）即可看到新图片。

先用 `--dry-run` 预览、`--check` 校验尺寸，可避免误操作。

> ⚠️ 同步会覆盖 `raw-assets/` 中的原始文件。首次操作前建议备份整个 `res/raw-assets/` 目录。