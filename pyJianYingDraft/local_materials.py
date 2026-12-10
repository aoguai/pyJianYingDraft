import os
import json
import uuid
import pymediainfo
from copy import deepcopy

from typing import Optional, Literal
from typing import List
from typing import Dict, Any


DEFAULT_VIDEO_CHECK_FLAG = 63487
BEAUTY_ENABLED_CHECK_FLAG_MASK = 0x01000000


def _coerce_numeric(value: object, *, field_name: str) -> float:
    """将 MediaInfo 返回的数值字段统一转换为 float"""
    if value is None:
        raise ValueError(f"媒体字段 '{field_name}' 为空")
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        stripped = value.strip()
        if not stripped:
            raise ValueError(f"媒体字段 '{field_name}' 为空字符串")
        return float(stripped)
    raise TypeError(f"媒体字段 '{field_name}' 的类型不受支持: {type(value)}")


def _coerce_int(value: object, *, field_name: str) -> int:
    """将 MediaInfo 返回的整数字段统一转换为 int"""
    return int(round(_coerce_numeric(value, field_name=field_name)))


def _pick_first_numeric(*candidates: object, field_name: str) -> float:
    """按顺序选择第一个可转为数值的字段"""
    last_error: Optional[Exception] = None
    for candidate in candidates:
        if candidate is None:
            continue
        try:
            return _coerce_numeric(candidate, field_name=field_name)
        except (TypeError, ValueError) as exc:
            last_error = exc
    if last_error is not None:
        raise last_error
    raise ValueError(f"媒体字段 '{field_name}' 不存在")

class CropSettings:
    """素材的裁剪设置, 各属性均在0-1之间, 注意素材的坐标原点在左上角"""

    upper_left_x: float
    upper_left_y: float
    upper_right_x: float
    upper_right_y: float
    lower_left_x: float
    lower_left_y: float
    lower_right_x: float
    lower_right_y: float

    def __init__(self, *, upper_left_x: float = 0.0, upper_left_y: float = 0.0,
                 upper_right_x: float = 1.0, upper_right_y: float = 0.0,
                 lower_left_x: float = 0.0, lower_left_y: float = 1.0,
                 lower_right_x: float = 1.0, lower_right_y: float = 1.0):
        """初始化裁剪设置, 默认参数表示不裁剪"""
        self.upper_left_x = upper_left_x
        self.upper_left_y = upper_left_y
        self.upper_right_x = upper_right_x
        self.upper_right_y = upper_right_y
        self.lower_left_x = lower_left_x
        self.lower_left_y = lower_left_y
        self.lower_right_x = lower_right_x
        self.lower_right_y = lower_right_y

    def export_json(self) -> Dict[str, Any]:
        return {
            "upper_left_x": self.upper_left_x,
            "upper_left_y": self.upper_left_y,
            "upper_right_x": self.upper_right_x,
            "upper_right_y": self.upper_right_y,
            "lower_left_x": self.lower_left_x,
            "lower_left_y": self.lower_left_y,
            "lower_right_x": self.lower_right_x,
            "lower_right_y": self.lower_right_y
        }

class VideoMaterialMatting:
    """视频素材的智能抠像设置"""

    flag: int
    """抠像标记, 3 表示智能人像抠像"""
    path: str
    """剪映生成的抠像缓存路径, 新建素材时通常为空"""
    has_use_quick_brush: bool
    has_use_quick_eraser: bool
    interactive_time: List[Any]
    strokes: List[Any]

    def __init__(self, flag: int = 3, path: str = "",
                 has_use_quick_brush: bool = False, has_use_quick_eraser: bool = False,
                 interactive_time: Optional[List[Any]] = None, strokes: Optional[List[Any]] = None,
                 *, reuse_cache: bool = False):
        interactive_time = interactive_time if interactive_time is not None else []
        strokes = strokes if strokes is not None else []
        if not reuse_cache and (
            path or has_use_quick_brush or has_use_quick_eraser or interactive_time or strokes
        ):
            raise ValueError("matting cache fields require reuse_cache=True")

        self.flag = flag
        self.path = path
        self.has_use_quick_brush = has_use_quick_brush
        self.has_use_quick_eraser = has_use_quick_eraser
        self.interactive_time = deepcopy(interactive_time)
        self.strokes = deepcopy(strokes)

    def clone(self, *, reuse_cache: bool = False) -> "VideoMaterialMatting":
        """复制抠像设置，默认只保留抠像标记并丢弃剪映缓存状态。"""
        if not reuse_cache:
            return VideoMaterialMatting(flag=self.flag)

        return VideoMaterialMatting(
            flag=self.flag,
            path=self.path,
            has_use_quick_brush=self.has_use_quick_brush,
            has_use_quick_eraser=self.has_use_quick_eraser,
            interactive_time=deepcopy(self.interactive_time),
            strokes=deepcopy(self.strokes),
            reuse_cache=True,
        )

    def export_json(self) -> Dict[str, Any]:
        matting_json = {
            "flag": self.flag,
            "has_use_quick_brush": self.has_use_quick_brush,
            "has_use_quick_eraser": self.has_use_quick_eraser,
            "interactiveTime": self.interactive_time,
            "strokes": self.strokes
        }
        if self.path:
            matting_json["path"] = self.path
        return matting_json

