import math
import os
import traceback

import unreal


PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REPORT_PATH = os.path.join(PROJECT_DIR, "Saved", "BuildReports", "outant_blockout_report.txt")
MAP_PATH = "/Game/Outant/Maps/L_Outant_Blockout"
TEMP_MAP_PATH = "/Game/Outant/Maps/L_BuildTemp"
ASSET_ROOT = "/Game/Outant"

ACTORS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
LEVELS = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)


def log(message):
    unreal.log("[OutantBlockout] " + message)
    os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
    with open(REPORT_PATH, "a", encoding="utf-8") as report:
        report.write(message + "\n")


def ensure_dir(path):
    unreal.EditorAssetLibrary.make_directory(path)


def load_asset(path):
    asset = unreal.EditorAssetLibrary.load_asset(path)
    if not asset:
        raise RuntimeError(f"Asset not found: {path}")
    return asset


def make_material(name, color, roughness=0.88, emissive=None):
    material_dir = f"{ASSET_ROOT}/Materials"
    ensure_dir(material_dir)
    path = f"{material_dir}/{name}"
    existing = unreal.EditorAssetLibrary.load_asset(path)
    if existing:
        return existing

    material = unreal.AssetToolsHelpers.get_asset_tools().create_asset(
        name,
        material_dir,
        unreal.Material,
        unreal.MaterialFactoryNew(),
    )
    color_node = unreal.MaterialEditingLibrary.create_material_expression(
        material, unreal.MaterialExpressionVectorParameter, -360, 0
    )
    color_node.set_editor_property("parameter_name", "Color")
    color_node.set_editor_property("default_value", color)
    unreal.MaterialEditingLibrary.connect_material_property(
        color_node, "Default", unreal.MaterialProperty.MP_BASE_COLOR
    )
    if not emissive:
        unreal.MaterialEditingLibrary.connect_material_property(
            color_node, "Default", unreal.MaterialProperty.MP_EMISSIVE_COLOR
        )

    rough_node = unreal.MaterialEditingLibrary.create_material_expression(
        material, unreal.MaterialExpressionScalarParameter, -360, 180
    )
    rough_node.set_editor_property("parameter_name", "Roughness")
    rough_node.set_editor_property("default_value", roughness)
    unreal.MaterialEditingLibrary.connect_material_property(
        rough_node, "Default", unreal.MaterialProperty.MP_ROUGHNESS
    )

    if emissive:
        emissive_node = unreal.MaterialEditingLibrary.create_material_expression(
            material, unreal.MaterialExpressionVectorParameter, -360, 360
        )
        emissive_node.set_editor_property("parameter_name", "Emissive")
        emissive_node.set_editor_property("default_value", emissive)
        unreal.MaterialEditingLibrary.connect_material_property(
            emissive_node, "Default", unreal.MaterialProperty.MP_EMISSIVE_COLOR
        )

    unreal.MaterialEditingLibrary.recompile_material(material)
    unreal.EditorAssetLibrary.save_loaded_asset(material)
    return material


def spawn_mesh(mesh, name, location, scale, material, rotation=None, collision=True):
    actor = ACTORS.spawn_actor_from_object(
        mesh,
        location,
        rotation or unreal.Rotator(),
    )
    actor.set_actor_label(name)
    actor.set_actor_scale3d(scale)
    component = actor.get_component_by_class(unreal.StaticMeshComponent)
    component.set_material(0, material)
    if collision:
        component.set_collision_profile_name("BlockAll")
    else:
        component.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    component.set_editor_property("mobility", unreal.ComponentMobility.STATIC)
    return actor


def box(name, x, y, z, size_x, size_y, size_z, material, yaw=0.0, collision=True):
    return spawn_mesh(
        load_asset("/Engine/BasicShapes/Cube.Cube"),
        name,
        unreal.Vector(x, y, z),
        unreal.Vector(size_x / 100.0, size_y / 100.0, size_z / 100.0),
        material,
        unreal.Rotator(pitch=0.0, yaw=yaw, roll=0.0),
        collision,
    )


def cylinder(name, x, y, z, radius, height, material, collision=True):
    return spawn_mesh(
        load_asset("/Engine/BasicShapes/Cylinder.Cylinder"),
        name,
        unreal.Vector(x, y, z),
        unreal.Vector(radius / 50.0, radius / 50.0, height / 100.0),
        material,
        collision=collision,
    )


