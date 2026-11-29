import json

RENDER_HANDLER_LIST = [
    "renderWechatPatina",
    "renderTieba2012",
    "renderOldQQSpace",
    "renderMMS",
    "renderFlashSnap",
    "renderGBA",
    "renderNDS",
    "renderCRT",
    "renderVHS",
    "renderMonitor",
    "renderCCD",
    "renderColorShift",
    "renderDatabending",
    "renderEarlyWeibo",
    "renderOldQQAvatar",
    "renderForumRepeated",
    "renderMailThumb",
    "renderEarlyMoments",
    "renderBBSBroken",
    "renderNetbarCam",
    "renderPolaroid",
    "renderPSP",
    "renderEarlyAndroidTN",
    "renderNokiaScreen",
    "renderScanner",
    "renderOldTVSnow",
    "renderOldFilm",
    "renderDiscScratch",
    "renderBlock8x8",
    "renderSignalTear",
    "renderLowFps",
    "renderPhotoDamage",
    "renderForumSig"
]

WATERMARK_MODES = [
    "top-left",
    "top-right",
    "bottom-left",
    "bottom-right",
    "center",
    "tile"
]

def input_float(prompt, default):
    while True:
        s = input(f"{prompt}（默认{default}）: ").strip()
        if s == "":
            return default
        try:
            return float(s)
        except ValueError:
            print("输入无效，请输入数字！")

def make_watermark():
    wm = {}
    print(f"\n水印模式可选：{WATERMARK_MODES}")
    wm["mode"] = input("mode: ").strip()
    if wm["mode"] not in WATERMARK_MODES:
        print("⚠️ 警告：mode 非法！")
    wm["size"] = input_float("size 大小", 48)
    wm["opacity"] = input_float("opacity 透明度", 0.28)
    wm["rotate"] = input_float("rotate 旋转角度", 0)
    wm["offset"] = input_float("offset 边距（角落模式生效）", 16)
    wm["src"] = input("src 水印url/base64（空则留空）: ").strip()
    return wm

def make_one_preset():
    print("\n===== 新建一个画质预设 =====")
    preset = {}
    preset["id"] = input("唯一ID（英文小写，无空格，例如 wechat-green）: ").strip()
    preset["name"] = input("显示名称：").strip()
    preset["category"] = input("分类（互联网转发劣化 / 复古设备屏幕 / 畸变 & 损坏艺术）: ").strip()
    preset["desc"] = input("介绍文案（怀旧描述）：").strip()

    print(f"\n可选渲染器列表：\n{RENDER_HANDLER_LIST}")
    preset["renderHandler"] = input("renderHandler 渲染器名称: ").strip()
    if preset["renderHandler"] not in RENDER_HANDLER_LIST:
        print("⚠️ 警告：这个渲染器不在内置清单，导入网页后会失效！")

    params = []
    add_param = input("\n是否添加可调参数？(y/n)：").strip().lower()
    while add_param == "y":
        p = {}
        p["key"] = input("参数key（英文，如 quality）: ").strip()
        p["label"] = input("显示标签（中文，如 压缩强度）: ").strip()
        p["min"] = input_float("最小值", 0.0)
        p["max"] = input_float("最大值", 1.0)
        p["default"] = input_float("默认值", 0.5)
        p["step"] = input_float("步长", 0.01)
        params.append(p)
        add_param = input("继续添加下一个参数？(y/n)：").strip().lower()
    preset["params"] = params

    add_wm = input("\n是否添加配套水印（可多条叠加）？(y/n): ").strip().lower()
    wm_list = []
    while add_wm == "y":
        wm_list.append(make_watermark())
        add_wm = input("继续新增一条水印？(y/n): ").strip().lower()
    if wm_list:
        preset["watermarks"] = wm_list

    return preset

def generate_example_file():
    example_data = {
        "_说明": {
            "id": "唯一标识，英文小写，不能重复，无空格符号",
            "name": "页面上显示的画质名字",
            "category": "分组名称，用来归类显示",
            "desc": "怀旧介绍文案，选中画质时展示",
            "renderHandler": "渲染器函数名，必须是网页内置存在的，否则无效",
            "params": "可调参数数组，没有参数就留空数组",
            "watermarks": "水印数组，支持多条叠加；不需要配套水印就删掉这个字段",
            "watermark单条字段": {
                "mode": "top-left / top-right / bottom-left / bottom-right / center / tile",
                "size": "水印尺寸",
                "opacity": "透明度 0~1",
                "rotate": "旋转角度",
                "offset": "边距，角落模式生效",
                "src": "图片链接或者base64"
            },
            "渲染器清单": RENDER_HANDLER_LIST,
            "注意事项": "此文件仅用于参考教程，网页导入只会读取 presets 数组，外层说明对象会自动忽略"
        },
        "presets": [
            {
                "id": "wechat-super-green",
                "name": "超绿微信包浆",
                "category": "互联网转发劣化",
                "desc": "多次微信转发，绿色偏移拉满，经典电子包浆味道",
                "renderHandler": "renderWechatPatina",
                "params": [
                    {"key": "quality", "label": "压缩程度", "min": 0.1, "max": 0.8, "default": 0.2, "step": 0.01},
                    {"key": "greenShift", "label": "绿色偏移", "min": 0, "max": 40, "default": 30, "step": 1},
                    {"key": "noise", "label": "噪点强度", "min": 0, "max": 30, "default": 15, "step": 1}
                ],
                "watermarks": [
                    {
                        "mode": "bottom-right",
                        "size": 42,
                        "opacity": 0.25,
                        "rotate": 0,
                        "offset": 14,
                        "src": ""
                    }
                ]
            },
            {
                "id": "gba-heavy-grain",
                "name": "粗颗粒GBA屏幕",
                "category": "复古设备屏幕",
                "desc": "GBA掌机低色域显示，颗粒感更强，色彩断层明显",
                "renderHandler": "renderGBA",
                "params": [
                    {"key": "colorDepth", "label": "色彩位数", "min": 2, "max": 16, "default": 4, "step": 1},
                    {"key": "grain", "label": "颗粒强度", "min": 0, "max": 50, "default": 35, "step": 1}
                ]
            }
        ]
    }
    with open("example-presets.json", "w", encoding="utf-8") as f:
        json.dump(example_data, f, ensure_ascii=False, indent=2)
    print("\n✅ 教程示例文件生成成功：example-presets.json")
    print("提示：网页导入时自动识别 presets 数组，外层的说明文字不会干扰！")

def main():
    print("==== intoldphbox 主题包生成工具（新版-支持多条水印叠加） ====")
    print("[1] 交互式新建预设，生成可导入的 presets.json")
    print("[2] 生成带字段说明的教程示例 example-presets.json")
    choice = input("请选择模式（1 / 2）：").strip()

    if choice == "2":
        generate_example_file()
        return

    if choice == "1":
        preset_list = []
        while True:
            p = make_one_preset()
            preset_list.append(p)
            again = input("\n继续新增预设？(y/n)：").strip().lower()
            if again != "y":
                break
        out_name = input("\n输出文件名（直接回车默认 presets.json）：").strip()
        if not out_name:
            out_name = "presets.json"
        with open(out_name, "w", encoding="utf-8") as f:
            json.dump(preset_list, f, ensure_ascii=False, indent=2)
        print(f"\n✅ 生成完成！文件保存为：{out_name}")
        print("可以直接去网页设置面板【导入预设JSON】加载！")
    else:
        print("输入错误，退出")

if __name__ == "__main__":
    main()
