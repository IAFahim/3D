# Godot 4.8 scoped native results — Haat ramp crest

Exact original, first unsuccessful alternative, and refined candidate logs. Initial harness corrections and failed alternative are disclosed, not counted as passes. The fixture uses a test-only exterior grade and is not a shipped controller.

## Exact published base

### original-surface.log (SHA-256 `cd2bc73b2f1755f8a3e0c325b5eee2575705dc0feeaf08d9776566fc792f3adf`)

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

PASS surfaces original rays=90 outside=20 deck_jump_max=0.03517466783524 toe_max_error=0.00007881738923 max_error=0.00009996273301
```

### original-full.log (SHA-256 `0840f9995d25ce74a69a174918649dfafec100baf469ab308be7066040c8f533`)

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

FAIL original full foot gap 0.01233969211578 at y=0.15402138233185 pos=(-0.000001, 1.061361, 2.902004) moves=113 support=113 path=1.04799556732178 maxgap=0.00933153510094
```

### original-kit.log (SHA-256 `6989b92b60ef86ba39c75de32a3479937d6489cf7ae371e8d375456156b7691a`)

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

FAIL original kit foot gap 0.01233969211578 at y=0.15402138233185 pos=(-0.000001, 1.061361, 2.902004) moves=113 support=113 path=1.04799556732178 maxgap=0.00933153510094
```

### original-nograde.log (SHA-256 `286f2c21afc130846d56b4adc1ba1cfbb16b69de11a3c08fcf85f680e1245ffe`)

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

PASS no grade original
```

### original-noramp.log (SHA-256 `0b2711bf3f6269d2bafa555706b65e62839d3ebee28b0e8971a268fe333b5db4`)

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

PASS missing ramp center support (0.0, 0.895176, 3.57) moves=38 prior=38 removed=8
```

### original-corecounter.log (SHA-256 `bc044911cb4cf1140feea33442d46de1127b2e0491bd06f920a5447ef22ff23d`)

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

FAIL original corecounter foot gap 0.01233969211578 at y=0.15402138233185 pos=(-0.000001, 1.061361, 2.902004) moves=113 support=113 path=1.04799556732178 maxgap=0.00933153510094
```

### original-kitcounter.log (SHA-256 `8e325e47a67542e148f6765b9937f6dda100151ddfb7267181793b1c2d613bb7`)

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

FAIL original kitcounter foot gap 0.01233969211578 at y=0.15402138233185 pos=(-0.000001, 1.061361, 2.902004) moves=113 support=113 path=1.04799556732178 maxgap=0.00933153510094
```

## First alternative, flat cap (not adopted)

### candidate-full.log (SHA-256 `4861663a706a9d409f0c679d01db97fc0d1f71d69fb129b64c6eac936cfbdd7a`)

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

FAIL candidate full actual nonfloor collision Native_Structural shell · PixPal normal=(-0.000146, -0.999462, -0.032806) contact=(-0.00003, 0.2235, 2.59) shape=0 pos=(-0.000002, 1.118468, 2.608712) moves=936 support=936 path=9.24998987745494 maxgap=0.00690944075584
```

### candidate-kit.log (SHA-256 `f179bfe2efa06323a3fdd9dfda5cec688a8c936c552acef720c13fb42d564906`)

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

FAIL candidate kit actual nonfloor collision Native_Structural shell · PixPal normal=(-0.000146, -0.999462, -0.032806) contact=(-0.00003, 0.2235, 2.59) shape=0 pos=(-0.000002, 1.118468, 2.608712) moves=936 support=936 path=9.24998987745494 maxgap=0.00690944075584
```

## Refined candidate (proposed draft)

### candidate-surface.log (SHA-256 `0246123a31d53797aca7b52da017c889ffe0ab2dc196c4b34529e66d14c41962`)

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

PASS surfaces candidate rays=90 outside=20 deck_jump_max=0.00045448541641 toe_max_error=0.00000006136569 max_error=0.00000006383116
```

### candidate-full.log (SHA-256 `d212876fae4beb711b5ecbbb7648b26826ad936ab04c04b70bce173c7bdce7d8`)

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

PASS natural roundtrip candidate full moves=1070 support=1071 path=10.6000006254762 maxgap=0.00690944075584 minnormal=0.95630443096161 end=(-0.0, 0.895161, 3.95)
```

### candidate-kit.log (SHA-256 `737b0e2741bc61cc9fd322d8a082cc47cc17a77efe5a717e495c2f7171c33927`)

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

PASS natural roundtrip candidate kit moves=1070 support=1071 path=10.6000006254762 maxgap=0.00690944075584 minnormal=0.95630443096161 end=(-0.0, 0.895161, 3.95)
```

### candidate-nograde.log (SHA-256 `b4d2dc1a3437324b4d6d271aec14f8436095b89c83692e64a682dee8b7c44d60`)

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

PASS no grade candidate
```

### candidate-noramp.log (SHA-256 `0b2711bf3f6269d2bafa555706b65e62839d3ebee28b0e8971a268fe333b5db4`)

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

PASS missing ramp center support (0.0, 0.895176, 3.57) moves=38 prior=38 removed=8
```

### candidate-corecounter.log (SHA-256 `4d06d33415b8a8704af3425d3863927265076432c5177f6fed6fa9a490a8fc8b`)

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

PASS corecounter crossing candidate moves=630 supports=631
```

### candidate-kitcounter.log (SHA-256 `783114e11c3fe01c3eb064986906b7ab5b0bd3315dfd03745ee96268a7aad243`)

```text
Godot Engine v4.8.stable.official.6b1d9928d - https://godotengine.org

PASS actual counter block candidate pos=(2.5, 1.118675, 0.7101) moves=584 support=584
```