def sphere(name, x, y, z, radius, material, collision=False):
    return spawn_mesh(
        load_asset("/Engine/BasicShapes/Sphere.Sphere"),
        name,
        unreal.Vector(x, y, z),
        unreal.Vector(radius / 50.0, radius / 50.0, radius / 50.0),
        material,
        collision=collision,
    )


def text_label(text, x, y, z, color, world_size=90.0):
    actor = ACTORS.spawn_actor_from_class(
        unreal.TextRenderActor,
        unreal.Vector(x, y, z),
        unreal.Rotator(0.0, 90.0, 0.0),
    )
    actor.set_actor_label("LABEL_" + text.replace(" ", "_"))
    component = actor.get_component_by_class(unreal.TextRenderComponent)
    component.set_text(text)
    component.set_horizontal_alignment(unreal.HorizTextAligment.EHTA_CENTER)
    component.set_world_size(world_size)
    component.set_text_render_color(color)
    component.set_editor_property("hidden_in_game", True)
    return actor


def add_perimeter(prefix, x, y, top_z, size_x, size_y, material, openings=None):
    openings = openings or []
    wall_h = 350.0
    wall_t = 100.0
    box(f"{prefix}_Wall_N", x, y + size_y / 2, top_z + wall_h / 2, size_x, wall_t, wall_h, material)
    box(f"{prefix}_Wall_S", x, y - size_y / 2, top_z + wall_h / 2, size_x, wall_t, wall_h, material)
    if "E" not in openings:
        box(f"{prefix}_Wall_E", x + size_x / 2, y, top_z + wall_h / 2, wall_t, size_y, wall_h, material)
    if "W" not in openings:
        box(f"{prefix}_Wall_W", x - size_x / 2, y, top_z + wall_h / 2, wall_t, size_y, wall_h, material)


def add_steps(prefix, start_x, y, start_top_z, end_top_z, direction=1, count=8, width=700.0):
    total_length = 1200.0
    step_length = total_length / count
    for index in range(count):
        alpha = (index + 1) / count
        top = start_top_z + (end_top_z - start_top_z) * alpha
        x = start_x + direction * step_length * (index + 0.5)
        height = max(50.0, top + 250.0)
        box(
            f"{prefix}_{index + 1:02d}",
            x,
            y,
            top - 25.0,
            step_length + 4.0,
            width,
            50.0,
            MATERIALS["route"],
        )


def add_linear_steps(prefix, start_x, start_y, end_x, end_y, start_top_z, end_top_z, count, width, material):
    delta_x = end_x - start_x
    delta_y = end_y - start_y
    total_length = math.sqrt(delta_x * delta_x + delta_y * delta_y)
    step_length = total_length / count
    yaw = math.degrees(math.atan2(delta_y, delta_x))
    for index in range(count):
        alpha = (index + 0.5) / count
        top_z = start_top_z + (end_top_z - start_top_z) * ((index + 1) / count)
        box(
            f"{prefix}_{index + 1:02d}",
            start_x + delta_x * alpha,
            start_y + delta_y * alpha,
            top_z - 18.0,
            step_length + 8.0,
            width,
            36.0,
            material,
            yaw=yaw,
        )


def add_cover(prefix, points, material):
    for index, (x, y, yaw, sx) in enumerate(points, 1):
        box(f"{prefix}_{index:02d}", x, y, 70.0, sx, 140.0, 140.0, material, yaw=yaw)


def add_enemy(marker_id, x, y, base_z, enemy_type):
    monster_class = unreal.EditorAssetLibrary.load_blueprint_class(
        "/Game/Outant/Blueprints/BP_DummyMonster"
    )
    if monster_class is None:
        raise RuntimeError("BP_DummyMonster must be created before building the map")

    actor = ACTORS.spawn_actor_from_class(
        monster_class,
        unreal.Vector(x, y, base_z + 90.0),
        unreal.Rotator(),
    )
    actor.set_actor_label(f"ENEMY_{marker_id}_{enemy_type}")
    actor.set_editor_property("patrol_radius", 100.0)
    actor.set_editor_property("wait_time", 2.0)
    actor.set_editor_property("move_speed", 90.0)
    actor.set_editor_property("patrol_enabled", True)

    marker_mesh = actor.get_component_by_class(unreal.StaticMeshComponent)
    if marker_mesh is None:
        raise RuntimeError(f"Marker mesh missing on ENEMY_{marker_id}_{enemy_type}")
    marker_mesh.set_material(0, MATERIALS[enemy_type])
    return actor


