# Apex Legends | Season 31 1080p low-latency videoconfig

Updated 2026-12-27 for Season 31. This is the verified low-latency `videoconfig.txt` for frame drops and input latency. Resolution stays 1920 x 1080.

Current config: [Season 31/videoconfig.txt](Season%2031/videoconfig.txt). The [Season 18 original](Season%2018/videoconfig.txt) is kept for historical comparison.

## Apply the config

1. Close the game and back up `%USERPROFILE%\Saved Games\Respawn\Apex\local\videoconfig.txt`. If the file is Read-Only, clear that flag first.
2. Copy [Season 31/videoconfig.txt](Season%2031/videoconfig.txt) to `%USERPROFILE%\Saved Games\Respawn\Apex\local\videoconfig.txt`.
3. After copying, set that file to **Read-Only** so the game or launcher cannot overwrite it.
4. Set the Steam or EA app launch options below, then start the game and confirm resolution, fullscreen, and the FPS cap.

If Saved Games is redirected, use the actual `local` folder. To restore, clear Read-Only and put the backup from step 1 back in place.

## 2026-12-27 fixes

| Setting | Value | Purpose |
| --- | --- | --- |
| `setting.nowindowborder` + `setting.fullscreen` | `"0"` + `"1"` | True exclusive fullscreen |
| `setting.mat_antialias_mode` | `"0"` | TSAA off |
| `setting.csm_enabled` | `"0"` | Cascaded shadow maps off |
| `setting.cl_ragdoll_self_collision` | `"0"` | Ragdoll self-collision off |

The rest of this file also sets 1080p, VSync off, volumetric lighting and fog off, shadows off, and `configversion` 10.

## Launch options

Keep only one FPS cap in the Steam or EA app launch options. Check whether the driver or RTSS is also limiting FPS.

1080p, 269 FPS cap:

```text
-novid +fps_max 269 +lobby_max_fps 60 -no_render_on_input_thread
```

1080p, 240Hz monitor (for example RTX 4060 Ti 16GB): use the same `videoconfig.txt`.

- With G-Sync: `+fps_max 237`
- Without G-Sync: `+fps_max 240`

240Hz example (G-Sync):

```text
-novid +fps_max 237 +lobby_max_fps 60 -no_render_on_input_thread
```

240Hz example (no G-Sync):

```text
-novid +fps_max 240 +lobby_max_fps 60 -no_render_on_input_thread
```

## Older tool and historical file

[build_profile.py](build_profile.py) can still build a reversible 1080p candidate from the installed config, but it does not write every field in this version. Prefer [Season 31/videoconfig.txt](Season%2031/videoconfig.txt).

The [Season 18 original](Season%2018/videoconfig.txt) already used 1080p with VSync and anti-aliasing off. This version does not keep the old `configversion` 7, `stream_memory` 0, or `gamma` 0.85 values.

## References

[EA graphics settings](https://help.ea.com/en/articles/apex-legends/best-settings-pc/) · [EA FPS cap](https://help.ea.com/en/articles/apex-legends/change-and-cap-fps/)
