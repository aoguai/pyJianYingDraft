<!-- PYPI:BEGIN -->
# pyJianYingDraft

轻量、灵活的 Python 剪映草稿生成与编辑工具，支持模板复用及旧版剪映桌面自动导出。

本仓基于 [GuanYixuan/pyJianYingDraft](https://github.com/GuanYixuan/pyJianYingDraft) 自维护，在上游能力之上扩展草稿读写、素材与片段管理。使用本仓能力时，请[从本仓源码安装](#安装)；同名 PyPI 包与本仓源码分别维护。

[功能与验证状态](#功能清单) · [安装与平台要求](#安装) · [快速上手](#快速上手) · [用法文档](#用法文档) · [许可证](#许可证)

## 使用思路

![使用思路](readme_assets/使用思路.jpg)

## 功能清单

“实现来源”说明相对上游的差异，与“是否验证通过”分开记录：

- **上游基础**：上游已提供的能力。
- **本仓增强**：在上游已有能力上扩展参数、元数据或处理方式。
- **本仓扩展**：相对上游新增的能力，也包括从其他项目或尚未合入上游的实现中移植、适配的功能。

| 状态 | 含义 |
| --- | --- |
| 通过 | 已有文档记录在所列版本中可用。 |
| 有条件 | 需要满足表中列出的前提或限制。 |
| 已实现 | 本仓已有实现，但缺少明确版本的实机验证记录。 |
| 待验证 | 当前实现或所列版本仍需在剪映中确认。 |
| 不支持 | 已知不生效，或当前实现不适用。 |

### 视频与图片

| 功能 | 实现来源 | 剪映 5.9 | 新版剪映 / 适用条件 |
| --- | --- | --- | --- |
| 本地视频、图片与[时间控制](#素材截取与整体变速) | 上游基础 | 通过 | 10.8：通过 |
| [视频整体调节](#视频整体调节) | 上游基础 | 通过 | 10.8：通过 |
| [视频关键帧](#关键帧) | 上游基础 | 通过 | 10.8：通过 |
| [视频蒙版](#蒙版) | 上游基础 + 本仓增强 | 通过（既有记录） | 10.8：待验证；已合入上游 0.3.1 修复，本仓另有文字蒙版等扩展 |
| [视频色度抠图](#色度抠图) | 上游基础 | 通过 | 10.8：通过 |
| [智能抠像草稿](#智能抠像草稿) | 本仓扩展 | 通过 | 11.6.0.14552：通过； |
| [复合片段](#复合片段) | 本仓扩展 | 通过 | 11.6.0.14552：通过； |
| [美颜与肤色](#添加片段美颜) | 本仓扩展 | 通过 | 已实现；已有支持记录，具体新版版本未注明 |
| [视频背景填充示例](demo.py) | 上游基础 | 通过 | 10.8：通过 |
| [视频混合模式](#视频混合模式) | 上游基础 | 通过 | 10.8：通过 |

### 贴纸

| 功能 | 实现来源 | 剪映 5.9 | 新版剪映 / 适用条件 |
| --- | --- | --- | --- |
| [贴纸素材](#提取素材元数据) | 上游基础 | 通过 | 10.8：通过 |
| [贴纸关键帧](#关键帧) | 上游基础 | 通过 | 10.8：通过 |

### 音频

| 功能 | 实现来源 | 剪映 5.9 | 新版剪映 / 适用条件 |
| --- | --- | --- | --- |
| 本地音频与[时间控制](#素材截取与整体变速) | 上游基础 | 通过 | 10.8：通过 |
| [音频淡入淡出](#音频淡入淡出)与音量 | 上游基础 | 通过 | 10.8：通过 |
| [音频场景音、音色效果](#添加片段特效) | 上游基础 | 通过 | 10.8：通过 |
| [音频声音成曲效果](#添加片段特效) | 上游基础 | 不支持：效果不生效 | 10.8：通过 |
| [云端音乐素材](#云端音乐) | 本仓扩展 | 通过 | 11.6.0.14552：通过； |

### 轨道

| 功能 | 实现来源 | 剪映 5.9 | 新版剪映 / 适用条件 |
| --- | --- | --- | --- |
| [添加轨道与片段](#多轨道操作) | 上游基础 | 通过 | 10.8：通过 |
| [轨道顺序控制](#多轨道操作) | 上游基础 | 通过 | 10.8：有条件；从其他草稿导入的轨道可能存在顺序问题 |

### 特效、滤镜和转场

> **注意：** 剪映打开草稿时会尝试下载未缓存的动画、特效、转场等资源。下载超时可能导致“加载失败”，剪映 5.9 中较常见。

| 功能 | 实现来源 | 剪映 5.9 | 新版剪映 / 适用条件 |
| --- | --- | --- | --- |
| [视频片段动画](#添加片段动画) | 上游基础 | 通过 | 10.8：通过 |
| [视频片段特效](#添加片段特效) | 上游基础 | 通过 | 10.8：通过 |
| [视频片段滤镜](#添加片段滤镜) | 上游基础 | 通过 | 10.8：通过 |
| [独立轨道特效](#独立轨道上的特效和滤镜) | 上游基础 | 通过 | 10.8：通过 |
| [独立轨道滤镜](#独立轨道上的特效和滤镜) | 上游基础 | 通过 | 10.8：通过 |
| [转场示例](demo.py) | 上游基础 | 通过 | 10.8：通过 |

### 文字与字幕能力

| 功能 | 实现来源 | 剪映 5.9 | 新版剪映 / 适用条件 |
| --- | --- | --- | --- |
| [文本与样式](#添加文本) | 上游基础 | 通过 | 10.8：通过 |
| [字体](#添加文本) | 上游基础 | 有条件：未缓存的字体可能需要二次打开草稿 | 10.8：有条件；未缓存的字体可能需要二次打开草稿 |
| [本机字体路径](#添加文本) | 本仓扩展 | 待验证 | 已实现；写入字幕顶层元数据，实机版本未记录 |
| [文本关键帧](#关键帧) | 上游基础 | 通过 | 10.8：通过 |
| [文本动画](#添加片段动画) | 上游基础 | 通过 | 10.8：通过 |
| 文字描边、背景和阴影 | 上游基础 | 通过 | 10.8：通过 |
| [文字气泡与花字](#文本气泡与花字) | 上游基础 + 本仓增强 | 通过 | 10.8：通过；本仓提供枚举元数据与完整素材引用 |
| [逐字富文本样式](#逐字样式富文本) | 本仓扩展 | 通过 | 10.8：通过 |
| [文本自动换行](#文本自动换行) | 上游基础 | 通过 | 10.8：通过 |
| [导入 SRT 字幕](#导入字幕) | 上游基础 | 通过 | 10.8：通过 |

### 模板与草稿管理

新版剪映的草稿主文件为 `draft_info.json`（6.0 起改名），内容通常为密文。非明文模板可通过 `fallback_loader` 接入只读读取器，或通过本仓 `content_codec` 可逆读写；两者互斥，具体见[非明文草稿读写](#非明文草稿读写)。

| 功能 | 实现来源 | 剪映 5.9 | 新版剪映 / 适用条件 |
| --- | --- | --- | --- |
| [加载草稿模板](#加载模板) | 上游基础 + 本仓增强 | 通过 | 11.4.0：有条件；非明文模板需 `fallback_loader` 或本仓 `content_codec` |
| [替换音视频素材](#根据名称替换素材) | 上游基础 | 通过 | 10.8：有条件；依赖模板可读 |
| [替换文本内容](#替换文本片段的内容) | 上游基础 | 通过 | 10.8：有条件；依赖模板可读 |
| [导入模板中的音视频、文本轨道](#导入模板草稿中的轨道) | 上游基础 | 通过 | 10.8：有条件；依赖模板可读 |
| [提取贴纸、气泡、花字等素材元数据](#提取素材元数据) | 上游基础 | 通过 | 10.8：有条件；依赖模板可读 |
| [`content_codec` 可逆读写与原格式保持](#非明文草稿读写) | 本仓扩展 | 待验证 | Windows 双解密入口已实现；依赖本机运行库，版本验证状态见下文 |
| [草稿注册与逻辑文件夹](#草稿注册与逻辑文件夹) | 本仓扩展 | 待验证 | 已实现；需指定本机 `user_data_path`，实机版本未记录 |
| [本地媒体与字体内联](#本地媒体与字体内联) | 本仓扩展 | 已实现；实机待验证 | 已实现；交付后需在目标机器打开并确认 |

### 桌面自动导出

桌面自动导出通过 `JianyingController` 操作 Windows 版剪映窗口，依赖旧版可见控件。剪映 7 及以上通常不满足这一前提；详细要求见[批量导出草稿](#批量导出草稿)。

| 功能 | 实现来源 | 剪映 5.9 | 新版剪映 / 适用条件 |
| --- | --- | --- | --- |
| 控制剪映打开指定草稿 | 上游基础 | 通过 | 6.8：通过；10.8：不支持 |
| [导出草稿至指定位置](#批量导出草稿) | 上游基础 | 通过 | 6.8：通过；10.8：不支持 |
| 调节导出分辨率和帧率 | 上游基础 | 通过 | 6.8：通过；10.8：不支持 |

## 安装

要求 Python 3.8 及以上。使用本仓自维护实现时，在本仓根目录执行：

```powershell
python -m pip install -e .
```

项目依赖和实际导入位置由使用方环境管理。直接安装同名 PyPI 包不能取得本仓修改。

### 平台与版本要求

| 能力 | 平台要求 | 使用条件 |
| --- | --- | --- |
| 明文草稿生成与模板编辑 | Windows、Linux、macOS | 草稿需匹配目标剪映的平台信息、素材路径与版本，并在目标机器打开和导出。 |
| 内置加密草稿 codec：Windows | Windows，64 位 Python | 使用本机 `videoeditor.dll`，按实际导出选择解密入口；新增版本适配待实机验证。 |
| 桌面自动导出 | Windows | 依赖 `uiautomation` 与旧版剪映可见控件；已有通过记录为 5.9、6.8。 |

`content_codec` 的草稿读写能力与 `JianyingController` 的桌面导出能力分别受上述条件限制。

> **说明：** 剪映 5.9 的自动升级问题可参见[相关 issue](https://github.com/GuanYixuan/pyJianYingDraft/issues/115)。

## 许可证

本项目按 Apache License 2.0 开源，具体许可条款见 [LICENSE](LICENSE)。草稿加解密相关的上游 MIT 许可保留在 [LICENSE.jy-draftc](pyJianYingDraft/LICENSE.jy-draftc)。

## 致谢

本项目在演进过程中整合了以下开源项目的能力：

- [GuanYixuan/pyJianYingDraft](https://github.com/GuanYixuan/pyJianYingDraft)：本项目 fork 自该仓库。
- [wenshui330/jy-draftc](https://github.com/wenshui330/jy-draftc)：剪映草稿加解密方案；本仓参考其 Windows 草稿加解密与双解密入口实现。
- [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)：跨平台草稿素材路径与文件名碰撞处理参考。
- [isYangs/jianying-editor-skill](https://github.com/isYangs/jianying-editor-skill)：云端音乐素材及其元数据的数据来源。

<!-- PYPI:END -->

## 快速上手

例程 [demo.py](demo.py) 创建包含本地音视频、GIF、云端音乐和字幕的草稿，演示音量与淡入淡出、音色、视频入场动画、转场、文本动画、气泡、花字及逐字富文本样式。随后追加复合素材和智能抠像对比。

这个例程的操作方法如下：

1. 在剪映设置中找到**草稿文件夹路径**（类似 `.../JianyingPro Drafts`），将 `demo.py` 中 `DraftFolder(...)` 的路径改为该位置。
2. 运行`demo.py`
3. 在剪映中**找到并打开新创建的`demo`草稿**（可能需要进入再退出某个已有草稿，或重启剪映以刷新草稿列表），你应该看到类似如下的时间轴：

![快速上手](readme_assets/快速上手.png)

你可以仔细检查音频片段的音量设置、淡入效果时长以及视频片段的入场动画效果等，看看是否符合上述代码的设置

## 用法文档

可从[功能清单](#功能清单)跳转到具体用法。各节示例以已有草稿或片段对象为前提，完整流程见[快速上手](#快速上手)。

### 模板模式

为了保留文本特效、复合片段等复杂特性，可以加载已有的剪映草稿作为模板，将其中内容导入另一个草稿，或直接**替换部分片段的内容**。

目前提供了**三种替换功能**：

- [根据名称替换素材](#根据名称替换素材)：直接替换素材本身，自然影响所有引用该素材的片段
- [根据片段替换素材](#根据片段替换素材)：替换某个特定片段的素材，同时重新选取其引用的素材范围
- [替换文本片段的内容](#替换文本片段的内容)：保留所有文本格式，但替换其内容

除此之外，对于某些没有特定名称的特性（贴纸、花字等），提供了[提取素材元数据](#提取素材元数据)的功能以提取其`resource_id`

默认读取明文模板；非明文模板可选择只读后备读取器或本仓可逆 codec，见[非明文草稿读写](#非明文草稿读写)。

为保留模板中的复杂特性，**导入轨道与本库新建的轨道分开管理**：

- 除下述替换功能外，不能在导入轨道上添加片段、转场、淡入淡出、特效等。
- 仍可新建轨道，并在新轨道上添加片段等内容。

#### 加载模板

推荐使用`DraftFolder`来管理剪映的草稿文件夹（可以在剪映的`全局设置`-`草稿位置`中查询），这样能够方便地根据已有模板生成新草稿。

```python
import pyJianYingDraft as draft

draft_folder = draft.DraftFolder("<剪映草稿文件夹>")  # 一般形如 ".../JianyingPro Drafts"
script = draft_folder.duplicate_as_template("模板草稿", "新草稿")  # 复制"模板草稿"，并命名为"新草稿"，同时打开新草稿供编辑

# 对返回的ScriptFile对象进行编辑，如替换素材、添加轨道、片段等

script.save()  # 保存你的"新草稿"
```

#### 非明文草稿读写

对于有合法访问权的非明文草稿，选择以下一种方式：

| 方式 | 实现来源 | 读写边界 |
| --- | --- | --- |
| `fallback_loader` | 上游基础 | 接入额外的只读读取器，不提供原密文格式回写能力。 |
| `content_codec` | 本仓扩展 | 提供可逆读写协议；经 codec 打开的草稿在后续 `save()` 时保持原格式。 |

两者不能同时传入。接入只读后备读取器的示例：

```python
draft_folder = draft.DraftFolder(
    "<剪映草稿文件夹>",
    fallback_loader=my_local_loader,
)
```

内置 `JianyingDraftCryptoCodec` 使用 Windows 本机剪映的 `videoeditor.dll`，需要 64 位 Python；本仓不分发该 DLL。

读取时先尝试明文 JSON，明文读取失败后才调用 codec。主草稿与 `draft_meta_info.json` 各自保持实际读入的编码形式；仅配置 codec 不会将明文自动加密。`fallback_loader` 读出的内容不记录可逆 codec。

**Windows 配置**：需要 64 位 Python，`jy_install_dir` 指向包含 `videoeditor.dll` 的目录。优先绑定带成功标志的解密入口，缺少该符号时才使用双参数入口；默认在子进程内调用。

```python
import pyJianYingDraft as draft

codec = draft.JianyingDraftCryptoCodec(
    draft.DraftCryptoConfig(jy_install_dir=r"C:\Program Files\JianyingPro\10.8.0.0")
)
draft_folder = draft.DraftFolder(
    "<剪映草稿文件夹>",
    content_codec=codec,
    user_data_path="<JianyingPro User Data>",  # 可选：启用草稿注册与逻辑文件夹功能
)
```

安装目录的查找顺序为显式 `jy_install_dir`、进程环境变量 `JY_INSTALL_DIR`、当前目录及包目录中的 `config.env`。每个 codec 使用指定的运行库，不自动扫描或切换其他剪映安装版本。缺少运行库或入口时会保留具体错误；不自动改用只读读取器，也不转换草稿结构版本。

**版本与验证状态**：

| 平台 / 版本 | 来源依据 | 本仓状态 |
| --- | --- | --- |
| Windows，原有 DLL 调用链路 | 本仓已有实现 | 保留现有配置方式；本轮双入口改动待实机回归。 |
| Windows 11.5.0.14471、11.6.0.14552 | `jy-draftc` 分版本实现与发布记录 | 已吸收双解密入口选择；本仓真实草稿读写待验证。 |

完成环境准备后，需在对应剪映版本中确认密文草稿读写及重新打开、主文件与元数据混合格式保存，以及错误架构、入口缺失或解密失败时的错误处理。未经实机确认的组合保持“待验证”。

#### 草稿注册与逻辑文件夹

本仓扩展。需要自动登记新草稿或按剪映逻辑文件夹组织草稿时，为 `DraftFolder` 提供本机 `JianyingPro User Data` 路径。首次 `save()` 会写入草稿注册信息；之后可将草稿移动到逻辑文件夹。

```python
draft_folder = draft.DraftFolder(
    "<剪映草稿文件夹>",
    user_data_path="<JianyingPro User Data>",
)
script = draft_folder.create_draft("示例草稿", 1920, 1080)
# ... 添加轨道和片段 ...
script.save()  # 首次保存后才拥有可移动的注册记录

draft_folder.create_folder("活动")
draft_folder.create_folder("活动/夏季")
draft_folder.move_draft_to_folder("示例草稿", "活动/夏季")

# 移回顶层，或在明确选择非空目录策略后删除逻辑文件夹：
draft_folder.move_draft_to_root("示例草稿")
draft_folder.remove_folder("活动", on_non_empty="move_drafts_to_root")
```

`remove_folder(..., on_non_empty="delete_drafts")` 会同时删除子树映射中的草稿物理目录；仅应在确认该副作用后使用。

`draft_folder.list_folders()` 只读取当前用户的逻辑文件夹，不创建配置文件。读取与创建、移动、删除是独立操作；查询目录不代表草稿已经注册。

#### 本地媒体与字体内联

本仓扩展。`script.save(inline_materials=True)` 在保存时复制草稿引用的本地媒体和字体，并重写已知路径引用。它适合将外部文件依赖收进草稿目录后交付；不下载远端资源，也不保证所有剪映在线特效已缓存。源文件不存在时抛出 `FileNotFoundError`，调用方应补齐源文件后重试，不能将失败结果当成完整工程。

内联目标文件名按 Unicode NFC 规范化与大小写折叠比较，遇到重名会追加序号，避免 `clip.mp4`、`CLIP.mp4` 等不同来源素材相互覆盖；源文件仍按实际路径区分。

内联处理媒体和字体依赖，不代替目标机器的草稿注册，也不代替在对应剪映版本中打开、检查和导出。跨电脑交付应携带完整草稿目录，并由目标机器完成注册与人工检查。

#### 提取素材元数据

对导入的`ScriptFile`对象，可以调用`inspect_material`方法提取部分素材的`resource_id`。
`DraftFolder`也有相应的方法来提取指定草稿的素材元数据。

```python
import pyJianYingDraft as draft

draft_folder = draft.DraftFolder("<剪映草稿文件夹>")
draft_folder.inspect_material("草稿名称")

# 或者
script = draft_folder.load_template("草稿名称")
script.inspect_material()
```

上述代码的输出可能如下：

```text
贴纸素材:
        Resource id: 7405878923323641129 '秋日手绘-枫叶'
        Resource id: 7429353555447893260 '电商购物促销/哇哦'
        Resource id: 7437707455267671315 '冬日涂鸦winter雪花冬天vlog装饰文字'
        Resource id: 7343931192204463401 '爱心'
文字气泡效果:
        Effect id: 763870 ,Resource id: 6838834573413978631 '标题59'
花字效果:
        Resource id: 7342020000812731658 '彩色手绘线条花字'
```

其中的元数据可用于添加相应素材（例如通过`StickerSegment`的`resource_id`参数）

#### 根据名称替换素材

这种方法将替换素材本身，而不对片段进行直接修改。

素材默认以本地文件名命名，因此可按名称定位。此方式不改变时间范围，**尤其适合替换图像素材**。

以[快速上手](#快速上手)中的草稿为例，假如我们希望换用新的音频素材，可以：

```python
new_material = draft.AudioMaterial("<新的音频素材路径>")
script.replace_material_by_name("audio.mp3", new_material)  # 替换名称为"audio.mp3"的素材
```

替换新素材后，片段所截取的部分仍是素材前5秒，且音量、淡入淡出、播放速度等仍保持不变。

#### 根据片段替换素材

这种方法将替换某个**特定片段**的素材，同时可以**重新选取其引用的素材范围**并**根据新时长在时间轴上伸缩片段**。

> **说明：** 由于片段没有名称，故通常需要**依靠片段的下标来定位**

此过程分为两步：**选取轨道**和**替换素材**，以上方音频素材的替换为例：

```python
from pyJianYingDraft import trange_seconds, ShrinkMode, ExtendMode

audio_track = script.get_imported_track(
    draft.TrackType.audio,                # 选取导入的音频轨道
    #name="audio",                         # 假如轨道有名称，最好利用名称来定位
    index=0                                # 也可用下标定位, 0表示最底层的同类型轨道
)

script.replace_material_by_seg(
    audio_track, 0, new_material,          # 选取audio_track中下标为0的片段，也即第一个片段
    #source_timerange=None,                # 若不指定，则默认使用整个素材
    source_timerange=trange_seconds(0, duration=10),  # 此处指定截取素材前10秒(注意原片段时长为5秒)
    handle_shrink=ShrinkMode.cut_tail,     # 片段若要缩短，则依靠前移终止点来实现
handle_extend=ExtendMode.push_tail         # 片段若要延长，则依靠后移终止点来实现，必要时允许后移后续片段
)
```

从例子中可见，此替换方法可能会造成片段的时长变化，故可以利用`handle_shrink`和`handle_extend`参数指定片段在缩短和延长时的处理方式。

> **说明：** 不显式指定`handle_shrink`和`handle_extend`时，默认的处理方式如下：
>
> - 新素材比原素材短，则前移片段终止点，使得片段长度与新素材长度一致
> - 新素材比原素材长，则裁剪素材范围，保持片段原长不变

具体的处理方式列表可参见枚举类`ShrinkMode`和`ExtendMode`的定义。

> **说明：** 目前已知替换带有组合出入场动画的片段不会自动刷新动画时间

#### 替换文本片段的内容

这种方法将替换某个**特定文本片段**的内容，但保留其所有格式。

此过程同样分为**选取轨道**和**替换内容**两个步骤：其中“选取轨道”可参考[根据片段替换素材](#根据片段替换素材)中的示例。

以下假定我们已经选取了合适的文本轨道`text_track`，则只需：

```python
script.replace_text(
    text_track, 0,  # 选取text_track中下标为0的片段，也即第一个片段
    "新文本内容"     # 新的文本内容
)
```

#### 导入模板草稿中的轨道

此功能会字面意义地复制模板草稿中的指定轨道到新草稿中, 适合用于拼接多个模板草稿。

> **说明：** 目前仅支持导入音频、视频和文本轨道。

> **注意：** 本方法会保留各片段及其素材的id, 因而**不支持向同一草稿多次导入同一轨道**

例如

```python
source_script = draft_folder.load_template("<模板草稿名称>")     # 加载模板草稿
target_script = draft_folder.create_draft("新草稿", 1920, 1080)  # 创建新草稿

# 选取模板中的一个文本轨道
text_track = source_script.get_imported_track(
    draft.TrackType.text,                # 选取导入的文本轨道
    #name="text",                        # 假如轨道有名称，最好利用名称来定位
    index=0                              # 也可用下标定位, 0表示最底层的同类型轨道
)

# 导入文本轨道到新草稿
target_script.import_track(
    source_script, text_track,
    offset=target_script.duration,  # 不传位置参数时，导入的轨道将追加到新草稿末尾
    new_name="imported_text",       # 可选的新轨道名
)
```

### 批量导出草稿

通过 `JianyingController` 操作剪映窗口，逐个导出草稿。

| 项目 | 要求与已有记录 |
| --- | --- |
| 系统 | Windows，依赖 `uiautomation`。 |
| 剪映版本 | 已有通过记录为 5.9、6.8；剪映 7 及以上隐藏了所需控件，当前不支持。 |
| 桌面状态 | 导出会置顶剪映窗口并控制光标，运行期间需避免其他桌面操作。 |
| 导出权限 | 草稿所用功能须具备相应权限；缺少 VIP 等权限可能导致导出流程无法结束。 |
| Python 版本 | Python 3.13 等版本有依赖问题反馈，可参考 3.8、3.10、3.11 的使用记录及[相关 issue](https://github.com/GuanYixuan/pyJianYingDraft/issues/12)。 |

具体用法如下：

```python
import pyJianYingDraft as draft
from pyJianYingDraft import ExportResolution, ExportFramerate

# 此前需要将剪映打开，并位于目录页
ctrl = draft.JianyingController()

# 然后即可导出指定名称的草稿, 注意导出结束后视频才会被剪切(重命名)至指定位置
ctrl.export_draft("要导出的草稿名称", "<导出路径>")  # "导出路径"可以指向文件夹或直接指向文件

# 若希望调节分辨率或帧率, 可使用`resolution`和`framerate`参数
ctrl.export_draft("要导出的草稿名称", "<导出路径>",
                  resolution=ExportResolution.RES_1080P,
framerate=ExportFramerate.FR_24)
```

重复上述单次导出操作即可实现批量导出，类似如下代码：

```python
draft_names = ...
export_folder = ...
for name in draft_names:
    ctrl.export_draft(name, os.path.join(export_folder, name, ".mp4"))
```

### 时间与轨道

#### 时间格式

**剪映（和本项目）内部均采用微秒为单位保存时间**，但这不便于输入，故我们增加了一种“字符串形式”的时间，大部分时间参数均同时支持这两种形式：

- 微秒形式：用`int`表达，适于计算
- 字符串形式：用`str`表达，如`"1.5s"`、`"1h3m12s"`等，易于输入

如果你希望显式地将字符串形式转换为微秒形式，可以使用`tim`函数；`trange`函数则是支持字符串形式输入的`Timerange`便捷构造函数。

> **注意：** 注意`trange`的第二个参数是**持续时长**，而不是结束时间

若时间由秒数计算得到，推荐使用`trange_seconds(start, *, end=None, duration=None)`：`start`、`end`、`duration`均以秒为单位，`end`和`duration`必须且只能提供一个。此函数分别将起点和终点取整到微秒，再计算片段时长。

相同的秒数时长在不同起点处，取整后的微秒时长可能相差1微秒。连续片段建议使用`end`指定共同的绝对边界。已有的微秒值或时间字符串仍使用`trange`。

例如：

```python
import pyJianYingDraft as draft
from pyJianYingDraft import SEC, tim, trange

# 1秒钟
assert 1000000 == SEC == tim("1s") == tim("0.01666667m")

# 0~1分钟
assert draft.Timerange(0, 60*SEC) == trange("0s", "1m") == trange("0s", "0.5m30s")

# 按秒数创建片段：以下两种写法都表示从1.25秒到2.5秒
by_end = draft.trange_seconds(1.25, end=2.5)
by_duration = draft.trange_seconds(1.25, duration=1.25)

# 片段开始后2秒
seg: draft.VideoSegment
assert seg.target_timerange.start + 2*SEC == seg.target_timerange.start + tim("2s")
```

#### 素材截取与整体变速

截取和变速均在`Segment`创建时设置完成，具体是通过`target_timerange`、`source_timerange`和`speed`参数来共同实现的。
> **说明：** 目前暂不支持设置曲线变速

以下以`VideoSegment`为例，`AudioSegment`的用法相同，此二者支持两种构造方式：

1. **便捷构造**：直接传入素材路径字符串，自动构造素材实例
2. **传统构造**：先创建素材实例，再传入片段构造函数。**若需要设置素材的图像裁剪属性请使用此方式**

```python
import os
import pyJianYingDraft as draft
from pyJianYingDraft import trange, trange_seconds, SEC

# 假定已有草稿文件script（参见“快速上手”），创建三个轨道
script.append_tracks([
    draft.TrackSpec(draft.TrackType.video, "3"),
    draft.TrackSpec(draft.TrackType.video, "2"),
    draft.TrackSpec(draft.TrackType.video, "1"),
])

# 以下部分讲解素材与片段的创建
# 方式一：便捷构造（推荐）
tutorial_asset_dir = os.path.join(os.path.dirname(__file__), 'readme_assets', 'tutorial')
video_path = os.path.join(tutorial_asset_dir, 'video.mp4')

# 直接传入素材路径
seg1 = draft.VideoSegment(video_path, trange_seconds(0, duration=4))  # 截取素材的前4秒

# 方式二：传统构造
mat = draft.VideoMaterial(video_path)  # 先创建素材实例
seg2 = draft.VideoSegment(mat, trange_seconds(0, duration=4))  # 再传入片段构造函数

# 视频素材长度为 5s
print("Video material length: %f s" % (mat.duration / SEC))

# 以下部分讲解素材的时间截取与变速
# 不指定source_timerange，则自动从头截取素材等长片段
seg11 = draft.VideoSegment(video_path, trange_seconds(0, duration=4))              # 自动截取素材的前4秒
seg2  = draft.VideoSegment(video_path, trange_seconds(0, duration=4), speed=1.25)  # 自动截取素材的前4*1.25=5秒
seg4  = draft.VideoSegment(video_path, trange_seconds(0, duration=3), speed=3.0)   # 截取前3*3.0=9秒，素材不够长故报错

# 指定source_timerange，则截取素材的指定片段，自动设置速度
seg12 = draft.VideoSegment(video_path, trange_seconds(4, duration=1),
                            source_timerange=trange_seconds(0, duration=4))  # 将素材在1s内放完，速度自动设置为4.0

# 同时指定source_timerange和speed，则截取素材的指定片段，并根据播放速度覆盖target_timerange的duration
# 保留"66666h"作为字符串形式的占位时长，实际时长会被speed覆盖
seg3  = draft.VideoSegment(video_path, trange("1s", "66666h"),
                            source_timerange=trange_seconds(0, duration=5),
                            speed=2.0) # 将长5s的素材按2倍速放完，target_timerange的duration自动设为2.5s

# 将片段加入轨道
script.add_segment(seg11, "1").add_segment(seg12, "1")
script.add_segment(seg2, "2")
script.add_segment(seg3, "3")

# 保存草稿
script.dump("*你的草稿工程文件夹*/draft_info.json")
```

#### 多轨道操作

`ScriptFile` 当前提供两组明确的建轨接口：

- `append_track(...)` / `append_tracks(...)`：放到当前最上层
- `insert_track(...)` / `insert_tracks(...)`：放到某条轨道上方/下方，或指定层级下标

例如：

```python
background_ref = script.append_track(draft.TrackSpec(draft.TrackType.video, "背景"))
script.insert_track(
    draft.TrackSpec(draft.TrackType.video, "前景"),
    over_track=background_ref,
)
```

其中：

- `over_track=...` 表示插入到指定轨道上方，也就是更靠前景
- `under_track=...` 表示插入到指定轨道下方，也就是更靠背景
- `at_index=0` 表示最底层，`at_index=len(当前轨道数)` 表示最上层
- `insert_tracks([...])` 会将输入列表视为一个顺序块整体插入
- 不再通过 `relative_index` / `absolute_index` 额外表达层级

一旦创建了多个同类轨道，则在添加片段时必须指定目标轨道，例如：

```python
script.add_segment(video_segment, "背景")
```

#### 复合片段

复合片段将多个片段或完整子草稿作为一个视频片段加入时间线。
使用 `ScriptFile.compose_segments()` 组合新建视频轨道上的连续片段下标，保留内部间隙和外部转场：

```python
combined = script.compose_segments("视频轨道", [0, 1], name="开场组合")
```

也可以用 `CombinationMaterial` 包装完整子草稿，包括其中的字幕、音频和多个轨道：

```python
material = draft.CombinationMaterial(
    child_script, name="子项目", duration=child_script.duration,
    width=child_script.width, height=child_script.height,
)
segment = draft.VideoSegment(material)
script.add_segment(segment, "视频轨道")
```

`compose_segments` 处理当前新建的视频轨道；模板导入轨道使用其原有编辑接口。
复合素材复制嵌套草稿及引用，素材内联和路径映射递归处理嵌套媒体与字体。
美颜和肤色应设置在复合片段内部的原始视频上。

### 视频整体调节

每个视频片段都可以单独设置旋转、翻转、缩放、透明度和位移等属性，这些设置通过`VideoSegment`构造函数中的`clip_settings`参数传入
> **说明：** 关键帧的优先级高于整体调节，故前者会覆盖后者的相应设置

下方的例子将创建一个视频片段，并设置其不透明度为0.5、打开水平翻转：

```python
from pyJianYingDraft import ClipSettings
video_segment = draft.VideoSegment(video_material,
                                   draft.Timerange(0, video_material.duration),      # 与素材等长
                                   clip_settings=ClipSettings(alpha=0.5,             # 不透明度为0.5
                                                              flip_horizontal=True)  # 打开水平翻转
                                    )
```

更具体的参数说明可参见`ClipSettings`的构造函数。

### 关键帧

关键帧是吸附在**片段**上的“时刻-数值”对，所以创建关键帧只需要在`add_keyframe`方法中指定**相对片段头部的**时刻、数值以及控制的属性即可。
> **说明：** 目前不支持设置特效或滤镜参数的关键帧

下方的例子尝试使用两个不透明度关键帧模拟视频的淡出效果：

```python
import os
import pyJianYingDraft as draft
from pyJianYingDraft import KeyframeProperty, SEC

# 假定已有草稿文件script（参见“快速上手”），创建视频轨道
script.append_track(draft.TrackSpec(draft.TrackType.video))
tutorial_asset_dir = os.path.join(os.path.dirname(__file__), 'readme_assets', 'tutorial')

# 创建视频片段
video_material = draft.VideoMaterial(os.path.join(tutorial_asset_dir, 'video.mp4'))
video_segment = draft.VideoSegment(video_material,
                                   draft.Timerange(0, video_material.duration)) # 与素材等长

# 添加两个不透明度关键帧形成1s的淡出效果
video_segment.add_keyframe(KeyframeProperty.alpha, video_segment.duration - SEC, 1.0) # 结束前1s完全不透明
video_segment.add_keyframe(KeyframeProperty.alpha, video_segment.duration, 0.0) # 片段结束时完全透明

# 添加片段到轨道
script.add_segment(video_segment)

# 保存草稿
script.dump("*你的草稿工程文件夹*/draft_info.json")
```

除了`alpha`外，`KeyframeProperty`中还有平移、旋转、缩放、音量、饱和度等属性，它们都可以设置关键帧。
文本和贴纸片段的关键帧也可以用相同方法进行设置，但注意它们只支持位置和大小相关的那些属性。

对音频片段，目前只能设置音量的关键帧，此时你不需要指定`KeyframeProperty`

```python
audio_segment: draft.AudioSegment
audio_segment.add_keyframe("0s", 0.6) # 片段开始时的音量为60%
```

### 音频淡入淡出

音频淡入淡出效果可以为音频片段和带音轨的视频片段添加平滑的音量过渡。使用`add_fade()`方法即可实现：

```python
import pyJianYingDraft as draft
from pyJianYingDraft import trange_seconds

# 为音频片段添加淡入淡出
audio_segment = draft.AudioSegment("audio.mp3", trange_seconds(0, duration=10))
audio_segment.add_fade("1s", "2s")  # 1秒淡入，2秒淡出

# 为带音轨的视频片段添加淡入淡出
video_segment = draft.VideoSegment("video_with_audio.mp4", trange_seconds(0, duration=10))
video_segment.add_fade("1.5s", "1.5s")  # 1.5秒淡入，1.5秒淡出
```

其中：

- `add_fade()`方法接受两个参数：淡入时长和淡出时长
- 对于视频片段，淡入淡出效果仅对有音轨的视频有效
- 每个片段只能添加一次淡入淡出效果，重复调用会抛出`ValueError`

### 云端音乐

本仓扩展。除本地音频外，也可使用剪映云端曲库中的音乐作为背景音频。草稿记录曲库音乐 ID，由剪映打开时在线解析；

示例：

```python
import pyJianYingDraft as draft
from pyJianYingDraft import trange

# 云端音乐：推荐通过库内枚举构造（对应草稿中 type 为 "music" 的音频素材），
# 素材名称与时长自动取自库内元数据，剪映打开草稿时按 id 在线解析
music = draft.CloudMusicMaterial(draft.CloudMusicType.冬日浪漫情歌)

# 也可按标题查找（忽略大小写、空格和下划线，优先匹配原始标题）
# music = draft.CloudMusicMaterial(draft.CloudMusicType.from_name("More of My Time (Lofi)"))

# 已知音乐 id 时也可手动构造（需显式指定名称与时长）
# music = draft.CloudMusicMaterial("7390325771814386440", "晚风", "1m30s")

script.append_tracks([
    draft.TrackSpec(draft.TrackType.audio, "bgm"),
])
script.add_segment(draft.AudioSegment(music, trange("0s", "60s")), "bgm")

script.dump("*你的草稿工程文件夹*/draft_content.json")
```

### 蒙版

> **状态：** 蒙版为上游基础能力，本仓另有文字蒙版等扩展。已合入上游 0.3.1 修复，当前实现仍待实机验证；剪映 5.9 的既有通过记录见功能清单。

调用 `VideoSegment.add_mask()` 添加蒙版：

```python
from pyJianYingDraft import MaskType

# 添加一个线性蒙版，中心点在素材的(100, 0)像素处，顺时针旋转45度
video_segment1.add_mask(MaskType.线性, center_x=100, rotation=45)
# 添加一个圆形蒙版，直径占素材的50%
video_segment2.add_mask(MaskType.圆形, size=0.5)
```

其中：

- `MaskType`保存了剪映自带的蒙版类型
- `center_x`和`center_y`参数表示蒙版中心点的坐标，与剪映中意义一致
- `rotation`、`feather`、`round_corner`分别表示旋转、羽化、圆角参数，与剪映中意义一致
- `size`参数表示蒙版的”主要尺寸”（镜面的可视部分高度/圆形直径/爱心高度等）占素材的比例

更具体的参数说明请参见`add_mask`方法的注释。

### 色度抠图

色度抠图用于对视频片段做绿幕/色键抠图，调用`VideoSegment`的`add_chroma`方法即可：

```python
video_segment.add_chroma(
    color="#E2ECD0FF",
    intensity=20,
    shadow=0,
    edge_smooth=0,
    spill=0,
)
```

其中：

- `color`参数表示抠图关键色，格式为`#RRGGBBAA`
- `intensity`、`shadow`、`edge_smooth`和`spill`参数的取值范围均为`0~100`，与剪映中的含义一致

### 智能抠像草稿

调用 `VideoSegment.add_smart_matting()` 为视频或复合片段写入智能人像抠像设置，
应在片段加入轨道前完成：

```python
segment = draft.VideoSegment(video_material)
segment.add_smart_matting()
script.add_segment(segment, "视频轨道")
```

智能抠像默认不携带旧缓存。复用缓存需明确指定
`add_smart_matting(path=..., reuse_cache=True)`；
`VideoMaterialMatting.clone()` 默认清除缓存，显式 `reuse_cache=True` 才保留。
抠像片段使用独立素材引用，避免影响同源视频的其他片段。

### 视频混合模式

混合模式用于控制视频片段与下层内容的混合方式，实现正片叠底、滤色、叠加等效果。

混合模式需要至少两个视频轨道：基础轨道和位于其上方的叠加轨道。可通过追加、插入轨道来控制顺序。

使用`VideoSegment.set_mix_mode()`方法为视频片段设置混合模式：

同一片段的 `mix_mode` 属性只保存一个当前混合模式；重复调用时，以最后一次设置为准，素材 ID 保持不变。首次设置应在片段加入草稿前完成；已设置模式并加入草稿后，再次调用也会更新已登记的素材。

```python
from pyJianYingDraft import MixModeType, trange_seconds

# 创建两个视频轨道，明确层次关系
script.append_tracks([
    draft.TrackSpec(draft.TrackType.video, "base"),
    draft.TrackSpec(draft.TrackType.video, "overlay"),
])

# 基础视频片段
base_video = draft.VideoSegment("base.mp4", trange_seconds(0, duration=10))
script.add_segment(base_video, track="base")

# 叠加视频片段，使用”滤色”混合模式
overlay_video = draft.VideoSegment("overlay.mp4", trange_seconds(0, duration=10))
overlay_video.set_mix_mode(MixModeType.滤色)
script.add_segment(overlay_video, track="overlay")
```

`MixModeType`支持以下10种混合模式：

- `正片叠底`、`颜色减淡`、`颜色加深`、`线性加深`
- `柔光`、`强光`、`滤色`、`叠加`
- `变亮`、`变暗`

### 特效、动画和滤镜

#### 特效类型

目前支持的**特效**类型由以下枚举类定义：

- 音频：`AudioSceneEffectType`（场景音）、`ToneEffectType`（音色）、`SpeechToSongType`（声音成曲，**5.9下不生效**）
- 视频：`VideoSceneEffectType`（画面特效）、`VideoCharacterEffectType`（人物特效）
- 美颜：`BeautyType`（皮肤管理）、`SkinToneType`（肤色）

目前支持的**动画**类型由以下枚举类定义：

- 视频：`IntroType`（入场）, `OutroType`（出场）, `GroupAnimationType`（组合动画）
- 文本：`TextIntro`（入场）、`TextOutro`（出场）, `TextLoopAnim`（循环动画）

**滤镜**类型则保存在`FilterType`中，仅对视频片段有效。

上述枚举类中的成员（通常）直接**以特效或滤镜的名字命名**，并注释了相应参数，例如：

![特效类型](readme_assets/片段特效_annotation.jpg)

你也可以使用`from_name`方法来获取特定的成员，其忽略大小写、空格和下划线，例如：

```python
assert VideoSceneEffectType.from_name("__全息 扫描__") == VideoSceneEffectType.全息扫描
```

#### 添加片段特效

添加特效使用的方法是`segment.add_effect()`，它接受特效类型和一个参数数组，参数数组的顺序**与特效类型注释中的参数顺序一致**，但**不一定与剪映内的参数顺序一致**。

下方的例子为视频片段添加一个`全息扫描`特效，并且指定其`氛围`参数为（剪映中的）100，其余参数默认：

```python
from pyJianYingDraft import VideoSceneEffectType

video_segment.add_effect(VideoSceneEffectType.全息扫描,
                         [None, None, 100.0]) # 不设置前两个参数, 第三个参数（氛围）为100，其余参数也不设置
```

音频片段的特效添加方法与视频片段相似。

其中：

- `AudioSceneEffectType`（场景音）和 `ToneEffectType`（音色）按最小草稿结构导出；已有实测记录显示，在剪映 5.9 与 10.8 中均可生效。
- `SpeechToSongType`（声音成曲）的效果与剪映版本相关。已有实测记录显示，剪映 5.9 可能识别该效果但不生效，剪映 10.8 中可生效。

例如，音色和声音成曲均通过音频片段的`add_effect()`添加：

```python
from pyJianYingDraft import ToneEffectType, SpeechToSongType

audio_segment.add_effect(ToneEffectType.猴哥)
audio_segment.add_effect(SpeechToSongType.Lofi)
```

#### 添加片段滤镜

滤镜的添加方法与特效类似，其使用的是`VideoSegment.add_filter()`方法。
与特效不同的是，滤镜只支持一个“滤镜强度”参数，且仅当所选滤镜能够调节强度时有效。

```python
from pyJianYingDraft import FilterType

video_segment1.add_filter(FilterType.原生肤, 10)  # 设置"原生肤"强度为10
video_segment2.add_filter(FilterType.冰雪世界, 50)  # 设置"冰雪世界"强度为50
```

#### 添加片段美颜

本仓扩展。美颜与肤色使用`VideoSegment.add_beauty()`或`VideoSegment.set_skin_tone()`添加到视频片段上，强度参数范围为 0~100。连续设置肤色时，后一次设置会替换前一次肤色效果。

```python
from pyJianYingDraft import BeautyType, SkinToneType

video_segment.add_beauty(BeautyType.磨皮, 42)
video_segment.add_beauty(BeautyType.美白, 31)
video_segment.add_beauty(BeautyType.匀肤, 39)
video_segment.add_beauty(BeautyType.清晰, 0)
video_segment.set_skin_tone(SkinToneType.粉白, intensity=60)
```

#### 独立轨道上的特效和滤镜

除了为视频片段添加特效和滤镜外，你还可以创建独立的特效轨道和滤镜轨道，并在其上添加特效和滤镜片段。

首先使用`append_track(...)`或`append_tracks(...)`创建特效轨道或滤镜轨道。若需要插入到特定位置请参考[多轨道操作](#多轨道操作)

```python
script.append_tracks([
    draft.TrackSpec(draft.TrackType.effect, "my_effect"),
    draft.TrackSpec(draft.TrackType.filter, "my_filter"),
])
```

接下来便可使用`add_effect`和`add_filter`方法向这些轨道添加片段：

```python
from pyJianYingDraft import VideoSceneEffectType, FilterType, trange, trange_seconds

# 在特效轨道上添加一个"胶片闪切"特效，持续5秒，并设置其参数
script.add_effect(VideoSceneEffectType.胶片闪切, trange_seconds(0, duration=5),
                  track_name="my_effect",  # 当特效轨道只有一条时可省略
                  params=[50, None, 80])  # 设置速度为50，保持强度默认(100)，设置纹理为80

# 在滤镜轨道上添加一个"哈苏蓝"滤镜，持续整个视频，强度为70
# script.duration是内部微秒值，直接使用trange
script.add_filter(FilterType.哈苏蓝, trange(0, script.duration),
                  track_name="my_filter",  # 当滤镜轨道只有一条时可省略
                  intensity=70)
```

#### 添加片段动画

添加动画使用的方法是`segment.add_animation()`，其仅接收一个动画类型作为参数，动画的持续时间由其默认值决定。若需要添加多个动画，可对同一个片段调用多次该方法。

> **说明：** 为**文本片段**同时设置循环动画和入出场动画时, 请**先添加出入场动画再添加循环动画**

以下是为一个文本片段添加三种动画的例子：

```python
from pyJianYingDraft import TextIntro, TextOutro, TextLoopAnim

text_seg.add_animation(TextIntro.复古打字机).add_animation(TextOutro.弹簧)
text_seg.add_animation(TextLoopAnim.色差故障)  # 注意：循环动画必须在出入场动画之后添加
```

### 文本及字幕

#### 添加文本

添加文本与添加视频/音频片段类似，只需创建`TextSegment`对象并利用`add_segment`添加到`ScriptFile`中即可。
其**字体**、**文字样式**及**图像调节**设置可分别通过`font`, `style`和`clip_settings`参数设置。

例如：

```python
import pyJianYingDraft as draft
from pyJianYingDraft import FontType, TextStyle, ClipSettings, trange_seconds

# 带下划线、位置及大小类似字幕的浅蓝色文本
seg1 = draft.TextSegment("Subtitle", trange_seconds(0, duration=10),
                          font=FontType.文轩体,
                          style=TextStyle(size=5.0, color=(0.7, 0.7, 1.0), underline=True, align=1),
                          clip_settings=ClipSettings(transform_y=-0.8))
```

本仓扩展 `font_path` 参数，用于记录本机字体文件路径。该参数写入字幕顶层元数据，不替代 `font` 的字体类型设置；从模板创建文本片段时也会保留该路径。实际字体显示仍需在目标剪映版本中确认：

```python
seg2 = draft.TextSegment(
    "使用本机字体文件的文本",
    trange_seconds(0, duration=10),
    font_path=r"C:\\Windows\\Fonts\\msyh.ttc",
    style=TextStyle(size=5.0),
)
```

更具体的参数说明可参见`TextSegment`、`TextStyle`和`ClipSettings`的构造函数。

#### 文本气泡与花字

气泡与花字为上游基础能力；本仓增强了枚举元数据和素材引用处理。添加后会同时写入文字片段的引用和草稿素材列表。

```python
from pyJianYingDraft import TextBubbleType, TextEffectType

text_segment.add_bubble(TextBubbleType.标题58)
text_segment.add_effect(TextEffectType.拼贴浅红)
```

#### 文本自动换行

文本片段支持自动换行功能，可以通过`TextStyle`的`auto_wrapping`和`max_line_width`参数来控制：

```python
# 启用自动换行，设置最大行宽为屏幕宽度的70%
seg2 = draft.TextSegment("这是一段很长的文本内容，当超过设定的最大行宽时会自动换行显示",
                          trange_seconds(0, duration=10),
                          font=FontType.文轩体,
                          style=TextStyle(size=5.0,
                                          auto_wrapping=True,      # 启用自动换行
                                          max_line_width=0.7))     # 最大行宽占屏幕70%
```

#### 逐字样式（富文本）

本仓扩展。可以通过`TextSegment.set_style_ranges_by_chars()`为每个字符指定样式，`None`表示继承默认样式。设置后导出会标记为富文本（`is_rich_text`）；也可以传入`effects`或`fonts`列表，为每个字符指定花字或字体效果。

例如：交替颜色的逐字样式。

```python
from pyJianYingDraft import FontType, TextStyle, ClipSettings

text_segment = draft.TextSegment(
    "测试中文字幕",
    trange("0s", "3s"),
    font=FontType.文轩体,
    style=TextStyle(size=5.0, align=1),
    clip_settings=ClipSettings(transform_y=-0.8),
)

alt_style = TextStyle(
    size=text_segment.style.size,
    bold=text_segment.style.bold,
    italic=text_segment.style.italic,
    underline=text_segment.style.underline,
    color=(1.0, 0.4, 0.0),
    alpha=text_segment.style.alpha,
    align=text_segment.style.align,
    vertical=text_segment.style.vertical,
    letter_spacing=text_segment.style.letter_spacing,
    line_spacing=text_segment.style.line_spacing,
    auto_wrapping=text_segment.style.auto_wrapping,
    max_line_width=text_segment.style.max_line_width,
)
styles = [alt_style if index % 2 == 0 else None for index in range(len(text_segment.text))]
text_segment.set_style_ranges_by_chars(styles=styles)
```

#### 导入字幕

> **说明：** 目前只支持导入**SRT格式**的字幕文件

导入字幕本质上是根据每条字幕的时间戳及内容创建一系列文本，并添加到轨道中。这一过程通过`ScriptFile.import_srt`来实现。
导入的字幕默认启用自动换行功能。

例如：

```python
import pyJianYingDraft as draft

# 假定已有草稿文件script（参见“快速上手”）

# 将字幕导入到名为"subtitle"的轨道中，若轨道不存在将自动创建
# 不指定style和clip_settings，则默认模拟剪映导入字幕时的样式
script.import_srt("subtitle.srt", track_name="subtitle", time_offset="1.5s")  # 字幕整体后移1.5秒

# 可以利用`text_style`和`clip_settings`参数对字幕的样式进行调整, 上述参数的意义与`TextSegment()`中的相同
script.import_srt("subtitle.srt", track_name="subtitle",
                  text_style=draft.TextStyle(size=10.0, color=(1.0, 0.0, 0.0)),
                  clip_settings=draft.ClipSettings(transform_y=0.8))  # 将字幕放置在屏幕上方

# 如果需要更复杂的样式或希望为字幕应用动画，可以为`style_reference`参数传入一个`TextSegment`对象作为样式参考（忽略其文本和片段长度设置）
# 注意动画时间不会根据字幕片段长度进行调节，故当字幕片段过短时可能出现奇怪的效果
script.import_srt("subtitle.srt", track_name="subtitle", style_reference=seg1)  # 以上一节“添加文本”中的文本作为参考

# 默认不会采用`style_reference`片段中的`clip_settings`设置，如果需要的话请显式传入`clip_settings=None`
script.import_srt("subtitle.srt", track_name="subtitle", style_reference=seg1, clip_settings=None)  # 相当于clip_settings=seg1.clip_settings
```
