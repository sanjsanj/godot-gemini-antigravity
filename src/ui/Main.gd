extends Control

## Minimal bootable root screen for godot-template.
## Replaced/expanded during vertical-slice Plans 001-004.

var _play_button: Button
var _quit_button: Button


func _ready() -> void:
	set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	_build_placeholder_ui()
	_wire_focus_neighbors()
	_play_button.grab_focus()


func _build_placeholder_ui() -> void:
	var bg := ColorRect.new()
	bg.color = Color("#060B14")
	bg.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(bg)

	var center := CenterContainer.new()
	center.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(center)

	var vbox := VBoxContainer.new()
	vbox.add_theme_constant_override("separation", 16)
	center.add_child(vbox)

	var title := Label.new()
	title.text = ProjectSettings.get_setting("application/config/name", "Untitled Game")
	title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	title.add_theme_font_size_override("font_size", 40)
	vbox.add_child(title)

	var subtitle := Label.new()
	subtitle.text = "Ready for vertical slice"
	subtitle.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	subtitle.add_theme_color_override("font_color", Color("#94A3B8"))
	vbox.add_child(subtitle)

	_play_button = Button.new()
	_play_button.text = "Start"
	_play_button.custom_minimum_size = Vector2(220, 48)
	vbox.add_child(_play_button)

	_quit_button = Button.new()
	_quit_button.text = "Quit"
	_quit_button.custom_minimum_size = Vector2(220, 48)
	_quit_button.pressed.connect(func() -> void: get_tree().quit(0))
	vbox.add_child(_quit_button)


func _wire_focus_neighbors() -> void:
	if _play_button == null or _quit_button == null:
		return
	var play_path := _play_button.get_path()
	var quit_path := _quit_button.get_path()
	_play_button.focus_neighbor_bottom = quit_path
	_play_button.focus_neighbor_top = quit_path
	_quit_button.focus_neighbor_top = play_path
	_quit_button.focus_neighbor_bottom = play_path
