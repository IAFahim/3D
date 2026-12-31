from pathlib import Path
import json,hashlib
p=Path(__file__).resolve().parent
s=json.loads((p/"stock.json").read_text());c=json.loads((p/"corrected.json").read_text())
assert s["arm"]=="stock" and c["arm"]=="corrected"
for k in ("godot","exterior_owners","assembled_owners","selected_counts","capsule"):
    assert s[k]==c[k],k
assert len(s["owner_rays"])==len(c["owner_rays"])==30
assert all(a["x"]==b["x"] and a["z"]==b["z"] and a["upper"]==b["upper"] for a,b in zip(s["owner_rays"],c["owner_rays"]))
assert all(s["owner_rays"][i]["deck"] and not c["owner_rays"][i]["deck"] for i in range(25))
max_boundary_delta=0.
for a,b in zip(s["owner_rays"][25:],c["owner_rays"][25:]):
    assert a["x"]==b["x"] and a["z"]==b["z"] and a["upper"]==b["upper"]
    da,db=a["deck"],b["deck"]
    assert bool(da)==bool(db)
    if da:
        assert da["owner"]==db["owner"]=="Rain lane clear deck 0" and da["normal_y"]==db["normal_y"]==1.
        d=abs(da["y"]-db["y"]);max_boundary_delta=max(d,max_boundary_delta);assert d<=1e-6
endpoint_delta=0.
for k,name in (("deck","Rain lane clear deck 0"),("plinth","Lightwell plinth")):
    a,b=s["endpoint_exact_owner_pair"][k],c["endpoint_exact_owner_pair"][k]
    assert a["owner"]==b["owner"]==name and a["normal_y"]==b["normal_y"]==1.
    d=abs(a["y"]-b["y"]);endpoint_delta=max(endpoint_delta,d);assert d<=1e-6
assert len(s["grid"])==len(c["grid"])==35*77
errors=[]
max_d=0.
for a,b in zip(s["grid"],c["grid"]):
    if a[:2]!=b[:2] or a[3]!=b[3] or (a[2] is None)!=(b[2] is None):
        errors.append((a,b));continue
    if a[2] is not None:
        d=abs(a[2]-b[2]);max_d=max(max_d,d)
        if d>1e-6:errors.append((a,b))
assert not errors,errors[:30]
assert s["grid_counts"]==c["grid_counts"]
assert len(s["route"])==len(c["route"])==14
for a,b in zip(s["route"],c["route"]):
    if a["type"]=="standing":
        assert a["waypoint"]==b["waypoint"] and a["position"]==b["position"] and abs(a["support_y"]-b["support_y"])<=1e-6
        expected={"Standalone street slice"} if a["waypoint"] in (0,1) else ({"Entry first half riser"} if a["waypoint"]==3 else {"Rain lane clear deck 0","Lightwell plinth"})
        assert a["owner"] in expected and b["owner"] in expected
    else:assert a==b and a["safe"]==1. and a["unsafe"]==1.
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
r={"scope":"Actual Godot static localized support/capsule shape cast; explicit step lifts, not full controller/continuous whole-route or building safety.",
   "raw_stock_sha":sha(p/"stock.json"),"raw_corrected_sha":sha(p/"corrected.json"),
   "original_exterior_sha":sha(p.parent.parent/"Aftabnagar-Exterior.glb"),"corrected_exterior_sha":sha(p.parent/"Aftabnagar-Exterior.glb"),
   "unchanged_kit_sha":sha(p.parent.parent/"Aftabnagar-Optional-Core.glb"),"native_script_sha":sha(p/"entry_proof.gd"),
   "dual_top_stock":25,"dual_top_corrected":0,"upper_support_retained":25,"boundary_controls_retained":5,
   "identical_sampled_grid_masks":len(s["grid"]),"grid_counts":s["grid_counts"],"max_support_height_delta_m":max_d,
   "max_boundary_height_delta_m":max_boundary_delta,"endpoint_exact_owner_pair":[s["endpoint_exact_owner_pair"],c["endpoint_exact_owner_pair"]],"max_endpoint_owner_height_delta_m":endpoint_delta,"numerical_height_tolerance_m":1e-6,"matched_waypoint_supports":4,"matched_clear_forward_reverse_casts":10,"godot":s["godot"]}
assert r["original_exterior_sha"]=="75a289105ddfb6fbaa240651f2deff9eb403b0ead7407be6d0602ad5bd1ffdc7"
assert r["corrected_exterior_sha"]=="6d97d054eee36b2f103083c63663fe4148e7b731902e3f8e62e507d2f7ddc3d1"
assert r["unchanged_kit_sha"]=="d1661b50031c8e552bb59fe96e59ff70035b507550ad508652fc7bdafa0d5d5a"
(p/"comparison.json").write_text(json.dumps(r,indent=2)+"\n")
print("ENTRY_NATIVE_COMPARE_PASS",json.dumps(r,sort_keys=True))
