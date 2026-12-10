# 导入模块
import os
import pyJianYingDraft as draft
from pyJianYingDraft import IntroType, TransitionType, trange, trange_seconds, tim

# 设置草稿文件夹
draft_folder = draft.DraftFolder(r"<你的草稿文件夹>")
# 如果需要显式指定剪映 User Data 路径，可以改为：
# draft_folder = draft.DraftFolder(
#     r"<你的草稿文件夹>",
#     user_data_path=r"<你的 User Data 文件夹>",
# )

tutorial_asset_dir = os.path.join(
    os.path.dirname(__file__), "readme_assets", "tutorial"
)
assert os.path.exists(
    tutorial_asset_dir
), f"未找到例程素材文件夹{os.path.abspath(tutorial_asset_dir)}"

# 创建剪映草稿
script = draft_folder.create_draft(
    "demo", 1920, 1080, maintrack_adsorb=False, allow_replace=True
)  # 1920x1080分辨率

# 按从背景到前景的顺序创建轨道；append_tracks 遵循“后来居上”
bgm_ref, main_video_ref, caption_ref = script.append_tracks(
    [
        draft.TrackSpec(
            draft.TrackType.audio, "bgm"
        ),  # 音频不参与视觉前后景，但也按追加顺序创建
        draft.TrackSpec(draft.TrackType.video, "main_video"),
        draft.TrackSpec(draft.TrackType.text, "caption"),
    ]
)

# 创建音频片段
audio_segment = draft.AudioSegment(
    os.path.join(tutorial_asset_dir, "audio.mp3"),
    trange_seconds(0, duration=5),  # 片段将位于轨道上的0s-5s
    volume=0.6,
)  # 音量设置为60%(-4.4dB)
audio_segment.add_fade("1s", "0s")  # 增加一个1s的淡入
audio_segment.add_effect(draft.ToneEffectType.猴哥)  # 使用猴哥音色

# 创建云端音乐片段（剪映曲库素材，无需本地文件）
cloud_bgm = draft.CloudMusicMaterial(
    draft.CloudMusicType.冬日浪漫情歌
)  # 通过曲库枚举构造，名称与时长自动取自库内元数据
# 若已知音乐id，也可手动构造：draft.CloudMusicMaterial("<音乐id>", "名称", "1m")
cloud_bgm_segment = draft.AudioSegment(
    cloud_bgm, trange(audio_segment.end, "10s"), volume=0.8  # 紧跟本地音频，持续10s
)
cloud_bgm_segment.add_fade("0s", "2s")  # 增加一个2s的淡出

# 创建视频片段
video_segment = draft.VideoSegment(
    os.path.join(tutorial_asset_dir, "video.mp4"), trange_seconds(0, duration=4.2)
)  # 片段位于0s-4.2s，截取素材前4.2s内容
video_segment.add_animation(IntroType.斜切)  # 添加一个入场动画"斜切"

# 创建贴纸片段，由于需要读取素材长度，先创建素材实例
gif_material = draft.VideoMaterial(os.path.join(tutorial_asset_dir, "sticker.gif"))
# video_segment.end和gif_material.duration均为内部微秒值，直接使用trange
gif_segment = draft.VideoSegment(
    gif_material, trange(video_segment.end, gif_material.duration)
)  # 紧跟上一片段，长度与gif一致
gif_segment.add_background_filling(
    "blur", 0.0625
)  # 添加一个模糊背景填充效果, 模糊程度等同于剪映中第一档

# 为二者添加一个转场
video_segment.add_transition(
    TransitionType.信号故障
)  # 注意转场添加在“前一个”视频片段上

# 将上述片段添加到对应轨道中
script.add_segment(audio_segment, track=bgm_ref)
script.add_segment(cloud_bgm_segment, track=bgm_ref)
script.add_segment(video_segment, track=main_video_ref)
script.add_segment(gif_segment, track=main_video_ref)

# 创建一个带气泡效果的文本片段并添加到轨道中
text_segment = draft.TextSegment(
    "据说pyJianYingDraft效果还不错?",
    video_segment.target_timerange,  # 文本片段的首尾与主视频片段一致
    font=draft.FontType.文轩体,  # 设置字体为文轩体
    style=draft.TextStyle(color=(1.0, 1.0, 0.0)),  # 字体颜色为黄色（实际上被花字覆盖）
    clip_settings=draft.ClipSettings(transform_y=-0.8),  # 位置在屏幕下方
)
text_segment.add_animation(
    draft.TextOutro.故障闪动, duration=tim("1s")
)  # 添加出场动画“故障闪动”, 设置时长为1s
text_segment.add_bubble(draft.TextBubbleType.标题58)  # 添加文本气泡效果
text_segment.add_effect(draft.TextEffectType.拼贴浅红)  # 添加花字效果

