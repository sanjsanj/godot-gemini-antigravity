extends SceneTree

## Headless unit test suite for godot-template.
## As tests grow, split domain groups into RefCounted modules under `tests/suites/*.gd`
## (~200-450 lines each; auto-audited by `tools/run_tests.py`).
## Run via: python tools/run_tests.py (or --skip-import during iteration).

var _checks: int = 0
var _failures: int = 0


func _assert_true(cond: bool, msg: String) -> void:
	_checks += 1
	if not cond:
		_failures += 1
		printerr("ASSERT FAILED: %s" % msg)


func _assert_eq(actual: Variant, expected: Variant, msg: String) -> void:
	_checks += 1
	if actual != expected:
		_failures += 1
		printerr("ASSERT FAILED: %s (expected=%s, actual=%s)" % [msg, str(expected), str(actual)])


func _initialize() -> void:
	_test_project_settings()
	_test_brand_json()
	_test_atomic_temp_save_roundtrip()

	print("Tests finished: %d checks, %d failures." % [_checks, _failures])
	quit(0 if _failures == 0 else 1)


func _test_project_settings() -> void:
	var renderer: String = str(ProjectSettings.get_setting("rendering/renderer/rendering_method", ""))
	_assert_eq(renderer, "gl_compatibility", "Renderer must be gl_compatibility")

	var steam_in_editor: bool = bool(ProjectSettings.get_setting("application/config/steam_enable_in_editor", true))
	_assert_eq(steam_in_editor, false, "config/steam_enable_in_editor must be false to avoid Spacewar controller hijack")

	var w: int = int(ProjectSettings.get_setting("display/window/size/viewport_width", 0))
	var h: int = int(ProjectSettings.get_setting("display/window/size/viewport_height", 0))
	_assert_eq(w, 1280, "Base viewport width must be 1280 (Steam Deck 16:10)")
	_assert_eq(h, 800, "Base viewport height must be 800 (Steam Deck 16:10)")


func _test_brand_json() -> void:
	var path := "res://brand.json"
	_assert_true(FileAccess.file_exists(path), "brand.json must exist at project root")
	if not FileAccess.file_exists(path):
		return
	var text := FileAccess.get_file_as_string(path)
	var parser := JSON.new()
	var err := parser.parse(text)
	_assert_eq(err, OK, "brand.json must be valid JSON")
	if err != OK:
		return
	var data: Variant = parser.data
	_assert_true(data is Dictionary, "brand.json root must be a Dictionary")
	if data is Dictionary:
		var d: Dictionary = data
		_assert_true(str(d.get("title", "")).strip_edges().length() > 0, "brand.json title must be non-empty")
		_assert_true(str(d.get("save_filename", "")).ends_with(".json"), "brand.json save_filename must end with .json")
		_assert_true(d.get("palette") is Dictionary, "brand.json must include palette dictionary")


func _test_atomic_temp_save_roundtrip() -> void:
	var tmp_path := "user://template_unit_test_tmp.json"
	var payload := {"saved_at": 123456, "version": 1}
	var f := FileAccess.open(tmp_path, FileAccess.WRITE)
	_assert_true(f != null, "Should open temp save path for writing")
	if f != null:
		f.store_string(JSON.stringify(payload))
		f.close()
	var parser := JSON.new()
	var err := parser.parse(FileAccess.get_file_as_string(tmp_path))
	_assert_eq(err, OK, "Temp save must parse via JSON.new().parse()")
	if err == OK and parser.data is Dictionary:
		var parsed: Dictionary = parser.data
		_assert_eq(int(parsed.get("saved_at", 0)), 123456, "Temp save roundtrip preserves saved_at")
	if FileAccess.file_exists(tmp_path):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(tmp_path))