class VideoMaterial:
    """本地视频素材（视频或图片）, 一份素材可以在多个片段中使用"""

    material_id: str
    """素材全局id, 自动生成"""
    local_material_id: str
    """素材本地id, 意义暂不明确"""
    check_flag: int
    """剪映素材检查标志位"""
    material_name: str
    """素材名称"""
    path: str
    """素材文件路径"""
    duration: int
    """素材时长, 单位为微秒"""
    height: int
    """素材高度"""
    width: int
    """素材宽度"""
    crop_settings: CropSettings
    """素材裁剪设置"""
    material_type: Literal["video", "photo"]
    """素材类型: 视频或图片"""
    beauty_face_auto_preset_infos: List[Dict[str, Any]]
    """美颜自动预设识别信息"""
    beauty_face_preset_infos: List[Dict[str, Any]]
    """美颜手动预设识别信息"""
    beauty_body_preset_id: str
    """美体预设id"""
    beauty_body_auto_preset: Optional[Dict[str, Any]]
    """美体自动预设信息"""
    beauty_face_auto_preset: Dict[str, Any]
    """美颜自动预设信息"""
    is_unified_beauty_mode: bool
    """是否启用统一美颜模式"""

    def __init__(self, path: str, material_name: Optional[str] = None, crop_settings: CropSettings = CropSettings()):
        """从指定位置加载视频（或图片）素材

        Args:
            path (`str`): 素材文件路径, 支持mp4, mov, avi等常见视频文件及jpg, jpeg, png等图片文件.
            material_name (`str`, optional): 素材名称, 如果不指定, 默认使用文件名作为素材名称.
            crop_settings (`CropSettings`, optional): 素材裁剪设置, 默认不裁剪.

        Raises:
            `FileNotFoundError`: 素材文件不存在.
            `ValueError`: 不支持的素材文件类型.
        """
        path = os.path.abspath(path)
        postfix = os.path.splitext(path)[1]
        if not os.path.exists(path):
            raise FileNotFoundError(f"找不到 {path}")

        self.material_name = material_name if material_name else os.path.basename(path)
        self.material_id = uuid.uuid4().hex
        self.path = path
        self.crop_settings = crop_settings
        self.local_material_id = ""
        self.matting: Optional[VideoMaterialMatting] = None
        self.check_flag = DEFAULT_VIDEO_CHECK_FLAG
        self.beauty_face_auto_preset_infos = []
        self.beauty_face_preset_infos = []
        self.beauty_body_preset_id = ""
        self.beauty_body_auto_preset = None
        self.beauty_face_auto_preset = self._default_beauty_face_auto_preset()
        self.is_unified_beauty_mode = False

        if not pymediainfo.MediaInfo.can_parse():
            raise ValueError(f"不支持的视频素材类型 '{postfix}'")

        info: pymediainfo.MediaInfo = \
            pymediainfo.MediaInfo.parse(path, mediainfo_options={"File_TestContinuousFileNames": "0"})  # type: ignore
        # 有视频轨道的视为视频素材
        if len(info.video_tracks):
            video_track = info.video_tracks[0]
            general_track = info.general_tracks[0] if len(info.general_tracks) else None
            self.material_type = "video"
            self.duration = int(round(_pick_first_numeric(
                getattr(video_track, "duration", None),
                getattr(general_track, "duration", None) if general_track is not None else None,
                field_name="video duration"
            ) * 1e3))
            self.width = _coerce_int(getattr(video_track, "width", None), field_name="video width")
            self.height = _coerce_int(getattr(video_track, "height", None), field_name="video height")
        # gif文件使用imageio库获取长度
        elif postfix.lower() == ".gif":
            import imageio
            gif = imageio.get_reader(path)

            self.material_type = "video"
            self.duration = int(round(gif.get_meta_data()['duration'] * gif.get_length() * 1e3))
            self.width = _coerce_int(getattr(info.image_tracks[0], "width", None), field_name="gif width")
            self.height = _coerce_int(getattr(info.image_tracks[0], "height", None), field_name="gif height")
            gif.close()
        elif len(info.image_tracks):
            self.material_type = "photo"
            self.duration = 10800000000  # 相当于3h
            self.width = _coerce_int(getattr(info.image_tracks[0], "width", None), field_name="image width")
            self.height = _coerce_int(getattr(info.image_tracks[0], "height", None), field_name="image height")
        else:
            raise ValueError(f"输入的素材文件 {path} 没有视频轨道或图片轨道")

    @staticmethod
    def _default_beauty_face_auto_preset() -> Dict[str, str]:
        return {
            "name": "",
            "preset_id": "",
            "rate_map": "",
            "scene": ""
        }

    @staticmethod
    def _beauty_face_auto_preset_infos() -> List[Dict[str, Any]]:
        return [{
            "face_id": "0",
            "preset_id": "",
            "rate_map": "",
            "resources_id_list": []
        }]

    @staticmethod
    def _beauty_face_preset_infos() -> List[Dict[str, Any]]:
        return [{
            "face_id": "0",
            "preset_id": "b25f28f1-66a5-4287-8fa2-9f0bad093ee8",
            "rate_map": "{\"intensity\":100.0}",
            "resources_id_list": []
        }]

    def enable_beauty_preset_infos(self) -> None:
        """写入剪映识别美颜 figure 素材所需的视频素材侧 preset 信息"""
        self.beauty_face_auto_preset_infos = self._beauty_face_auto_preset_infos()
        self.beauty_face_preset_infos = self._beauty_face_preset_infos()
        # Imported or hand-constructed legacy materials may predate this
        # private field; retain the JSON default instead of rejecting beauty.
        self.check_flag = getattr(self, "check_flag", DEFAULT_VIDEO_CHECK_FLAG) | BEAUTY_ENABLED_CHECK_FLAG_MASK

    def export_json(self) -> Dict[str, Any]:
        video_material_json = {
            "audio_fade": None,
            "beauty_body_auto_preset": getattr(self, "beauty_body_auto_preset", None),
            "beauty_body_preset_id": getattr(self, "beauty_body_preset_id", ""),
            "beauty_face_auto_preset": getattr(
                self, "beauty_face_auto_preset", self._default_beauty_face_auto_preset()
            ),
            "beauty_face_auto_preset_infos": getattr(self, "beauty_face_auto_preset_infos", []),
            "beauty_face_preset_infos": getattr(self, "beauty_face_preset_infos", []),
            "category_id": "",
            "category_name": "local",
            "check_flag": getattr(self, "check_flag", DEFAULT_VIDEO_CHECK_FLAG),
            "crop": self.crop_settings.export_json(),
            "crop_ratio": "free",
            "crop_scale": 1.0,
            "duration": self.duration,
            "height": self.height,
            "id": self.material_id,
            "is_unified_beauty_mode": getattr(self, "is_unified_beauty_mode", False),
            "local_material_id": self.local_material_id,
            "material_id": self.material_id,
            "material_name": self.material_name,
            "media_path": "",
            "path": self.path,
            "type": self.material_type,
            "width": self.width
        }
        if getattr(self, "matting", None) is not None:
            video_material_json["matting"] = self.matting.export_json()
        return video_material_json

