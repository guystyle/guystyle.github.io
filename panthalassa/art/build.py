"""Emit SPRITE_META + ICON_ART JS for panthalassa.html (pixel-art rebuild)."""
import sys, os, json, base64
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image
import ships3, ships4, ships5, ffx, icons

S = ships3
S.e_raider = ships5.e_raider
S.e_gunship = ships5.e_gunship
S.e_interceptor = ships5.e_interceptor
S.e_swarm = ships4.e_swarm
S.ally_destroyer = ships4.ally_destroyer

# name -> (builder, pixel scale K)
SPRITES = [
    ('ship_tonatiuh', S.ship_tonatiuh, 4),
    ('ship_prophet', S.ship_prophet, 4),
    ('ally_scout', S.ally_scout, 2),
    ('ally_destroyer', S.ally_destroyer, 2),
    ('ally_lancer', S.ally_lancer, 2),
    ('ally_tender', S.ally_tender, 2),
    ('e_drone', S.e_drone, 2),
    ('e_swarm', S.e_swarm, 2),
    ('e_drone_rust', S.e_drone_rust, 2),
    ('e_interceptor', S.e_interceptor, 2),
    ('e_gunship', S.e_gunship, 2),
    ('e_raider', S.e_raider, 2),
    ('e_bio_drone', S.e_bio_drone, 2),
    ('e_bio_stinger', S.e_bio_stinger, 2),
    ('e_bio_carrier', S.e_bio_carrier, 2),
    ('e_guardian', S.e_guardian, 2),
    ('boss_leviathan', S.boss_leviathan, 4),
    ('boss_golem', S.boss_golem, 4),
    ('boss_ancient', S.boss_ancient, 4),
    ('gem_s', ffx.gem_s, 2), ('gem_m', ffx.gem_m, 2), ('gem_l', ffx.gem_l, 2), ('gem_rare', ffx.gem_rare, 2),
    ('p_bolt', ffx.p_bolt, 2), ('p_bolt_v', ffx.p_bolt_v, 2), ('p_slug', ffx.p_slug, 2), ('p_orb', ffx.p_orb, 2),
    ('p_torp', ffx.p_torp, 2), ('p_ally_bolt', ffx.p_ally_bolt, 2), ('p_ally_slug', ffx.p_ally_slug, 2),
    ('p_ally_torp', ffx.p_ally_torp, 2), ('p_ally_orb', ffx.p_ally_orb, 2), ('p_mine', ffx.p_mine, 2),
    ('fx_spark', ffx.fx_spark, 2), ('fx_muzzle', ffx.fx_muzzle, 2), ('fx_bubble', ffx.fx_bubble, 2),
    ('fx_shield', ffx.fx_shield, 4),
    ('boom0', lambda: ffx.boom(0), 4), ('boom1', lambda: ffx.boom(1), 4), ('boom2', lambda: ffx.boom(2), 4),
    ('boom3', lambda: ffx.boom(3), 4), ('boom4', lambda: ffx.boom(4), 4),
    ('pk_repair', ffx.pk_repair, 2), ('pk_shield', ffx.pk_shield, 2), ('pk_bomb', ffx.pk_bomb, 2),
    ('drone_ally', ffx.drone_ally, 2), ('turret_base', ffx.turret_base, 2),
    ('turret_barrel', ffx.turret_barrel, 2), ('turret_barrel_v', lambda: ffx.turret_barrel(True), 2),
    ('bg_rock0', ffx.bg_rock0, 2), ('bg_rock1', ffx.bg_rock1, 2), ('bg_rock2', ffx.bg_rock2, 2),
    ('bg_rock3', ffx.bg_rock3, 2), ('bg_rock4', ffx.bg_rock4, 2), ('bg_rock5', ffx.bg_rock5, 2),
    ('bg_rock_g0', ffx.bg_rock_g0, 2), ('bg_rock_g1', ffx.bg_rock_g1, 2),
    ('bg_rock_g2', ffx.bg_rock_g2, 2), ('bg_rock_g3', ffx.bg_rock_g3, 2),
    ('bg_kelp0', ffx.bg_kelp0, 2), ('bg_kelp1', ffx.bg_kelp1, 2), ('bg_kelp2', ffx.bg_kelp2, 2),
    ('bg_coral0', ffx.bg_coral0, 2), ('bg_vent', ffx.bg_vent, 2), ('bg_ruin0', ffx.bg_ruin0, 2),
    ('bg_dome', ffx.bg_dome, 2), ('bg_jelly', ffx.bg_jelly, 2),
    ('bg_fish0', ffx.bg_fish0, 2), ('bg_fish1', ffx.bg_fish1, 2), ('bg_fish2', ffx.bg_fish2, 2),
    ('ui_plate', ffx.ui_plate, 2), ('ui_btn', ffx.ui_btn, 2), ('ui_reticle', ffx.ui_reticle, 2),
]


def main():
    meta = {}
    total = 0
    for name, fn, k in SPRITES:
        p = fn()
        b64 = p.b64(1)
        total += len(b64)
        meta[name] = {
            'src': 'data:image/png;base64,' + b64,
            'w': p.w * k, 'h': p.h * k, 'aw': p.w, 'ah': p.h,
            'ax': p.w * k / 2, 'ay': p.h * k / 2, 'face': 'right',
        }
    js = 'const SPRITE_META = ' + json.dumps(meta, separators=(',', ':')) + ';'
    open('/workspace/tmp/art2/out_sprite_meta.js', 'w').write(js)
    print('sprites', len(meta), 'b64 bytes', total, 'js bytes', len(js))

    ico = {}
    for k, p in icons.all_icons().items():
        ico[k] = 'data:image/png;base64,' + p.b64(1)
    ijs = 'const ICON_ART = ' + json.dumps(ico, separators=(',', ':')) + ';'
    open('/workspace/tmp/art2/out_icons.js', 'w').write(ijs)
    print('icons', len(ico), 'js bytes', len(ijs))


if __name__ == '__main__':
    main()
