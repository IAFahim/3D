# Round 1 · Changes required

Exact candidate: SHA-256 of SHA256SUMS `aecdaf9c0fb34a7acae0aac993b38e023f21aca9465d21a57fdbfb4ab9d90665`; 37 covered files. Three independent Astra 6.3 Ultra critics inspected this sealed revision. No approval or merge.

| Review | Verdict | Findings |
| --- | --- | --- |
| A | Changes required | Front ridge 575 vs 724 pixels, same roof nearly full width overhead; anisotropic registration. Collider missed both visible gable peaks on a horizontal X ray at Y=4 m, Z=0.25 m. |
| B | Changes required | Vertical aspect changed +25.7% relative in overhead registration; right wall offset about 27 px and front sill about 29 px. Blender collision missed upper gables and veranda beam. Found 73 opposed internal endcap pairs and no measured near-zenith switch/intermediate-azimuth check. |
| C | Changes required | Independent orthographic IoU 91.23% front, 85.07% right, 96.22% top; no common scale. Collider gables stop at 3.525 m while visible ridge reaches about 4.698 m. Door sweep needs proof: modeled 70 mm leaves and 2 mm central separation imply an estimated ~5 mm conflict near 5.7 degrees. |

All three verified the 1,024-instance captured coverage and the 42 recorded timed renders. The worst forced frame was 515.65 ms; the worst automatic frame was 104.15 ms, including synchronous readback at 1080p on the specified software renderer. They audited the recorded evidence rather than rerunning timings concurrently. This does not waive the geometry, collision, or reference defects.

Next: generate a coherent set of three true orthos at one scale, repair the collision shell and door clearance, remove redundant hidden faces, and verify distant view transitions before sealing the next candidate.