class CombinationMaterial:
    """复合片段素材, 对应剪映草稿中的 ``materials.drafts``。

    复合片段在时间线上仍由 ``VideoSegment`` 承载。剪映格式还要求
    ``materials.videos`` 中存在一个外层占位视频素材, 该占位 JSON 由
    本类的 ``export_video_json`` 生成, 但不作为独立素材类型暴露。
    """

    id: str
    """复合片段素材 ID, 写入 ``materials.drafts[].id``。"""
    combination_id: str
    """剪映组合 ID, 写入 ``materials.drafts[].combination_id``。"""
    material_id: str
    """外层 ``VideoSegment.material_id`` 引用的占位视频素材 ID。"""
    material_name: str
    """复合片段名称。"""
    duration: int
    """复合片段时长, 单位为微秒。"""
    width: int
    height: int
    matting: Optional[VideoMaterialMatting]
    """智能抠像设置, 为空时不启用。"""
    draft: Dict[str, Any]
    """嵌套草稿 JSON。"""

    def __init__(self, draft: Any, *, name: str, duration: int, width: int, height: int,
                 matting: Optional[VideoMaterialMatting] = None, reuse_matting_cache: bool = False):
        if duration <= 0 or width <= 0 or height <= 0:
            raise ValueError("duration, width and height must be positive")
        self.id = str(uuid.uuid4()).upper()
        self.combination_id = str(uuid.uuid4()).upper()
        self.material_id = str(uuid.uuid4()).upper()
        self.material_name = name
        self.duration = duration
        self.width = width
        self.height = height
        self.matting = matting.clone(reuse_cache=reuse_matting_cache) if matting is not None else None

        self.canvas_id = str(uuid.uuid4()).upper()
        self.sound_channel_mapping_id = str(uuid.uuid4()).upper()
        self.vocal_separation_id = str(uuid.uuid4()).upper()

        if hasattr(draft, "dumps"):
            self.draft = json.loads(draft.dumps())
        elif isinstance(draft, dict):
            self.draft = deepcopy(draft)
        else:
            raise TypeError("draft must be a ScriptFile-like object or a dict")

    def _export_matting_json(self) -> Dict[str, Any]:
        if self.matting is None:
            return {
                "flag": 0,
                "has_use_quick_brush": False,
                "has_use_quick_eraser": False,
                "interactiveTime": [],
                "path": "",
                "strokes": [],
            }

        matting_json = self.matting.export_json()
        if "path" not in matting_json:
            matting_json["path"] = ""
        return matting_json

    def build_segment_extra_material_refs(self, speed_id: str) -> List[str]:
        """返回外层复合片段需要引用的素材 ID。"""
        return [
            self.id,
            speed_id,
            self.canvas_id,
            self.sound_channel_mapping_id,
            self.vocal_separation_id,
        ]

    def export_json(self) -> Dict[str, Any]:
        """导出到 ``materials.drafts``。"""
        return {
            "category_id": "",
            "category_name": "",
            "combination_id": self.combination_id,
            "draft": deepcopy(self.draft),
            "formula_id": "",
            "id": self.id,
            "name": "",
            "precompile_combination": False,
            "type": "combination",
        }

    def export_video_json(self) -> Dict[str, Any]:
        """导出剪映要求放在 ``materials.videos`` 的外层占位项。"""
        return {
            "aigc_type": "none",
            "audio_fade": None,
            "cartoon_path": "",
            "category_id": "",
            "category_name": "",
            "check_flag": 63487,
            "crop": CropSettings().export_json(),
            "crop_ratio": "free",
            "crop_scale": 1.0,
            "duration": self.duration,
            "extra_type_option": 2,
            "formula_id": "",
            "freeze": None,
            "has_audio": True,
            "height": self.height,
            "id": self.material_id,
            "intensifies_audio_path": "",
            "intensifies_path": "",
            "is_ai_generate_content": False,
            "is_copyright": True,
            "is_text_edit_overdub": False,
            "is_unified_beauty_mode": False,
            "local_id": "",
            "local_material_id": "",
            "material_id": "",
            "material_name": self.material_name,
            "material_url": "",
            "matting": self._export_matting_json(),
            "media_path": "",
            "object_locked": None,
            "origin_material_id": "",
            "path": "",
            "picture_from": "none",
            "picture_set_category_id": "",
            "picture_set_category_name": "",
            "request_id": "",
            "reverse_intensifies_path": "",
            "reverse_path": "",
            "smart_motion": None,
            "source": 0,
            "source_platform": 0,
            "stable": {
                "matrix_path": "",
                "stable_level": 0,
                "time_range": {"duration": 0, "start": 0},
            },
            "team_id": "",
            "type": "video",
            "video_algorithm": {
                "algorithms": [],
                "complement_frame_config": None,
                "deflicker": None,
                "gameplay_configs": [],
                "motion_blur_config": None,
                "noise_reduction": None,
                "path": "",
                "quality_enhance": None,
                "time_range": None,
            },
            "width": self.width,
        }

    def export_canvas_json(self) -> Dict[str, Any]:
        return {
            "album_image": "",
            "blur": 0.0,
            "color": "",
            "id": self.canvas_id,
            "image": "",
            "image_id": "",
            "image_name": "",
            "source_platform": 0,
            "team_id": "",
            "type": "canvas_color",
        }

    def export_sound_channel_mapping_json(self) -> Dict[str, Any]:
        return {
            "audio_channel_mapping": 0,
            "id": self.sound_channel_mapping_id,
            "is_config_open": False,
            "type": "",
        }

    def export_vocal_separation_json(self) -> Dict[str, Any]:
        return {
            "choice": 0,
            "id": self.vocal_separation_id,
            "production_path": "",
            "time_range": None,
            "type": "vocal_separation",
        }

