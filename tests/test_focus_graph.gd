extends Control

## Generic BFS controller focus-graph reachability, Steam Deck font floor & copy hygiene suite.
## Run via: python tools/run_tests.py

const MIN_DECK_FONT_SIZE: int = 12
const FORBIDDEN_COPY_TOKENS: Array[String] = [
	"res://",
	"user://",
	".gdshader",
	".ogv",
	".ogg",
	".json",
	"levels/",
]

var _checks: int = 0
var _failures: int = 0


func _assert_true(cond: bool, msg: String) -> void:
	_checks += 1
	if not cond:
		_failures += 1
		printerr("ASSERT FAILED: %s" % msg)


func _ready() -> void:
	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	# Pattern for derived projects: disable disk persistence (e.g., UserPrefs.persist_enabled = false)
	# and enable reduce_motion = true here so headless focus runs stay fast and never touch user://.
	await _test_main_screen_focus_and_copy()
	print("Focus graph tests finished: %d checks, %d failures." % [_checks, _failures])
	get_tree().quit(0 if _failures == 0 else 1)


func _collect_visible_focusables(root: Node) -> Array[Control]:
	var out: Array[Control] = []
	var stack: Array[Node] = [root]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		if n is CanvasItem and not (n as CanvasItem).visible:
			continue
		if n is Control:
			var c: Control = n as Control
			if c.focus_mode == Control.FOCUS_ALL and c.is_visible_in_tree():
				if not (c is BaseButton and (c as BaseButton).disabled):
					if not (c is LineEdit and not (c as LineEdit).editable):
						out.append(c)
		for child in n.get_children():
			stack.append(child)
	return out


func _collect_visible_texts(root: Node) -> Array[String]:
	var out: Array[String] = []
	var stack: Array[Node] = [root]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		if n is CanvasItem and not (n as CanvasItem).visible:
			continue
		if n is Label:
			out.append((n as Label).text)
		elif n is Button:
			out.append((n as Button).text)
		elif n is RichTextLabel:
			out.append((n as RichTextLabel).text)
		for child in n.get_children():
			stack.append(child)
	return out


func _verify_bfs_reachability(root: Control, label: String) -> void:
	var focusables := _collect_visible_focusables(root)
	_assert_true(focusables.size() > 0, "%s must expose at least one focusable Control" % label)
	if focusables.is_empty():
		return

	var start: Control = get_viewport().gui_get_focus_owner()
	if start == null or not focusables.has(start):
		start = focusables[0]

	var visited: Dictionary = {start: true}
	var queue: Array[Control] = [start]
	while not queue.is_empty():
		var cur: Control = queue.pop_front()
		for side in [SIDE_LEFT, SIDE_RIGHT, SIDE_TOP, SIDE_BOTTOM]:
			var next_ctrl: Control = cur.find_valid_focus_neighbor(side)
			if next_ctrl != null and focusables.has(next_ctrl) and not visited.has(next_ctrl):
				visited[next_ctrl] = true
				queue.append(next_ctrl)

	for ctrl in focusables:
		_assert_true(visited.has(ctrl), "%s: focusable control '%s' must be reachable via D-pad BFS" % [label, ctrl.name])


func _verify_copy_hygiene(root: Control, label: String) -> void:
	var texts := _collect_visible_texts(root)
	for txt in texts:
		var lower := txt.to_lower()
		for token in FORBIDDEN_COPY_TOKENS:
			_assert_true(
				not lower.contains(token),
				"%s: visible copy '%s' must not contain raw developer token '%s'" % [label, txt, token]
			)


func _verify_min_font_size(root: Control, label: String) -> void:
	var stack: Array[Node] = [root]
	while not stack.is_empty():
		var n: Node = stack.pop_back()
		if n is CanvasItem and not (n as CanvasItem).visible:
			continue
		if n is Label or n is Button:
			var c: Control = n as Control
			var fsize: int = c.get_theme_font_size("font_size")
			_assert_true(
				fsize >= MIN_DECK_FONT_SIZE,
				"%s: '%s' font_size %dpx is below Steam Deck %dpx floor" % [label, c.name, fsize, MIN_DECK_FONT_SIZE]
			)
		elif n is RichTextLabel:
			var rtl: RichTextLabel = n as RichTextLabel
			var fsize: int = rtl.get_theme_font_size("normal_font_size")
			_assert_true(
				fsize >= MIN_DECK_FONT_SIZE,
				"%s: '%s' normal_font_size %dpx is below Steam Deck %dpx floor" % [label, rtl.name, fsize, MIN_DECK_FONT_SIZE]
			)
		for child in n.get_children():
			stack.append(child)


func _test_main_screen_focus_and_copy() -> void:
	var main_scene: PackedScene = load("res://src/ui/Main.tscn")
	_assert_true(main_scene != null, "Main.tscn must load cleanly")
	if main_scene == null:
		return
	var inst: Control = main_scene.instantiate() as Control
	add_child(inst)
	await get_tree().process_frame
	await get_tree().process_frame

	_verify_bfs_reachability(inst, "Main")
	_verify_copy_hygiene(inst, "Main")
	_verify_min_font_size(inst, "Main")

	remove_child(inst)
	inst.free()