def add_trigger(name, x, y, z, size_x, size_y):
    trigger = ACTORS.spawn_actor_from_class(
        unreal.TriggerBox,
        unreal.Vector(x, y, z + 100.0),
        unreal.Rotator(),
    )
    trigger.set_actor_label(name)
    trigger.set_actor_scale3d(unreal.Vector(size_x / 200.0, size_y / 200.0, 2.0))
    return trigger


def build():
    global MATERIALS
    os.makedirs(os.path.dirname(REPORT_PATH), exist_ok=True)
    with open(REPORT_PATH, "w", encoding="utf-8") as report:
        report.write("Outant low-poly blockout build\n")

    ensure_dir(f"{ASSET_ROOT}/Maps")
    if unreal.EditorAssetLibrary.does_asset_exist(MAP_PATH):
        if not LEVELS.load_level(MAP_PATH):
            raise RuntimeError(f"Could not load level: {MAP_PATH}")
        existing_actors = ACTORS.get_all_level_actors()
        if existing_actors:
            ACTORS.destroy_actors(existing_actors)
        log(f"LEVEL_CLEARED actors={len(existing_actors)}")
    elif not LEVELS.new_level(MAP_PATH):
        raise RuntimeError(f"Could not create level: {MAP_PATH}")
    patrol_sequence = "/Game/Outant/Sequences/LS_EnemyPatrolPreview"
    if unreal.EditorAssetLibrary.does_asset_exist(patrol_sequence):
        unreal.EditorAssetLibrary.delete_asset(patrol_sequence)

    MATERIALS = {
        "floor": make_material("M_Floor", unreal.LinearColor(0.20, 0.24, 0.28, 1.0)),
        "route": make_material("M_Route", unreal.LinearColor(0.38, 0.46, 0.52, 1.0)),
        "upper": make_material("M_Upper", unreal.LinearColor(0.42, 0.55, 0.62, 1.0)),
        "lower": make_material("M_Lower", unreal.LinearColor(0.16, 0.31, 0.36, 1.0)),
        "catwalk": make_material("M_Catwalk", unreal.LinearColor(0.82, 0.56, 0.10, 1.0)),
        "water": make_material("M_Water", unreal.LinearColor(0.06, 0.35, 0.40, 1.0)),
        "rock": make_material("M_Rock", unreal.LinearColor(0.07, 0.08, 0.10, 1.0)),
        "arena": make_material("M_Arena", unreal.LinearColor(0.31, 0.38, 0.43, 1.0)),
        "goal": make_material("M_Goal", unreal.LinearColor(0.47, 0.57, 0.45, 1.0)),
        "wall": make_material("M_Wall", unreal.LinearColor(0.10, 0.12, 0.15, 1.0)),
        "cover": make_material("M_Cover", unreal.LinearColor(0.31, 0.22, 0.18, 1.0)),
        "melee": make_material("M_Enemy_Melee", unreal.LinearColor(0.72, 0.20, 0.16, 1.0)),
        "ranged": make_material("M_Enemy_Ranged", unreal.LinearColor(0.82, 0.48, 0.10, 1.0)),
        "elite": make_material("M_Enemy_Elite", unreal.LinearColor(0.46, 0.18, 0.58, 1.0)),
        "objective": make_material(
            "M_Objective",
            unreal.LinearColor(0.08, 0.62, 0.67, 1.0),
            0.55,
            unreal.LinearColor(0.02, 0.20, 0.22, 1.0),
        ),
    }
    log("MATERIALS_READY reused_or_created=15")

    # Water and compact island base establish the silhouette before gameplay pieces.
    box("ENV_Water", 0, 0, -420, 14000, 15000, 100, MATERIALS["water"], collision=False)
    cylinder("ENV_IslandBase", 0, -200, -180, 5100, 360, MATERIALS["rock"])

    # A: frontal approach bridge.
    box("A_EntryBridge", 0, -5550, -20, 1500, 3300, 120, MATERIALS["floor"])
    box("A_Rail_L", -720, -5550, 110, 90, 3300, 260, MATERIALS["wall"])
    box("A_Rail_R", 720, -5550, 110, 90, 3300, 260, MATERIALS["wall"])
    box("A_Gate_L", -660, -7000, 240, 180, 180, 480, MATERIALS["wall"])
    box("A_Gate_R", 660, -7000, 240, 180, 180, 480, MATERIALS["wall"])
    text_label("A  ENTRY", 0, -5850, 480, unreal.Color(220, 232, 240, 255), 75)

    # B: lower first-encounter court.
    box("B_LowerCourt", 0, -3300, -40, 3800, 2700, 120, MATERIALS["floor"])
    # Side walls are split so both route entrances remain physically open.
    box("B_Wall_L_South", -1850, -4450, 150, 100, 400, 380, MATERIALS["wall"])
    box("B_Wall_L_North", -1850, -2150, 150, 100, 400, 380, MATERIALS["wall"])
    box("B_Wall_R_South", 1850, -4450, 150, 100, 400, 380, MATERIALS["wall"])
    box("B_Wall_R_North", 1850, -2150, 150, 100, 400, 380, MATERIALS["wall"])
    box("B_LeftRouteThreshold", -2125, -3300, 20, 650, 1800, 80, MATERIALS["route"])
    box("B_RightRouteThreshold", 2125, -3300, 0, 650, 1800, 80, MATERIALS["lower"])
    add_cover(
        "B_Cover",
        [(-1100, -3650, 0, 700), (0, -2850, 90, 560), (1050, -3650, 0, 700)],
        MATERIALS["cover"],
    )
    text_label("B  FIRST ENCOUNTER", 0, -3300, 430, unreal.Color(220, 232, 240, 255), 75)

    # The south stair rises above the arena's cylindrical collision before crossing its rim.
    add_linear_steps(
        "B_to_D_Step",
        0,
        -3500,
        0,
        -2450,
        20,
        340,
        10,
        1800,
        MATERIALS["route"],
    )

    # D: central circular arena, the dominant landmark and combat space.
    cylinder("D_CentralArena", 0, 0, 230, 2650, 140, MATERIALS["arena"])
    cylinder("D_Machine_Base", 0, 0, 420, 460, 380, MATERIALS["wall"])
    cylinder("D_Machine_Core", 0, 0, 690, 210, 540, MATERIALS["objective"], False)
    # North and south cover gaps preserve both stair landings.
    for angle in (0, 45, 135, 180, 225, 315):
        rad = math.radians(angle)
        x = math.cos(rad) * 1750
        y = math.sin(rad) * 1750
        box(f"D_Cover_{angle:03d}", x, y, 420, 620, 150, 260, MATERIALS["cover"], yaw=angle + 90)
    text_label("D  CENTRAL ARENA", 0, 0, 980, unreal.Color(220, 232, 240, 255), 85)

    # C1: the left route climbs from the open court doorway and reaches the facility platform.
    add_linear_steps(
        "C1_EntryStep",
        -1850,
        -3300,
        -2850,
        -3300,
        20,
        600,
        16,
        1600,
        MATERIALS["catwalk"],
    )
    box("C1_Catwalk_South", -3050, -1900, 550, 900, 2800, 100, MATERIALS["catwalk"])
    box("C1_Catwalk_North", -3050, 850, 550, 900, 2700, 100, MATERIALS["catwalk"])
    add_linear_steps(
        "C1_to_E_Step",
        -3050,
        2200,
        -2050,
        2950,
        600,
        720,
        5,
        1600,
        MATERIALS["catwalk"],
    )
    box("C1_FacilityBridge", -1300, 2950, 670, 1500, 1600, 100, MATERIALS["catwalk"])
    box("C1_OuterRail", -3500, -500, 760, 90, 5600, 320, MATERIALS["wall"])
    box("C1_InnerRail_Mid", -2600, -300, 760, 90, 4000, 320, MATERIALS["wall"])
    box("C1_BridgeOuterRail", -1300, 3750, 860, 1500, 90, 280, MATERIALS["wall"])
    text_label("C1  ELEVATED ROUTE", -3050, 250, 1030, unreal.Color(255, 205, 90, 255), 70)

    # C2: the right route descends from B, follows the low channel, then climbs into D.
    add_linear_steps(
        "C2_EntryStep",
        1850,
        -3300,
        2650,
        -3300,
        20,
        -90,
        6,
        1600,
        MATERIALS["lower"],
    )
    box("C2_LowRoute_South", 2850, -2200, -140, 950, 2200, 100, MATERIALS["lower"])
    box("C2_LowRoute_North", 2850, 400, -140, 950, 3000, 100, MATERIALS["lower"])
    box("C2_OuterWall", 3330, -700, 80, 100, 5200, 440, MATERIALS["wall"])
    box("C2_InnerWall_S", 2370, -1900, 80, 100, 2000, 440, MATERIALS["wall"])
    box("C2_InnerWall_N", 2370, 1500, 80, 100, 800, 440, MATERIALS["wall"])
    add_linear_steps(
        "C2_to_D_Step",
        3200,
        550,
        2500,
        550,
        -90,
        340,
        14,
        1600,
        MATERIALS["lower"],
    )
    text_label("C2  LOW ROUTE", 2850, -800, 430, unreal.Color(120, 225, 220, 255), 70)

    # E: rear control facility above the arena.
    box("E_FacilityPlatform", 0, 3350, 650, 4400, 1900, 140, MATERIALS["goal"])
    add_linear_steps(
        "D_to_E_Step",
        0,
        1400,
        0,
        2500,
        300,
        740,
        14,
        1800,
        MATERIALS["route"],
    )
    box("E_MainBuilding", 0, 3850, 1180, 3500, 1100, 920, MATERIALS["wall"])
    box("E_Door", 0, 3280, 1050, 1800, 80, 620, MATERIALS["objective"], collision=False)
    box("E_ControlDesk", 1350, 3000, 850, 550, 260, 260, MATERIALS["objective"])
    box("E_Crate_L", -1150, 2950, 820, 420, 420, 260, MATERIALS["cover"])
    box("E_Crate_R", 750, 2920, 820, 380, 380, 260, MATERIALS["cover"])
    sphere("E_ObjectiveMarker", 1350, 3000, 1120, 100, MATERIALS["objective"], False)
    text_label("E  CONTROL FACILITY", 0, 3950, 1830, unreal.Color(220, 232, 240, 255), 80)

    # Low-poly cliff blocks close the island and keep the playable silhouette compact.
    cliff_points = [
        (-4700, -4700, 25, 1050, 1200, 1300, -25),
        (-4900, -3000, 30, 900, 1500, 1450, 5),
        (-4800, -1100, 20, 1050, 1400, 1550, -8),
        (-4550, 900, 15, 1150, 1500, 1500, 12),
        (-4000, 2850, 10, 1400, 1200, 1450, 25),
        (-2700, 4450, 20, 1600, 900, 1350, 8),
        (2700, 4450, 15, 1600, 900, 1350, -8),
        (4050, 2900, 25, 1350, 1250, 1500, -22),
        (4550, 1050, 15, 1100, 1500, 1550, -5),
        (4700, -1050, 15, 1050, 1500, 1450, 8),
        (4550, -3050, 20, 1100, 1500, 1400, -10),
        (3900, -4800, 10, 1350, 1150, 1250, 25),
        (-2600, -5900, 15, 1700, 850, 1100, -8),
        (2600, -5900, 15, 1700, 850, 1100, 8),
    ]
    for index, (x, y, z, sx, sy, sz, yaw) in enumerate(cliff_points, 1):
        box(f"ENV_Cliff_{index:02d}", x, y, z + sz / 2 - 250, sx, sy, sz, MATERIALS["rock"], yaw=yaw)

    # Enemy placeholders: role color is secondary to placement readability.
    for marker_id, x, y, z, enemy_type in [
        ("M01", -900, -3050, 20, "melee"),
        ("M02", 800, -3300, 20, "melee"),
        ("R01", 0, -4200, 20, "ranged"),
        ("M03", -1450, -300, 300, "melee"),
        ("M04", 1250, 800, 300, "melee"),
        ("R02", 1200, -850, 300, "ranged"),
        ("E01", -700, 700, 300, "elite"),
        ("R03", -3050, 950, 600, "ranged"),
        ("M05", 2850, -1300, -90, "melee"),
        ("R04", 2850, 1250, -90, "ranged"),
        ("M06", -500, 2700, 720, "melee"),
        ("R05", 900, 2600, 720, "ranged"),
    ]:
        add_enemy(marker_id, x, y, z, enemy_type)

    add_trigger("TRG_B_FirstEncounter", 0, -3300, 0, 3300, 2200)
    add_trigger("TRG_D_CentralEncounter", 0, 0, 300, 4200, 4200)
    add_trigger("TRG_E_Objective", 950, 3050, 720, 900, 800)

    # Post-objective bridge opens a fast return toward the arena edge.
    box("Shortcut_ReturnBridge", 1750, 2450, 500, 1900, 420, 90, MATERIALS["objective"], yaw=-35)
    box("Shortcut_Blocker", 2050, 2200, 720, 180, 520, 440, MATERIALS["wall"], yaw=-35)

    player_start = ACTORS.spawn_actor_from_class(
        unreal.PlayerStart,
        unreal.Vector(0, -6800, 120),
        unreal.Rotator(0.0, 90.0, 0.0),
    )
    player_start.set_actor_label("PlayerStart_PublicPrototype")

    nav_bounds = ACTORS.spawn_actor_from_class(
        unreal.NavMeshBoundsVolume,
        unreal.Vector(0, -500, 600),
        unreal.Rotator(),
    )
    nav_bounds.set_actor_label("NavMeshBounds_PublicPrototype")
    nav_bounds.set_actor_scale3d(unreal.Vector(62.0, 72.0, 10.0))

    sun = ACTORS.spawn_actor_from_class(
        unreal.DirectionalLight,
        unreal.Vector(0, 0, 9000),
        unreal.Rotator(-50.0, -35.0, 0.0),
    )
    sun.set_actor_label("LD_KeyLight")
    sun_component = sun.get_component_by_class(unreal.DirectionalLightComponent)
    sun_component.set_editor_property("intensity", 2.6)

    sky = ACTORS.spawn_actor_from_class(unreal.SkyLight, unreal.Vector(0, 0, 4000), unreal.Rotator())
    sky.set_actor_label("LD_SkyLight")
    sky_component = sky.get_component_by_class(unreal.SkyLightComponent)
    sky_component.set_editor_property("intensity", 0.75)
    sky_component.set_editor_property("real_time_capture", True)
    ACTORS.spawn_actor_from_class(unreal.SkyAtmosphere, unreal.Vector(), unreal.Rotator()).set_actor_label("LD_SkyAtmosphere")

    fog = ACTORS.spawn_actor_from_class(
        unreal.ExponentialHeightFog,
        unreal.Vector(0, 0, -500),
        unreal.Rotator(),
    )
    fog.set_actor_label("LD_HeightFog")
    fog.get_component_by_class(unreal.ExponentialHeightFogComponent).set_editor_property("fog_density", 0.004)

    camera_location = unreal.Vector(-9000, -9000, 9800)
    camera_rotation = unreal.MathLibrary.find_look_at_rotation(camera_location, unreal.Vector(0, 0, 200))
    camera = ACTORS.spawn_actor_from_class(unreal.CameraActor, camera_location, camera_rotation)
    camera.set_actor_label("CAM_Portfolio_Isometric")
    camera_component = camera.get_component_by_class(unreal.CameraComponent)
    camera_component.set_editor_property("field_of_view", 42.0)

    world = unreal.EditorLevelLibrary.get_editor_world()
    world_settings = world.get_world_settings()
    game_mode = unreal.load_class(
        None,
        "/Game/ThirdPerson/Blueprints/BP_ThirdPersonGameMode.BP_ThirdPersonGameMode_C",
    )
    world_settings.set_editor_property("default_game_mode", game_mode)
    world_settings.set_editor_property("kill_z", -3000.0)

    if not LEVELS.save_current_level():
        raise RuntimeError("Could not save blockout level")
    unreal.EditorLoadingAndSavingUtils.save_dirty_packages(True, True)
    actor_count = len(ACTORS.get_all_level_actors())
    log(f"BUILD_COMPLETE map={MAP_PATH} actors={actor_count}")


try:
    build()
except Exception as exc:
    log("BUILD_FAILED " + repr(exc))
    log(traceback.format_exc())
    raise
