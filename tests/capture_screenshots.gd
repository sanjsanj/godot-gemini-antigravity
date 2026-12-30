extends Control

## Windowed GPU screenshot capture harness.
## Run via: python tools/capture_screenshots.py

var _out_dir: String = "builds/screenshots"


func _wait_frames(count: int = 4) -> void:
	for _i in range(count):
		await get_tree().process_frame
	await RenderingServer.frame_post_draw


func _save_shot(filename: String) -> void:
	await _wait_frames(5)
	var img := get_viewport().get_texture().get_image()
	if img == null:
		push_error("ScreenshotCapture: Viewport image is null for %s" % filename)
		return
	var path := "%s/%s" % [_out_dir, filename]
	var err := img.save_png(path)
	if err != OK:
		push_error("ScreenshotCapture: Failed saving %s (err=%d)" % [path, err])
	else:
		print("[SHOT] Saved %s (%dx%d)" % [path, img.get_width(), img.get_height()])


func _ready() -> void:
	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	var env_dir := OS.get_environment("SCREENSHOT_OUT_DIR").strip_edges()
	if not env_dir.is_empty():
		_out_dir = env_dir
	var abs_dir := ProjectSettings.globalize_path(_out_dir) if (_out_dir.begins_with("res://") or _out_dir.begins_with("user://")) else _out_dir
	DirAccess.make_dir_recursive_absolute(abs_dir)

	var main_scene: PackedScene = load("res://src/ui/Main.tscn")
	if main_scene != null:
		var inst: Control = main_scene.instantiate() as Control
		add_child(inst)
		await _save_shot("00_main.png")
		remove_child(inst)
		inst.free()

	print("Screenshot capture complete.")
	get_tree().quit(0)