class AudioMaterial:
    """本地音频素材"""

    material_id: str
    """素材全局id, 自动生成"""
    material_name: str
    """素材名称"""
    path: str
    """素材文件路径"""

    duration: int
    """素材时长, 单位为微秒"""

    def __init__(self, path: str, material_name: Optional[str] = None):
        """从指定位置加载音频素材, 注意视频文件不应该作为音频素材使用

        Args:
            path (`str`): 素材文件路径, 支持mp3, wav等常见音频文件.
            material_name (`str`, optional): 素材名称, 如果不指定, 默认使用文件名作为素材名称.

        Raises:
            `FileNotFoundError`: 素材文件不存在.
            `ValueError`: 不支持的素材文件类型.
        """
        path = os.path.abspath(path)
        if not os.path.exists(path):
            raise FileNotFoundError(f"找不到 {path}")

        self.material_name = material_name if material_name else os.path.basename(path)
        self.material_id = uuid.uuid4().hex
        self.path = path

        if not pymediainfo.MediaInfo.can_parse():
            raise ValueError("不支持的音频素材类型 %s" % os.path.splitext(path)[1])
        info: pymediainfo.MediaInfo = pymediainfo.MediaInfo.parse(path)  # type: ignore
        if len(info.video_tracks):
            raise ValueError("音频素材不应包含视频轨道")
        if not len(info.audio_tracks):
            raise ValueError(f"给定的素材文件 {path} 没有音频轨道")
        audio_track = info.audio_tracks[0]
        general_track = info.general_tracks[0] if len(info.general_tracks) else None
        self.duration = int(round(_pick_first_numeric(
            getattr(audio_track, "duration", None),
            getattr(general_track, "duration", None) if general_track is not None else None,
            field_name="audio duration"
        ) * 1e3))

    def export_json(self) -> Dict[str, Any]:
        return {
            "aigc_history_id": "",
            "aigc_item_id": "",
            "app_id": 0,
            "category_id": "",
            "category_name": "local",
            "check_flag": 3,
            "copyright_limit_type": "none",
            "duration": self.duration,
            "effect_id": "",
            "formula_id": "",
            "id": self.material_id,
            "intensifies_path": "",
            "is_ai_clone_tone": False,
            "is_text_edit_overdub": False,
            "is_ugc": False,
            "local_material_id": self.material_id,
            "music_id": self.material_id,
            "name": self.material_name,
            "path": self.path,
            "query": "",
            "resource_id": "",
            "search_id": "",
            "source_from": "",
            "source_platform": 0,
            "team_id": "",
            "text_id": "",
            "tone_category_id": "",
            "tone_category_name": "",
            "tone_effect_id": "",
            "tone_effect_name": "",
            "tone_platform": "",
            "tone_second_category_id": "",
            "tone_second_category_name": "",
            "tone_speaker": "",
            "tone_type": "",
            "type": "extract_music",
            "video_id": "",
            "wave_points": []
        }
