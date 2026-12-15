# 合成给提示

- **修改自合成大西瓜游戏**，单纯为了分享给亲友玩；
- **整理素材方便自定义**：图片、背景和音效现在都放在语义化目录 `res/custom-assets/` 下（如 `fruits/fruit01.png` 葡萄、`ui/prize.png` 奖杯）。编辑这些文件后运行一条同步命令即可，无需再面对 `res/raw-assets/` 里杂乱的 UUID 文件名。详见 [自定义素材指南](res/custom-assets/README.md)。
- **禁用所有无效的外部链接和按钮**，并将右上角“点击换水果”的作弊功能改成暂停/继续。相关逻辑位于 `src/project.js`，均以 `[自定义]` 注释标注，方便检索。

### 修改素材方法

```bash
# 1. 编辑 res/custom-assets/ 下的素材（保持文件名、后缀、尺寸不变）
#    11 级水果：fruits/fruit01.png(葡萄) ... fruit11.png(大西瓜)
# 2. 同步到引擎资源目录
python res/custom-assets/sync-assets.py
# 3. 刷新浏览器并强刷缓存（Ctrl+F5）
```

只改一个素材时可加 `--file fruits/fruit01.png`；另有 `--dry-run`（预览）、`--check`（校验尺寸）、`--only`（按分类同步）等参数。

## 🧩 快速魔改清单（原）

下表汇总了全部 15 项开箱即用的魔改能力与对应的修改位置。所有配置型玩法都集中在根目录的 `extraSettings.js` 中并附带中文注释。

| 序号 | 魔改玩法 | 修改方式与参考说明 |
| --- | --- | --- |
| 1 | 修改合成得分规则 | 编辑 `extraSettings.js` 中的分数倍率或自定义得分配置 |
| 2 | 自定义水果图案 | 编辑 `res/custom-assets/fruits/fruit01.png` ~ `fruit11.png`（葡萄→樱桃→橘子→柠檬→猕猴桃→西红柿→桃→菠萝→椰子→西瓜→大西瓜），再运行同步脚本；必须保持同文件名、后缀与尺寸 |
| 3 | 开启无敌模式 | 编辑 `extraSettings.js` 文件开启无敌开关，避免触顶直接判负 |
| 4 | 指定第一个出现的水果 | 编辑 `extraSettings.js` 文件自定义开局首个掉落水果等级 |
| 5 | 指定下一次出现的水果 | 编辑 `extraSettings.js` 文件固定或控制每次生成的水果类型 |
| 6 | 大水果合成小水果 | 编辑 `extraSettings.js` 文件反转常规合成方向，体验反向魔改玩法 |
| 7 | 让水果更有 Q 弹效果 | 编辑 `extraSettings.js` 调整碰撞弹性系数，底层物理原理可参考 [Cocos PhysicsCircleCollider 文档](https://docs.cocos.com/creator/api/zh/classes/PhysicsCircleCollider.html?h=circlecollider) |
| 8 | 减缓水果下落速度 | 编辑 `extraSettings.js` 调整重力与刚体参数，底层原理可参考 [Cocos RigidBody 刚体文档](https://docs.cocos.com/creator/manual/zh/physics/physics/rigid-body.html?h=%E5%88%9A%E4%BD%93) |
| 9 | 替换背景音乐与音效 | 编辑 `res/custom-assets/audio/` 下的音频，再运行同步脚本（保持同名同后缀） |
| 10 | 替换游戏背景图 | 编辑 `res/custom-assets/background/bg-main.png` 等，再运行同步脚本（保持同名同尺寸） |
| 11 | 去除页面广告图 | 将 `res/custom-assets/background/banner.png` 替换为同背景色纯色底图后同步 |
| 12 | 替换广告跳转链接 | 编辑 `extraSettings.js` 文件修改或清空广告链接地址 |
| 13 | 修改网页标题 | 编辑 `extraSettings.js` 文件自定义浏览器标签页标题 |
| 14 | 开启自定义选分弹窗 | 编辑 `extraSettings.js` 文件开启分数弹窗交互 |
| 15 | 右上角图标 = 暂停 / 继续 | 点击右上角 gift 图标即可暂停游戏（冻结物理与下落），再点一次或点遮罩任意处继续；如需改回"点击换水果"，把 `extraSettings.js` 的 `clickChangeFruit` 设为 `true` |

> **⚠️ 注意**：`src/project.js` 是 Cocos 编译产物，每次修改前建议先备份。已随附 `src/project.js.bak` 作为本次修改前的原始备份。

## 🚀 本地启动使用 serve 启动

首先通过 npm 全局安装轻量级静态文件服务器工具 `serve`：

```bash
npm i -g serve
```

接着在终端中进入本仓库根目录（确保该目录下能看到 `index.html`），运行 `serve` 启动服务：

```bash
serve
```

启动完成后，打开浏览器访问 `http://localhost:5000` 即可开始试玩（电脑浏览器可按 `F12` 切换到手机视图预览）；端口可能有所不同，请自行根据相应提示打开。