# 逐字样式示例：交替颜色（花字仍会覆盖文字的最终视觉样式）
alt_style = draft.TextStyle(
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
styles = [
    alt_style if index % 2 == 0 else None for index in range(len(text_segment.text))
]
text_segment.set_style_ranges_by_chars(styles=styles)
script.add_segment(text_segment, track=caption_ref)  # 加到caption轨道中

# 在原有演示结束后，依次演示复合片段、子草稿素材和智能抠像。
# 每段4秒；字幕标明当前效果，抠像片段使用紫色背景方便观察人物边缘。
feature_start = script.duration
feature_material = draft.VideoMaterial(os.path.join(tutorial_asset_dir, "video.mp4"))
compound_ref = script.insert_track(
    draft.TrackSpec(draft.TrackType.video, "compound_demo"),
    under_track=caption_ref,
)

# 1. 将同一轨道上的两个连续片段组合为一个复合片段，保留内部转场。
compound_first = draft.VideoSegment(
    feature_material,
    trange(feature_start, "2s"),
    source_timerange=trange_seconds(0, duration=2),
)
compound_first.add_transition(TransitionType.信号故障, duration="0.5s")
compound_second = draft.VideoSegment(
    feature_material,
    trange(feature_start + tim("2s"), "2s"),
    source_timerange=trange_seconds(2, duration=2),
)
script.add_segment(compound_first, track=compound_ref)
script.add_segment(compound_second, track=compound_ref)
compound_segment = script.compose_segments(
    compound_ref.name, [0, 1], name="两个视频与内部转场"
)

# 2. 将含视频、音频和字幕的完整子草稿包装成复合素材。
# 在剪映中进入此复合片段，应能看到并编辑内部的三个轨道。
child_script = draft.ScriptFile(1920, 1080, 30, False)
child_video_ref, child_audio_ref, child_text_ref = child_script.append_tracks(
    [
        draft.TrackSpec(draft.TrackType.video, "子草稿视频"),
        draft.TrackSpec(draft.TrackType.audio, "子草稿音频"),
        draft.TrackSpec(draft.TrackType.text, "子草稿字幕"),
    ]
)
child_script.add_segment(
    draft.VideoSegment(feature_material, trange_seconds(0, duration=4), volume=0),
    track=child_video_ref,
)
child_script.add_segment(
    draft.AudioSegment(
        os.path.join(tutorial_asset_dir, "audio.mp3"),
        trange_seconds(0, duration=4),
        volume=0.6,
    ),
    track=child_audio_ref,
)
child_script.add_segment(
    draft.TextSegment(
        "这行字幕和音频都在复合素材内部",
        trange_seconds(0, duration=4),
        style=draft.TextStyle(size=7.0, color=(1.0, 1.0, 0.0)),
        clip_settings=draft.ClipSettings(transform_y=-0.7),
    ),
    track=child_text_ref,
)
child_material = draft.CombinationMaterial(
    child_script,
    name="视频、音频和字幕子草稿",
    duration=child_script.duration,
    width=child_script.width,
    height=child_script.height,
)
script.add_segment(
    draft.VideoSegment(child_material, trange(feature_start + tim("4s"), "4s")),
    track=compound_ref,
)

# 3. 使用相同素材依次展示原片、普通视频抠像和复合片段抠像。
# add_smart_matting 必须在 add_segment 前调用；不复用旧缓存，等待剪映处理。
for offset, material, enable_matting in [
    (8, feature_material, False),
    (12, feature_material, True),
    (16, compound_segment.material_instance, True),
]:
    preview_segment = draft.VideoSegment(
        material,
        trange(feature_start + tim(f"{offset}s"), "4s"),
        volume=0,
        clip_settings=draft.ClipSettings(scale_x=0.85, scale_y=0.85),
    )
    if enable_matting:
        preview_segment.add_smart_matting()
    # 背景填充需要放在底层视频轨道，因此这里使用已有的 main_video。
    preview_segment.add_background_filling("color", color="#7030A0FF")
    script.add_segment(preview_segment, track=main_video_ref)

for offset, title in [
    (0, "复合片段：两个视频与内部转场"),
    (4, "复合素材：内部包含视频、音频和字幕"),
    (8, "对照原片：未启用抠像"),
    (12, "智能抠像：普通视频"),
    (16, "智能抠像：复合片段"),
]:
    script.add_segment(
        draft.TextSegment(
            title,
            trange(feature_start + tim(f"{offset}s"), "4s"),
            style=draft.TextStyle(size=6.0, bold=True, color=(1.0, 1.0, 0.0)),
            clip_settings=draft.ClipSettings(transform_y=0.8),
        ),
        track=caption_ref,
    )

# 保存草稿
script.save()

# 如需把新草稿在首存后立即移入逻辑文件夹，可参考：
# draft_folder.create_folder("示例文件夹")
# draft_folder.create_folder("示例文件夹/嵌套")
# draft_folder.move_draft_to_folder("demo", "示例文件夹/嵌套")

# 如需把草稿移回顶层视图，可参考：
# draft_folder.move_draft_to_root("demo")

# 删除逻辑文件夹。
# `move_drafts_to_root` 会先把该子树中的草稿映射移回顶层，再删除整棵文件夹子树。
# draft_folder.remove_folder("示例文件夹", on_non_empty="move_drafts_to_root")

# 如果你确认要连同子树内草稿的物理目录一起删除，可改用：
# draft_folder.remove_folder("示例文件夹", on_non_empty="delete_drafts")
