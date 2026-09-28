import os
import traceback

import unreal


PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REPORT_PATH = os.path.join(PROJECT_DIR, "Saved", "BuildReports", "outant_preview_report.txt")
MAP_PATH = "/Game/Outant/Maps/L_Outant_Blockout"
SEQUENCE_DIR = "/Game/Outant/Sequences"
SEQUENCE_PATH = f"{SEQUENCE_DIR}/LS_EnemyPatrolPreview"

ACTORS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
LEVELS = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)

PATROL_OFFSETS = {
    "M01": (120.0, 0.0),
    "M02": (-120.0, 0.0),
    "R01": (100.0, 0.0),
    "M03": (0.0, 120.0),
    "M04": (0.0, -120.0),
    "R02": (-100.0, 0.0),
    "E01": (100.0, 0.0),
    "R03": (0.0, 100.0),
    "M05": (0.0, 100.0),
    "R04": (0.0, -100.0),
    "M06": (-100.0, 0.0),
    "R05": (100.0, 0.0),
}


def is_safe_patrol(marker_id, x, y):
    if marker_id in {"M01", "M02", "R01"}:
        return -1500.0 <= x <= 1500.0 and -4400.0 <= y <= -2400.0
    if marker_id in {"M03", "M04", "R02", "E01"}:
        radius_sq = x * x + y * y
        return 700.0 * 700.0 <= radius_sq <= 2200.0 * 2200.0
    if marker_id == "R03":
        return -3400.0 <= x <= -2700.0 and -2800.0 <= y <= 2000.0
    if marker_id in {"M05", "R04"}:
        return 2500.0 <= x <= 3200.0 and -2900.0 <= y <= 1700.0
    if marker_id in {"M06", "R05"}:
        return -1800.0 <= x <= 1800.0 and 2500.0 <= y <= 3200.0
    return False


def log(message):
    unreal.log("[OutantPreview] " + message)
    os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
    with open(REPORT_PATH, "a", encoding="utf-8") as report:
        report.write(message + "\n")


def make_sequence():
    unreal.EditorAssetLibrary.make_directory(SEQUENCE_DIR)
    if unreal.EditorAssetLibrary.does_asset_exist(SEQUENCE_PATH):
        unreal.EditorAssetLibrary.delete_asset(SEQUENCE_PATH)

    sequence = unreal.AssetToolsHelpers.get_asset_tools().create_asset(
        "LS_EnemyPatrolPreview",
        SEQUENCE_DIR,
        unreal.LevelSequence,
        unreal.LevelSequenceFactoryNew(),
    )
    sequence.set_display_rate(unreal.FrameRate(30, 1))
    sequence.set_playback_start(0)
    sequence.set_playback_end(180)

    enemy_actors = sorted(
        [
            actor
            for actor in ACTORS.get_all_level_actors()
            if actor.get_actor_label().startswith("ENEMY_")
        ],
        key=lambda actor: actor.get_actor_label(),
    )

    for actor in enemy_actors:
        start = actor.get_actor_location()
        label_parts = actor.get_actor_label().split("_")
        marker_id = label_parts[1] if len(label_parts) >= 3 else actor.get_actor_label()
        if marker_id not in PATROL_OFFSETS:
            raise RuntimeError(f"Missing patrol rule for {marker_id}")
        offset_x, offset_y = PATROL_OFFSETS[marker_id]
        end = unreal.Vector(
            start.x + offset_x,
            start.y + offset_y,
            start.z,
        )
        if not is_safe_patrol(marker_id, start.x, start.y):
            raise RuntimeError(f"Unsafe patrol start for {marker_id}: ({start.x}, {start.y})")
        if not is_safe_patrol(marker_id, end.x, end.y):
            raise RuntimeError(f"Unsafe patrol end for {marker_id}: ({end.x}, {end.y})")
        log(
            f"PATROL_SAFE {marker_id} start=({start.x:.0f},{start.y:.0f}) "
            f"end=({end.x:.0f},{end.y:.0f})"
        )

        binding = sequence.add_possessable(actor)
        track = binding.add_track(unreal.MovieScene3DTransformTrack)
        section = track.add_section()
        section.set_range(0, 180)
        channels = section.get_all_channels() if hasattr(section, "get_all_channels") else section.get_channels()
        start_values = [start.x, start.y, start.z, 0.0, 0.0, 0.0, 1.0, 1.0, 1.0]
        end_values = [end.x, end.y, end.z, 0.0, 0.0, 0.0, 1.0, 1.0, 1.0]
        for channel, start_value, end_value in zip(channels, start_values, end_values):
            channel.add_key(unreal.FrameNumber(0), start_value)
            channel.add_key(unreal.FrameNumber(90), end_value)
            channel.add_key(unreal.FrameNumber(180), start_value)

    unreal.EditorAssetLibrary.save_loaded_asset(sequence)
    return sequence, len(enemy_actors)


def wire():
    os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
    with open(REPORT_PATH, "w", encoding="utf-8") as report:
        report.write("Outant patrol preview wiring\n")

    if not LEVELS.load_level(MAP_PATH):
        raise RuntimeError(f"Could not load map: {MAP_PATH}")

    for actor in ACTORS.get_all_level_actors():
        if actor.get_actor_label() == "LSA_EnemyPatrolPreview":
            ACTORS.destroy_actor(actor)

    sequence, binding_count = make_sequence()
    sequence_actor = ACTORS.spawn_actor_from_class(
        unreal.LevelSequenceActor,
        unreal.Vector(),
        unreal.Rotator(),
    )
    sequence_actor.set_actor_label("LSA_EnemyPatrolPreview")
    sequence_actor.set_sequence(sequence)

    playback = sequence_actor.get_editor_property("playback_settings")
    # Transform animation ignores collision, so it must never autoplay during play tests.
    playback.set_editor_property("auto_play", False)
    playback.set_editor_property("loop_count", unreal.MovieSceneSequenceLoopCount(-1))
    sequence_actor.set_editor_property("playback_settings", playback)

    if not LEVELS.save_current_level():
        raise RuntimeError("Could not save preview wiring")
    unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True, True)
    log(f"PREVIEW_COMPLETE bindings={binding_count} sequence={SEQUENCE_PATH}")


try:
    wire()
except Exception as exc:
    log("PREVIEW_FAILED " + repr(exc))
    log(traceback.format_exc())
    raise
