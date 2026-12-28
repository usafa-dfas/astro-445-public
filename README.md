# Astronautical Engineering Lesson Apps

Self-contained interactive HTML apps for lecture. The menu is `index.html` at the repo root.

This repo is public. GitHub Pages serves it directly from `main` at https://usafa-dfas.github.io/astro-445-public/.

## Apps
| Folder | App |
|---|---|
| `attitude-parameter-explorer/` | Lessons 3–5 attitude parameters: DCM, axis/angle, Euler angles, quaternion, linked |
| `gimbal-lock-explorer/` | Lesson 4 Euler-angle singularities: three-gimbal mechanism, slews past gimbal lock |
| `polhode-explorer/` | Torque-free rigid body: energy/momentum ellipsoids, angular velocity, polhode, and an inertial view of a box with the same inertias |
| `attitude-sensor-tour/` | Lesson 22 sensors: sun sensor, Earth horizon sensor, magnetometer, star tracker, fiber optic, ring laser and MEMS gyros, accelerometer; what each measures and leaves unknown, and a sensor-suite builder |
| `star-tracker-explorer/` | Lesson 22 attitude determination: Wahba's problem and Davenport's q-method with real stars, pointing vs roll accuracy, App. A sun sensor and magnetometer, gyro drift and star fixes |
| `attitude-actuator-explorer/` | Lesson 22 actuators: one slew with reaction wheels, CMGs, thrusters and torque rods side by side; saturation and dumping, wheel failure, CMG singularity, thruster limit cycle, rods and the field direction |
| `spinning-top-explorer/` | Lesson 23 spinning top: precession, nutation, turning points, Appendix A gyroscope |
| `misaligned-burn-simulator/` | Lesson 24 misaligned burn: bounded rates, epicycloid, impulse and pulse torques |
| `nutation-damping-explorer/` | Lesson 25 damping: no damper, −bω torque and App. B rotor damper side by side; oblate vs prolate |
| `gyrostat-explorer/` | Lesson 26 gyrostats: wheel momentum and the unstable band, effective major axis with a damper, momentum bias, wheel spin-up |
| `momentum-precession-explorer/` | Lesson 27 momentum precession: a steady torque on a momentum-bias platform, precession and nutation as a cycloid, three wheel sizes against a pointing requirement, wheel sizing chart, outside vs internal damping |
| `gravity-gradient-explorer/` | Lessons 28–29 gravity-gradient stabilization: the torque and its Lesson 28 appendix numbers, three satellites in the orbit frame or around the whole orbit, the k1–k3 stability map (option A vs B, gyroscopic-only region lost to damping), libration periods and growth rates |
| `libration-capture-explorer/` | Lesson 30 large-angle pitch: the phase plane with the separatrix, exact pendulum periods, a libration damper (ζ, time constant), capture from a tumble upright or inverted, and a capture map |
| `reaction-wheel-dynamics-explorer/` | Lesson 33 reaction-wheel plant model: the notes' nonlinear equations in the LVLH frame, a live torque budget, roll-to-yaw momentum migration (Appendix A), saturation and momentum dumping, and the three classic simulation mistakes |
| `linearization-explorer/` | Lesson 34 linearization: the nonlinear satellite beside its linear model, the 9×9 A and B as a heatmap with the pitch / roll–yaw split, the eigenvalues named by mode, a numerical-Jacobian check, and an operating point that is not an equilibrium |
| `lqr-design-explorer/` | Lesson 35 LQR: three one-axis designs by Bryson's rule or by hand, poles and root locus as Q/R sweeps, the Riccati solution beside the Appendix A closed forms, where the cost goes, units, ratio and robustness |
| `lqr-tuning-lab/` | Lesson 36 LQR tuning lab: the MATLAB script's 30° slew and disturbance on the nonlinear, torque-limited pitch axis, three designs scored against R1–R4, integral action and windup fixes, wheel-momentum weighting, the 3 × 9 gain and an error-quaternion calculator |
| `thruster-phase-plane/` | Lesson 38 on-off control: three satellites detumbled by a pitch thruster on the phase plane, P against PD switching laws, the sliding segment and capture, the slope trade of the switching line, the separatrix, and a parabolic coast-then-brake law (time-optimal and minimum-firing) |
| `limit-cycle-explorer/` | Lessons 39–40 limit cycles and deadbands: a thruster delay turns chattering into a limit cycle, predicted from the describing function and the gain margin and compared with the simulation, then removed by a deadband sized from d_min |

## Adding a lesson
1. Create a folder, e.g. `nutation-demo/`, and put the app in `nutation-demo/index.html`.
2. Copy the `<a class="card">` block in the root `index.html`, and change the link and text.
3. `git add . && git commit -m "Add nutation demo" && git push` to `main`. Pages redeploys the site a minute or two later.

Apps load Three.js and fonts from public CDNs, so viewers need an internet connection.

The Star Tracker Explorer embeds star positions from the [HYG database](https://github.com/astronexus/HYG-Database) (v4.1, CC BY-SA 4.0): the stars brighter than magnitude 5, with close pairs merged.

## Publishing
There is no build step or publish workflow. Pages is set to deploy from the `main` branch, `/ (root)` folder (Settings → Pages), so merging to `main` updates the site.

Every file in this repo is public, and so is its history on every branch. Never commit solutions, answer keys, quizzes, exams or other instructor-only material here, even on a branch. Those belong in the course's private instructor-only repo.
