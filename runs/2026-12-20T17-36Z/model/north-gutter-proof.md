# Char Shaluk north gutter visual attachment — scoped draft repair

**Draft, not approved.** In the original exact published exterior (`db41ff33f38a97a6d2840e170cabf8bf00ab7319266b91031d52b73f67775aea`), the north visual downpipe and fascia were separated by 40.4997 mm in nine native ray samples. This is a modeled attachment gap, not a demonstrated drainage failure.

A single 80 × 18 × 52.5 mm solid rooflight-material connector spans the gap in glTF coordinates x 0.16–0.24, y 5.579–5.597, z −8.092 to −8.0395 m. Exact native mesh contact demonstrates 5.949974–5.950928 mm overlap at the two ends across 9 sampled locations. The original surfaces themselves remain unchanged; all nine south gap samples remain 80.499887 mm and no connector was added there.

The candidate exterior SHA-256 is `302c6ddd43c1f4746c9c0db3f2b5c746fa347adc6f9317f0aa0cf3c95e6a5e36`; all 711 original owners, mesh/accessor/view records, material/texture/sampler/animation records and original 541,132-byte BIN prefix are unchanged. Exactly one mesh with 12 triangles was appended. Optional classroom SHA-256 `e65348bde1bcd4f7e2eac5ef7f2b8d1ad022ff1dca3254d12a08638b1960fa58` remains identical. The new connector is above the existing ground and gallery standing-route envelope; the existing full routes were not replayed for this attachment-only change.

The reopened editable Blender source SHA-256 `de47cf39ac450960590a70553a519f16b0d65d1ed9cee2299865c9ea9ebd99ed` preserves all 793 original object records, adds one new mesh, and preserves all 22 material graphs and four packed image contents and decoded pixels. Four inherited packed-image path descriptors were made relative without changing image bytes. The selected-only Blender export matches the appended GLB's 12 oriented world-position, normal and UV triangles at 10 µm quantization, including texture and sampler identities. Selected export SHA-256 `76a65cfbdcff2c1d40a381de31678e1f27dfd03196ab5c8d295bfa8eae67e0e2`. Three independent scoped reviews accepted both geometry and final path-clean source. Matched [before](../render/north-gutter-before.png) and [after](../render/north-gutter-after.png) render the actual Blender models with equal camera/lighting settings. The first camera hid the gap; the final side comparison exposes it.

## Actual Godot 4.8 receipts

Copy the previous exterior from exact draft [c64bf8a](https://github.com/IAFahim/3D/blob/c64bf8a4c73f01cb0c358e3d058753dd0f1b3c27/runs/2026-12-20T17-36Z/model/Chars-Exterior.glb) as original.glb; current corrected exterior as candidate.glb; the [project](north-gutter-project.godot) as project.godot and [test](north-gutter-contact.gd) as contact.gd. Import Godot 4.8 headless; run `godot --headless --path . --script contact.gd -- original` and the candidate case. Initial target matching failed because Godot maps ".001" to "_001"; the final exact names bind and both final cases exit 0. The original unused embed sentinel is not a physical measurement. The removal control excludes the connector collision layer; it is not a separate deletion run.

### Original (exit 0)
```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

TARGET NAME Drip gutter and insulated fascia
TARGET NAME Drip gutter and insulated fascia_001
TARGET NAME Working rainwater visual downpipe
TARGET NAME Working rainwater visual downpipe_001
PASS arm=original meshes=711 north=9 samples gap 0.04049968719482..0.04049968719482 embed=inf..0.0 south=9 samples gap 0.08049988746643..0.08049988746643
```

### Candidate (exit 0)
```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

TARGET NAME Drip gutter and insulated fascia
TARGET NAME Drip gutter and insulated fascia_001
TARGET NAME Working rainwater visual downpipe
TARGET NAME Working rainwater visual downpipe_001
TARGET NAME North gutter visual connector
PASS arm=candidate meshes=712 north=9 samples gap 0.04049968719482..0.04049968719482 embed=0.00594997406006..0.00595092773438 south=9 samples gap 0.08049988746643..0.08049988746643
```

This models a solid decorative attachment, not hollow plumbing, fluid behavior, drainage performance, structural safety, a general runtime controller or whole-building approval.
