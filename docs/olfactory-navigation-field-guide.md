---
layout: course
title: "Olfactory Navigation Field Guide"
page_class: field-guide-page
description: "How a robot finds an odour source: chemotaxis, surge and cast, olfactory inertial odometry, infotaxis, flux mapping, learned and vision-guided search. Each family has an animation, its cost and memory, and how it treats a blank in the plume."
keywords:
  - machine olfaction
  - olfactory robotics
  - odour source localisation
  - odor source localization
  - gas source localization
  - chemotaxis
  - surge and cast
  - infotaxis
  - olfactory inertial odometry
  - plume tracking
# A reference page, not a module: it is in the menu and the site map, and in no reading track.
# The body is HTML kept as written, so it sits inside a nomarkdown block. Its styles are in
# _sass/field-guide.scss and its animations in assets/field-guide/.
---

{::nomarkdown}
<div class="field-guide">
<div class="bar"></div>
<p class="lede">A field guide to how a robot finds an odour source, organised by what each method has to carry: nothing, a wind vane, a pose estimate, a dispersion model, or a training set.</p>
<p class="meta">Compiled 19 December 2026. Animations are from a toy 2-D filament simulator written for this page; they illustrate behaviour and are not reproductions of published results.</p>

<figure>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="{{ '/assets/field-guide/race.png' | relative_url }}"><img src="{{ '/assets/field-guide/race.gif' | relative_url }}" alt="Four panels on the same plume: chemotaxis wanders, surge and cast, surge and spiral and infotaxis reach the source." width="720" height="540"></picture>
<figcaption>Same plume, same start, four strategies. Chemotaxis never leaves the bottom of the frame; the two wind-following strategies and infotaxis get home by different routes.</figcaption>
</figure>

<ul class="toc">
<li><a href="#shift">What moved in 2025–26</a></li>
<li><a href="#physics">The physics that decides the ranking</a></li>
<li><a href="#chemo">Chemotaxis</a></li>
<li><a href="#anemo">Surge, cast and spiral</a></li>
<li><a href="#oio">Olfactory inertial odometry</a></li>
<li><a href="#belief">Infotaxis and belief-based search</a></li>
<li><a href="#transport">Mapping and transport methods</a></li>
<li><a href="#learned">Learned policies</a></li>
<li><a href="#semantic">Semantic and multimodal search</a></li>
<li><a href="#table">Cost and capability table</a></li>
<li><a href="#toy">Toy benchmark</a></li>
<li><a href="#new">Four algorithms worth trying</a></li>
<li><a href="#refs">Sources</a></li>
</ul>

<h2 id="shift">What moved in 2025–26</h2>
<div class="bar"></div>
<p class="note">How deeply each source was read: the STAR and German-tank papers as full text; the OIO methodology paper and Chasing Ghosts as an automatic summary of their full text, marked <span class="nr">s</span>; every citation marked <span class="nr">a</span> from its abstract, record or search excerpt only. Check an exact number against the paper before reusing it. Complexity entries were derived for this page from each algorithm's definition.</p>
<ul>
<li><strong>Reactive and cognitive methods are merging.</strong> A hybrid of the Fast-Cognitive search replaces its continuous, uncertainty-weighted mix of exploring and exploiting with a switch triggered by each detection. In river trials it reports 86% success and less than half the travel of Fast-Cognitive (<a href="https://arxiv.org/pdf/2607.13853">Magalhães, Baptista &amp; Marques 2026</a><span class="nr">a</span>).</li>
<li><strong>Transport is replacing concentration as the quantity to reason about.</strong> STAR ranks candidate regions by net outward gas flux, which separates a real source from a pocket where gas only accumulates (<a href="https://arxiv.org/pdf/2612.05331">Wang, Zheng &amp; Chen 2026</a>). A parallel line maps the airflow online and drives an advection-diffusion forward model with it (<a href="https://arxiv.org/pdf/2611.25067v1">Mapping the Wind to Find the Source, 2026</a><span class="nr">a</span>).</li>
<li><strong>Memory is now treated as the main design variable.</strong> For odour, the best memory length tracks the last blank (<a href="https://elifesciences.org/reviewed-preprints/102906.pdf">Rando et al., eLife</a><span class="nr">a</span>). For wind, holding the direction sensed at first contact rescues surge-followers after a reversal (<a href="https://arxiv.org/pdf/2610.20970">Shen &amp; Shigaki 2026</a><span class="nr">a</span>), and free-flying flies appear to keep such a memory (<a href="https://www.biorxiv.org/content/10.64898/2026.04.05.716000.full.pdf">Houle, Lopez &amp; van Breugel 2026</a><span class="nr">a</span>).</li>
<li><strong>Calibration-free likelihoods.</strong> Rank-based gas features make Bayesian source estimation indifferent to sensor gain and nonlinearity, which matters for drifting MOX arrays (<a href="https://arxiv.org/html/2605.13208">Calibration-Free Gas Source Localization, 2026</a><span class="nr">a</span>; <a href="https://arxiv.org/pdf/2608.28214">multi-robot version, 2026</a><span class="nr">a</span>).</li>
<li><strong>Vision-language priors.</strong> Semantic cues about what could plausibly emit the gas are entering the estimator itself, not only the planner (<a href="https://arxiv.org/abs/2501.12812v1">Ojeda, Monroy &amp; Gonzalez-Jimenez 2025</a><span class="nr">a</span>; <a href="https://activep-ws.github.io/accepted_papers/16_Semantic_GSL_Semantically_G.pdf">Park et al. 2026</a><span class="nr">a</span>).</li>
<li><strong>Quasi-optimal policies exist as yardsticks.</strong> POMDP solvers now give near-optimal search policies on realistic turbulent flows and beat every heuristic tested, infotaxis included (<a href="https://arxiv.org/abs/2207.04277">Heinonen et al. 2023</a><span class="nr">a</span>; <a href="https://arxiv.org/html/2502.21258v2">Heinonen et al. 2025</a><span class="nr">a</span>). The same group has moved on to moving sources (<a href="https://arxiv.org/abs/2604.13121">Carbone et al. 2026</a><span class="nr">a</span>).</li>
<li><strong>Everything needed for plume tracing now fits on 50 g.</strong> A 51 g quadrotor with a MOX bout detector and onboard airflow estimation reached the source region in 8 of 8 indoor trials and passed within 1 m in 2 of 4 outdoor trials (<a href="https://doi.org/10.1002/adrr.70200">Thomas et al. 2026</a><span class="nr">a</span>).</li>
<li><strong>Bilateral timing is on hardware.</strong> Flies read the direction of odour motion from the delay between their antennae (<a href="https://doi.org/10.1038/s41586-022-05423-4">Kadakia et al. 2022</a><span class="nr">a</span>). Chasing Ghosts steers a UAV from the delay between two chemical sensors, with no anemometer (<a href="https://arxiv.org/pdf/2602.19577">France et al. 2026</a><span class="nr">s</span>).</li>
<li><strong>The arrival decision has its own estimator.</strong> The German-tank bound treats <em>have I arrived?</em> as estimating the top of a range from its largest sample, with an exact confidence bound and two numbers of state (<a href="https://arxiv.org/pdf/2610.34583">France 2026</a>). The search for this page found no other 2025–26 paper whose subject is the stopping decision.</li>
</ul>

<h2 id="physics">The physics that decides the ranking</h2>
<div class="bar"></div>
<p>Why does the literature disagree on which search algorithm works best? Much of the answer lies in the differences between three flow regimes.</p>
<ul>
<li><strong>Gradient regime.</strong> Close to the source, in still or slow air, or in viscous flow, the time-averaged concentration rises smoothly toward the emitter. Gradient climbing works and is cheap.</li>
<li><strong>Intermittent regime.</strong> In turbulent flow at range, odour arrives as whiffs separated by blanks. The instantaneous gradient does not point at the source, and a zero reading is the common case. Wind direction and the timing of whiffs carry the information.</li>
<li><strong>Recirculating regime.</strong> Indoors and around obstacles, the local wind does not point at the source either, and gas pools in dead zones. High concentration stops implying proximity.</li>
</ul>
<p>One way to infer which regime an algorithm was designed for is to observe what it does when the scent disappears. Chemotaxis treats a blank as missing data. In surge and cast, as in the bout detector of the OIO flight stack, it triggers an action. In infotaxis the absence of a detection is itself evidence.</p>

<h2>The algorithm families</h2>
<div class="bar"></div>

<h3 id="chemo">Chemotaxis</h3>
<p>To climb a concentration gradient we first have to estimate it. We can compare two sensors at different locations (tropotaxis) or successive readings along the robot's path (klinotaxis). Extremum-seeking control and most swarm optimisers for odour search implement variations of this idea.</p>
<figure>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="{{ '/assets/field-guide/chemotaxis.png' | relative_url }}"><img src="{{ '/assets/field-guide/chemotaxis.gif' | relative_url }}" alt="A robot with two sensors steers within the plume, then random-walks once it meets a blank." width="720" height="540" loading="lazy"></picture>
<figcaption>In a filament plume the bilateral difference steers the robot along individual puffs, not toward the source. Once a blank arrives there is nothing to follow.</figcaption>
</figure>
<dl class="spec">
<div><dt>Per-step time</dt><dd><span class="m">O(1)</span>, or <span class="m">O(w)</span> for a smoothing window of length <span class="m">w</span></dd></div>
<div><dt>Memory</dt><dd><span class="m">O(1)</span> to <span class="m">O(w)</span></dd></div>
<div><dt>Needs</dt><dd>One or two chemical sensors. No wind, pose or model.</dd></div>
<div><dt>In a blank</dt><dd>No gradient exists. Falls back to a random walk or holds heading.</dd></div>
<div><dt>Complex plumes</dt><dd>Poor. Climbs to local maxima: eddies, accumulation pockets, the nearer of two sources.</dd></div>
<div><dt>Strengths</dt><dd>Runs on any microcontroller. Correct tool for the last metre, for still air, and for diffusion-dominated media.</dd></div>
<div><dt>Weaknesses</dt><dd>Fails at range in turbulence. Sensitive to sensor response time and to left/right sensor mismatch.</dd></div>
</dl>

<h3 id="anemo">Surge, cast and spiral</h3>
<p>In the moth strategy, formalised as cast-and-surge by Balkovsky &amp; Shraiman (2002, PNAS), a whiff prompts the robot to surge upwind. When it loses contact it searches across the wind in an expanding zigzag (cast) or an outward spiral. Lochmatter and colleagues compared the two in 2008. Notice that scent tells the robot when to change its behaviour. All of the directional information comes from the wind.</p>
<figure>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="{{ '/assets/field-guide/surge_cast.png' | relative_url }}"><img src="{{ '/assets/field-guide/surge_cast.gif' | relative_url }}" alt="Robot surges upwind on each whiff and zigzags crosswind when the plume is lost." width="720" height="540" loading="lazy"></picture>
<figcaption>Teal dots mark whiffs. Each crosswind leg is the robot recovering a plume that meandered away.</figcaption>
</figure>
<figure>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="{{ '/assets/field-guide/surge_spiral.png' | relative_url }}"><img src="{{ '/assets/field-guide/surge_spiral.gif' | relative_url }}" alt="Robot surges upwind and flies outward spirals when it loses the plume." width="720" height="540" loading="lazy"></picture>
<figcaption>The spiral variant needs no guess about which side the plume went, at the price of covering ground it has already searched.</figcaption>
</figure>
<dl class="spec">
<div><dt>Per-step time</dt><dd><span class="m">O(1)</span>. A bout detector on a MOX signal adds a couple of exponential filters per sample.</dd></div>
<div><dt>Memory</dt><dd><span class="m">O(1)</span>: time since last whiff, cast side, leg index</dd></div>
<div><dt>Needs</dt><dd>Wind direction, from an anemometer or inferred from airframe drag and attitude. A chemical sensor fast enough to resolve whiffs. Chasing Ghosts replaces the anemometer with a heading computed from the delay between two chemical sensors.</dd></div>
<div><dt>In a blank</dt><dd>The blank is the cue. A timeout decides when a gap inside the plume becomes "plume lost", and that timeout is the critical hyperparameter. In the toy runs below the best value flips from 1 step on a dense plume to 7 on a sparse one. The alternative to a timeout is a bout detector that compares a fast and a slow moving average of the signal, as flown on MOX sensors in Chasing Ghosts.</dd></div>
<div><dt>Complex plumes</dt><dd>Good in open, steady wind. Breaks when wind does not point at the source: recirculation behind obstacles, and wind reversals where old odour arrives with new wind.</dd></div>
<div><dt>Strengths</dt><dd>Fastest method when signal is plentiful. Reactive search gave shorter paths than infotaxis at high pheromone dose on a moth-antenna robot (<a href="https://doi.org/10.1371/journal.pcbi.1003861">Voges et al. 2014</a><span class="nr">a</span>).</dd></div>
<div><dt>Weaknesses</dt><dd>Overshoots the source and then searches clean air upwind. Cannot declare arrival. No notion of a second source.</dd></div>
<div><dt>Recent</dt><dd>A "hold gate" that freezes the wind direction at first contact while the live wind points more than 90° away raised a published moth model's success by 10.8 points over 60 reversing flows, and cost it 5 points in steady wind (<a href="https://arxiv.org/pdf/2610.20970">Shen &amp; Shigaki 2026</a><span class="nr">a</span>). Flies add a direction cue that needs no wind sensor: the motion of odour across the two antennae, read from inter-antennal timing (<a href="https://doi.org/10.1038/s41586-022-05423-4">Kadakia et al. 2022</a><span class="nr">a</span>).</dd></div>
</dl>

<h3 id="oio">Olfactory inertial odometry</h3>
<p>By analogy with visual-inertial odometry, France &amp; Daescu (2025) use an extended Kalman filter to combine chemical measurements with inertial or joint kinematics. A localisation policy then acts on the estimated state. The two hardware papers use different policies.</p>
<ul>
<li><strong>Arm.</strong> A 5-DoF arm carries two sensors on its fingertip and averages them into an RSSI-style signal. Three policies are compared: climb that signal directly; a belief map that treats each reading as a sphere of possible source positions and intersects the last five; and Expected SARSA over six acceleration directions (<a href="https://arxiv.org/abs/2506.02373">France &amp; Daescu 2025</a><span class="nr">s</span>).</li>
<li><strong>UAV.</strong> A ballasted DJI Tello carries stereo sensors. A bout detector built from a fast and a slow exponential moving average and a signal line chooses surge or cast, the delay between the two sensors sets the heading, and the German-tank bound decides when to land (<a href="https://arxiv.org/pdf/2602.19577">France et al. 2026</a><span class="nr">s</span>).</li>
</ul>
<p>The companion paper sets out sensor calibration and noise priors for the filter (<a href="https://arxiv.org/pdf/2506.04539">France et al. 2025</a><span class="nr">a</span>).</p>
<figure>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="{{ '/assets/field-guide/oio.png' | relative_url }}"><img src="{{ '/assets/field-guide/oio.gif' | relative_url }}" alt="Robot in a slow diffuse plume records odour-tagged poses, climbs a fused gradient, and lands when a stop gate opens." width="720" height="540" loading="lazy"></picture>
<figcaption>What this shows: the arm paper's signal-climbing mode, drawn on a mobile robot, with the stop gate from the flight stack. Odometry places each reading in space and a fit over recent readings gives the arrow. The return to the strongest reading after a long blank was added for this page. The flight stack's bout-detector surge and cast and its stereo-delay steering are not drawn.</figcaption>
</figure>
<dl class="spec">
<div><dt>Per-step time</dt><dd>Filter update <span class="m">O(n³)</span> in state dimension <span class="m">n</span>, effectively constant at small <span class="m">n</span>. Each policy adds <span class="m">O(1)</span>: two moving averages and a comparison, an intersection of five spheres, or a table lookup.</dd></div>
<div><dt>Memory</dt><dd><span class="m">O(n²)</span> for the covariance, plus five spheres or a small table</dd></div>
<div><dt>Needs</dt><dd>IMU or joint encoders, two chemical sensors, and a noise model calibrated per sensor. No anemometer, map or dispersion model. The delay-to-heading equation in the flight stack takes wind speed as known.</dd></div>
<div><dt>In a blank</dt><dd>Arm: no explicit recovery is described. A falling signal reverses direction, and the belief map forgets all but its last five spheres. UAV: the bout detector's fast average dropping under its signal line triggers a cast, pause is one of the actions, and readings come every 1 to 2 s.</dd></div>
<div><dt>Complex plumes</dt><dd>Tested indoors only: an obstacle-free bench for the arm, and one building with uncontrolled HVAC and ethanol as the only compound for the UAV. It takes no wind-direction input. A recirculation zone with a flat local maximum satisfies the stop rule, which the German-tank paper states.</dd></div>
<div><dt>Strengths</dt><dd>No anemometer, map or dispersion model, on small hardware: the flight sensing unit is built on an ESP-32. Shown on metal-oxide and electrochemical sensors. Arm: a source 2 m away reached to within 10 cm in every trial, mean 21 to 39 s. UAV: landed within 1 m in every trial, mean 94 to 122 s.</dd></div>
<div><dt>Weaknesses</dt><dd>Few trials: five per policy and sensor on the arm, and the UAV paper calls its runs not statistically powered. Payload-induced IMU bias made long-horizon odometry unusable on the UAV, so the inertial half is short-term filtering there. The bout-detector windows are hand-tuned, and the arm paper lists automatic calibration as future work. Odour gives no position fix, so nothing bounds drift without another modality.</dd></div>
</dl>
<p>The toy stop rule is not Algorithm S1 of the German-tank paper: it counts only above-threshold readings, on every third step, and proposes landing after 80 steps without a new maximum. It ended within 40 px of the source in 36 of 60 runs. The misses were not diagnosed, so read that as a statement about the toy climber.</p>

<h3 id="belief">Infotaxis and belief-based search</h3>
<p>Where should the robot move to learn the most about the location of the source? In infotaxis we use a model of encounter rates to update a probability map with every detection and non-detection. We then move to the neighbouring position that most reduces the expected entropy of the map (Vergassola, Villermaux &amp; Shraiman 2007, Nature). Particle filters for source-term estimation extend this reasoning to a continuous parameter vector that includes release rate. Entrotaxis plans the next move using the information we expect to gain.</p>
<figure>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="{{ '/assets/field-guide/infotaxis.png' | relative_url }}"><img src="{{ '/assets/field-guide/infotaxis.gif' | relative_url }}" alt="A white probability map over source location contracts as the robot moves on a grid." width="720" height="540" loading="lazy"></picture>
<figcaption>The white cells are the robot's belief. Blanks reshape it as much as whiffs do: each silent step rules out sources that should have been smelled from there.</figcaption>
</figure>
<dl class="spec">
<div><dt>Per-step time</dt><dd>Grid infotaxis: <span class="m">O(|A|·|O|·N)</span> for <span class="m">N</span> cells, <span class="m">|A|</span> moves and <span class="m">|O|</span> observation outcomes. Particle filter with sampled information gain: <span class="m">O(|A|·M·P)</span> model evaluations for <span class="m">P</span> particles and <span class="m">M</span> sampled futures. <span class="m">N</span> grows cubically with resolution in 3-D.</dd></div>
<div><dt>Memory</dt><dd><span class="m">O(N)</span> or <span class="m">O(P)</span></dd></div>
<div><dt>Needs</dt><dd>Self-localisation, mean wind, and a likelihood model of detections given source position. That model is the real cost.</dd></div>
<div><dt>In a blank</dt><dd>Best in class. A blank is an observation with its own likelihood.</dd></div>
<div><dt>Complex plumes</dt><dd>Only as good as the model. With an open-field plume model in a cluttered room the belief diverges. Fixes: simulate dispersion online over the known map (PMFS; Ojeda, Monroy &amp; Gonzalez-Jimenez 2024, IEEE T-RO), learn the plume model from CFD, or map the wind first.</dd></div>
<div><dt>Strengths</dt><dd>Robust when detections are rare; cognitive search beat reactive search at low dose in <a href="https://doi.org/10.1371/journal.pcbi.1003861">Voges et al. 2014</a><span class="nr">a</span>. Produces a source estimate with uncertainty, so termination is natural.</dd></div>
<div><dt>Weaknesses</dt><dd>Over-explores. Not optimal: space-aware infotaxis cuts mean search time by 5 to 15% in 2-D and 2 to 3% in 3-D (<a href="https://arxiv.org/pdf/2112.10861">Loisy &amp; Eloy 2022</a><span class="nr">a</span>), and Perseus-solved POMDP policies beat both (<a href="https://arxiv.org/abs/2207.04277">Heinonen et al. 2023</a><span class="nr">a</span>).</dd></div>
<div><dt>Recent</dt><dd>Hybrid Fast-Cognitive: 26% less travel in simulation, 39% in the most distorted scenario with success rising from 60.5% to 94.5% (<a href="https://arxiv.org/pdf/2607.13853">Magalhães, Baptista &amp; Marques 2026</a><span class="nr">a</span>). Analysis of where a cognitive searcher finds information, mostly plume edges and near the source, as a recipe for cheaper hybrids (<a href="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12468182/">Magalhães &amp; Marques 2025</a><span class="nr">a</span>).</dd></div>
</dl>

<h3 id="transport">Mapping and transport methods</h3>
<p>Survey first, infer second. Gas distribution mapping interpolates a concentration field from samples. STAR goes a step further and pairs every concentration sample with a wind sample, maps the advective flux <span class="m">J = c·u</span>, proposes regions where its divergence is positive, then drives robots around each region's boundary to measure inflow against outflow. The region that exports more gas than it imports contains the source. Steering by chemical mass flux instead of concentration goes back to fluxotaxis, from the swarm-robotics work of Zarzhitsky, Spears and colleagues in the 2000s.</p>
<dl class="spec">
<div><dt>Per-step time</dt><dd>Kernel mapping <span class="m">O(S·N)</span> for <span class="m">S</span> samples and <span class="m">N</span> cells; boundary scoring is linear in boundary samples. Compute is negligible next to travel time: STAR's simulated missions took about 1,500 to 1,800 s with four robots.</dd></div>
<div><dt>Memory</dt><dd><span class="m">O(N)</span> maps plus the sample history</dd></div>
<div><dt>Needs</dt><dd>Paired gas and wind sensing, a known obstacle map, reliable pose. STAR as published uses a team.</dd></div>
<div><dt>In a blank</dt><dd>Averaged away. These methods use medians and upper quantiles over repeated sweeps, so single blanks do not matter.</dd></div>
<div><dt>Complex plumes</dt><dd>This is what they are for. In STAR's GADEN layouts with recirculation the selected region contained the source in 70 of 72 trials, against 26 of 72 when ranking by boundary concentration; with real robots, 10 of 10 trials and 0.12 m mean error (<a href="https://arxiv.org/pdf/2612.05331">Wang, Zheng &amp; Chen 2026</a>).</dd></div>
<div><dt>Strengths</dt><dd>The only family here that distinguishes release from accumulation on physical grounds.</dd></div>
<div><dt>Weaknesses</dt><dd>Slow. Planar flux ignores vertical transport, which the STAR authors list as future work. Needs an anemometer good enough at indoor wind speeds.</dd></div>
</dl>

<h3 id="learned">Learned policies</h3>
<p>Let reinforcement learning find the controller. Two ends of the range are worth knowing. Tabular Q-learning over a handful of interpretable states, built from moving averages of odour intensity and sparsity, learns surge-and-recover behaviour and shows that the memory window is what matters (<a href="https://elifesciences.org/reviewed-preprints/102906.pdf">Rando et al., eLife</a><span class="nr">a</span>). Recurrent networks trained with deep RL on simulated turbulent plumes develop surge, cast and U-turn modules without being told to, and need longer memory when wind direction changes (<a href="https://www.nature.com/articles/s42256-022-00599-w">Singh et al. 2023</a><span class="nr">a</span>). Chasing Ghosts flies the tabular end on hardware: Expected SARSA(λ) over nine states, a left/right sensor comparison crossed with off-plume, low and high, and seven actions. It averaged 104 s against 98 s for the hand-built policy on the MOX sensor and 122 s against 112 s on the electrochemical one, over a few trials each (<a href="https://arxiv.org/pdf/2602.19577">France et al. 2026</a><span class="nr">s</span>). On the arm, Expected SARSA had the fastest mean time on both sensors and the widest spread (<a href="https://arxiv.org/abs/2506.02373">France &amp; Daescu 2025</a><span class="nr">s</span>).</p>
<dl class="spec">
<div><dt>Per-step time</dt><dd>Tabular: <span class="m">O(|A|)</span> lookup. Recurrent net: <span class="m">O(h²)</span> for <span class="m">h</span> hidden units, microseconds on an MCU at small <span class="m">h</span>.</dd></div>
<div><dt>Memory</dt><dd><span class="m">O(|S|·|A|)</span> table, or <span class="m">O(h²)</span> weights and <span class="m">O(h)</span> state</dd></div>
<div><dt>Needs</dt><dd>A simulator whose intermittency statistics match the deployment site, and usually wind direction as an input. Training cost is offline.</dd></div>
<div><dt>In a blank</dt><dd>Learned. The explicit version sets memory equal to the previous blank's duration and recovers when the current blank outlasts it.</dd></div>
<div><dt>Complex plumes</dt><dd>Bounded by the training distribution. Policies trained in the harder, milder-wind environment transferred to stronger wind, while the reverse transfer degraded for long memory times (<a href="https://arxiv.org/pdf/2605.21329">Smart strategies to navigate turbulent odor plumes reorienting to local wind, 2026</a><span class="nr">a</span>).</dd></div>
<div><dt>Strengths</dt><dd>Cheap at run time, and can discover timing features a designer would not hand-code.</dd></div>
<div><dt>Weaknesses</dt><dd>Sim-to-real gap in both plume physics and sensor dynamics. No uncertainty estimate and no arrival decision unless trained for one.</dd></div>
</dl>

<h3 id="semantic">Semantic and multimodal search</h3>
<p>Use a camera and a language or vision-language model to bring in a prior about what could be emitting the smell. Early versions let a multimodal LLM choose among high-level behaviours zero-shot (<a href="https://doi.org/10.3390/s24247875">Hassan, Wang &amp; Mahmud 2024</a><span class="nr">a</span>). Newer ones put the semantic prior inside a particle filter beside the gas likelihood (<a href="https://activep-ws.github.io/accepted_papers/16_Semantic_GSL_Semantically_G.pdf">Park et al. 2026</a><span class="nr">a</span>), or give a general probabilistic recipe for combining any olfactory estimator with any semantic one (<a href="https://arxiv.org/abs/2501.12812v1">Ojeda, Monroy &amp; Gonzalez-Jimenez 2025</a><span class="nr">a</span>).</p>
<dl class="spec">
<div><dt>Per-step time</dt><dd>One large-model forward pass per decision, typically seconds and off-board, plus the cost of the underlying filter</dd></div>
<div><dt>Memory</dt><dd>Gigabytes of weights, usually on a server</dd></div>
<div><dt>Needs</dt><dd>Camera, connectivity or a capable onboard computer, and a source that is visible and recognisable</dd></div>
<div><dt>In a blank</dt><dd>The visual prior persists through it, which is the whole point.</dd></div>
<div><dt>Complex plumes</dt><dd>Sidesteps plume physics when the emitter can be seen. No help for hidden leaks, buried sources or anything visually ordinary.</dd></div>
<div><dt>Weaknesses</dt><dd>Latency, and a prior that can be confidently wrong.</dd></div>
<div><dt>On hardware</dt><dd>Chasing Ghosts brings the camera in only for the final approach, with an olfaction-vision encoder and a fine-tuned YOLOv11 at 1 to 2 Hz, and reports mean times 4 to 5 s lower than olfaction alone (<a href="https://arxiv.org/pdf/2602.19577">France et al. 2026</a><span class="nr">s</span>).</dd></div>
</dl>

<h2 id="table">Cost and capability table</h2>
<div class="bar"></div>
<p>N is belief cells, P particles, A actions, O observation outcomes, M sampled futures, S survey samples, h hidden units, n filter states, Γ the set of α-vectors a POMDP solver keeps.</p>
<div class="scroll">
<table>
<thead><tr><th>Family</th><th>Per-step time</th><th>Memory</th><th>Must sense</th><th>Blanks</th><th>Recirculation</th><th>Declares arrival</th></tr></thead>
<tbody>
<tr><td>Chemotaxis</td><td class="m">O(1)</td><td class="m">O(1)</td><td>gas</td><td>fails</td><td>traps</td><td>no</td></tr>
<tr><td>Surge and cast</td><td class="m">O(1)</td><td class="m">O(1)</td><td>gas, wind</td><td>timeout trigger</td><td>misled</td><td>no</td></tr>
<tr><td>OIO</td><td class="m">O(n³) filter, O(1) policy</td><td class="m">O(n²)</td><td>2 gas sensors, inertial</td><td>bout detector triggers a cast</td><td>no wind input, can trap</td><td>with the bound</td></tr>
<tr><td>German-tank stop</td><td class="m">O(1)</td><td>2 numbers</td><td>gas</td><td>counted as low readings</td><td>flat local maximum passes</td><td>yes</td></tr>
<tr><td>Infotaxis</td><td class="m">O(|A||O|N)</td><td class="m">O(N)</td><td>gas, wind, pose</td><td>used as evidence</td><td>needs matched model</td><td>from belief</td></tr>
<tr><td>Particle-filter STE</td><td class="m">O(|A|MP)</td><td class="m">O(P)</td><td>gas, wind, pose</td><td>used as evidence</td><td>needs matched model</td><td>from belief</td></tr>
<tr><td>POMDP policy</td><td class="m">O(|Γ|N)</td><td class="m">O(|Γ|N)</td><td>gas, wind, pose</td><td>optimal for its model</td><td>needs matched model</td><td>from belief</td></tr>
<tr><td>Flux mapping (STAR)</td><td class="m">O(SN)</td><td class="m">O(N + S)</td><td>gas, wind, pose, map</td><td>averaged out</td><td>designed for it</td><td>region, then point</td></tr>
<tr><td>Tabular RL</td><td class="m">O(|A|)</td><td class="m">O(|S||A|)</td><td>gas, usually wind</td><td>learned window</td><td>if trained on it</td><td>no</td></tr>
<tr><td>Recurrent RL</td><td class="m">O(h²)</td><td class="m">O(h²)</td><td>gas, wind</td><td>learned state</td><td>if trained on it</td><td>no</td></tr>
<tr><td>VLM-guided</td><td>seconds, off-board</td><td>GB</td><td>gas, camera</td><td>prior persists</td><td>if source visible</td><td>by sight</td></tr>
</tbody>
</table>
</div>
<p>The table omits the dominant offline costs of point-based value iteration for POMDP policies, training for RL agents, and constructing or learning a likelihood model for each belief method. Computation alone tells us little about how long a search takes. With frequent contact, reactive search time grows linearly with distance. Belief methods require additional travel to explore, while mapping methods require a fixed survey before the approach.</p>

<h2 id="toy">Toy benchmark</h2>
<div class="bar"></div>
<p>How representative are the trajectories in the animations? Each controller ran 150 times from random downwind starts, some outside the plume, with an 800-step budget. The simulator produced a dense plume and a sparse one with a third of the puff rate and more meander. We counted a trial as successful if the robot arrived within 15 px of the source. The 95% interval for each rate is about ±7 points.</p>
<div class="scroll">
<table>
<thead><tr><th>Controller</th><th class="n">Dense plume</th><th class="n">Sparse plume</th><th class="n">Median path, dense</th><th class="n">Median path, sparse</th></tr></thead>
<tbody>
<tr><td>Chemotaxis</td><td class="n">5%</td><td class="n">3%</td><td class="n">1,635</td><td class="n">2,407</td></tr>
<tr><td>Surge and cast, timeout 1</td><td class="n">83%</td><td class="n">10%</td><td class="n">1,187</td><td class="n">2,213</td></tr>
<tr><td>Surge and cast, timeout 3</td><td class="n">82%</td><td class="n">21%</td><td class="n">1,149</td><td class="n">2,234</td></tr>
<tr><td>Surge and cast, timeout 7</td><td class="n">69%</td><td class="n">45%</td><td class="n">1,119</td><td class="n">1,880</td></tr>
<tr><td>Surge and cast, timeout 15</td><td class="n">47%</td><td class="n">38%</td><td class="n">1,040</td><td class="n">1,564</td></tr>
<tr><td>Surge and cast, timeout 30</td><td class="n">31%</td><td class="n">27%</td><td class="n">901</td><td class="n">1,142</td></tr>
<tr><td>Surge and spiral, timeout 7</td><td class="n">72%</td><td class="n">43%</td><td class="n">1,397</td><td class="n">2,108</td></tr>
<tr><td>Infotaxis</td><td class="n">71%</td><td class="n">70%</td><td class="n">1,344</td><td class="n">1,714</td></tr>
<tr><td>Blank-clock, α = 0.5 (proposal 1)</td><td class="n">77%</td><td class="n">45%</td><td class="n">1,062</td><td class="n">2,043</td></tr>
<tr><td>Blank-clock, α = 0.2</td><td class="n">64%</td><td class="n">44%</td><td class="n">1,098</td><td class="n">1,911</td></tr>
</tbody>
</table>
</div>
<p>We report path lengths in pixels for successful runs only. A controller that often times out can therefore appear fast on the few occasions it succeeds. Two observations agree with the literature. Reactive search fares best with frequent detections, while belief-based search holds up when detections are sparse. No single cast timeout works well in both regimes. Infotaxis also had the advantage of a likelihood model estimated from the very simulator in which we tested it. We cannot extrapolate these numbers to real plumes.</p>

<h2 id="new">Four algorithms worth trying</h2>
<div class="bar"></div>
<p>These are proposals made for this page. Only the first has been run, and only in the toy simulator. Prior art on each was searched only briefly.</p>

<div class="prop">
<h3>1. Blank-clock surge and cast</h3>
<p>Apply the German-tank bound to time instead of concentration. While tracking, record the length of every blank that ended in a whiff. Declare the plume lost only when the current blank exceeds an upper confidence bound on the longest recent one, <span class="m">U = m·α^(−1/k)</span> over the last <span class="m">k</span> blanks. Blanks should shorten toward the source, so the timeout should tighten on approach and limit overshoot. Cost is <span class="m">O(1)</span> with a window of six numbers.</p>
<figure>
<picture><source media="(prefers-reduced-motion: reduce)" srcset="{{ '/assets/field-guide/blank_clock.png' | relative_url }}"><img src="{{ '/assets/field-guide/blank_clock.gif' | relative_url }}" alt="Robot on a sparse plume with a ring that fills during each blank; it casts only when the ring completes." width="720" height="540" loading="lazy"></picture>
<figcaption>The ring fills as a blank runs toward the learned limit. On this sparse plume the limit settles near 2 to 3 steps close to the source.</figcaption>
</figure>
<p>In the toy benchmark α = 0.5 scored 77% dense and 45% sparse: level with the best hand-tuned timeout on the sparse plume, and 6 points under the best on the dense one, which is inside the noise. That α was chosen after α = 0.2 scored 64% and 44% on the same seeds, so the dense figure is optimistic. It did not beat tuned baselines. What it removed was the need to know the regime in advance. The arm paper lists automatic calibration of the detector's window as future work, and this is one candidate for the plume-lost decision. Rando and colleagues' adaptive memory is the closest prior work found and uses the single previous blank.</p>
<p>In real turbulence, blank durations vary so widely that the uniform assumption behind the bound is even less appropriate for time than for concentration. I would test a Pareto-tail estimator on recorded MOX bout trains before considering a flight.</p>
</div>

<div class="prop">
<h3>2. Odour velocity from three sensors</h3>
<p>Chasing Ghosts already steers from the delay between its two sensors, with wind speed taken as known. Two sensors give one lag, which fixes one component of an odour front's motion. A third sensor off the line between them gives a second lag. Treating a filament edge as a locally straight front, two lags give its direction and apparent speed together, so the wind-speed constant drops out and the bearing stops depending on how the airframe is yawed to the front. <a href="https://doi.org/10.1038/s41586-022-05423-4">Kadakia et al. 2022</a><span class="nr">a</span> found that odour motion carries directional information that the airflow alone does not.</p>
<p>Feasibility turns on bandwidth. With 10 cm between sensors and a front moving at 1 m/s the lag is 100 ms. The paper's MOX cadence of one reading per second cannot resolve that, so each channel would need tens of hertz. Dennler and colleagues (2024, Science Advances) report MOX sensing at that speed; that is cited from memory and the paper was not opened. Cost is <span class="m">O(L)</span> per sample for a lag window of <span class="m">L</span>. On a rotorcraft, propwash sets the apparent odour velocity near the airframe, so test on the arm or a ground robot first. The reading for this page did not establish how the flight stack obtains wind speed or what lag resolution it reaches, so part of this may already exist.</p>
</div>

<div class="prop">
<h3>3. Two-key stop rule</h3>
<p>The German-tank gate answers whether the air here is near the strongest the plume plausibly contains. It cannot tell a source from a pocket where gas pools, as the German-tank paper notes, and Chasing Ghosts uses the camera as its second check. For sources that cannot be seen, add a second key that needs no vision: fly one small closed loop and require net outward flux across it, the STAR criterion shrunk to a single robot and a one-metre circle. With no anemometer, the odour velocity from proposal 2 can stand in for wind. A cheaper second key is bout rate, which Schmuker, Bahr &amp; Huerta (2016) showed encodes source distance for MOX sensors: require that it has stopped rising.</p>
<p>The UAV may disturb the very plume we want to measure as it flies the loop, precisely the difficulty the German-tank bound was designed to avoid. This objection largely disappears with a ground robot or an arm.</p>
</div>

<div class="prop">
<h3>4. Amortised belief</h3>
<p>Infotaxis is expensive because it carries a likelihood model and updates a map every step. Train a small recurrent network in simulation to output the posterior over source range and bearing directly from the whiff time series and odometry, then run any information-driven planner on that output. The arm paper's sphere-intersection belief map is a hand-built, geometric relative. Feed it rank-transformed readings, as in the 2026 calibration-free work, so it survives sensor drift and transfers across sensor types. Run-time cost falls to <span class="m">O(h²)</span>, and unlike a model-free policy it yields an uncertainty to stop on.</p>
<p>The discrepancy between simulation and reality that limits learned policies could now be hidden in a belief that appears well calibrated. A 2026 preprint titled Distill-Belief appears to explore this idea for physical fields in general. Only its title and reference list were consulted, so check the paper before pursuing the idea.</p>
</div>

<h2 id="refs">Sources</h2>
<div class="bar"></div>
<p class="note">Entries without a link are cited from bibliographic details seen in other papers' reference lists during the search for this page, or from memory where the entry says so, and were not opened. "Abstract only" means the paper's methods and results were not read.</p>
<ul class="refs">
<li>Balkovsky E, Shraiman BI. Olfactory search at high Reynolds number. PNAS, 2002. <span class="tag">Not opened; cited from memory.</span></li>
<li><a href="https://arxiv.org/abs/2604.13121">Carbone M, Piro L, Heinonen RA, Biferale L, Cencini M, Celani A. Olfactory pursuit: catching a moving odor source in complex flows. arXiv:2604.13121, 2026.</a> <span class="tag">Abstract only.</span></li>
<li>Dennler N et al. High-speed odor sensing using miniaturized electronic nose. Science Advances, 2024. <span class="tag">Not opened.</span></li>
<li><a href="https://arxiv.org/pdf/2610.34583">France KK. The German Tank Problem &amp; Navigating by Scent. arXiv:2610.34583, 2026.</a> <span class="tag">Read in full.</span></li>
<li><a href="https://arxiv.org/abs/2506.02373">France KK, Daescu O. Olfactory Inertial Odometry: Methodology for Effective Robot Navigation by Scent. arXiv:2506.02373; Ubiquitous Robots (UR) 2025, pp. 51–58.</a> <span class="tag">Read as an automatic summary of the full text.</span></li>
<li><a href="https://arxiv.org/pdf/2506.04539">France KK, Daescu O, Paul A, Prasad S. Olfactory Inertial Odometry: Sensor Calibration and Drift Compensation. arXiv:2506.04539; IEEE INERTIAL 2025.</a> <span class="tag">Abstract and excerpts.</span></li>
<li><a href="https://arxiv.org/pdf/2602.19577">France KK, Daescu O, Khan L, Peddi R. Chasing Ghosts: A Simulation-to-Real Olfactory Navigation Stack with Optional Vision Augmentation. arXiv:2602.19577; Sensors 26(9):2849, 2026.</a> <span class="tag">Read as an automatic summary of the full text.</span></li>
<li><a href="https://doi.org/10.3390/s24247875">Hassan S, Wang L, Mahmud KR. Integrating Vision and Olfaction via Multi-Modal LLM for Robotic Odor Source Localization. Sensors 24(24):7875, 2024.</a> <span class="tag">Abstract only.</span></li>
<li><a href="https://arxiv.org/abs/2207.04277">Heinonen RA, Biferale L, Celani A, Vergassola M. Optimal policies for Bayesian olfactory search in turbulent flows. Phys. Rev. E, 2023; arXiv:2207.04277.</a> <span class="tag">Abstract only.</span></li>
<li><a href="https://arxiv.org/html/2502.21258v2">Heinonen RA et al. Exploring Bayesian olfactory search in realistic turbulent flows. arXiv:2502.21258, 2025.</a> <span class="tag">Abstract only.</span></li>
<li><a href="https://www.biorxiv.org/content/10.64898/2026.04.05.716000.full.pdf">Houle J, Lopez A, van Breugel F. Wind history shapes olfactory search response in free flying Drosophila melanogaster. bioRxiv, 2026.</a> <span class="tag">Abstract only; preprint.</span></li>
<li><a href="https://doi.org/10.1007/s10791-025-09548-8">Jain U, Kansal V. A review of the evolution of mobile robot odor source localization methods. Discover Computing 28:44, 2025.</a> <span class="tag">Abstract only.</span></li>
<li><a href="https://doi.org/10.1038/s41586-022-05423-4">Kadakia N, Demir M, Michaelis BT, DeAngelis BD, Reidenbach MA, Clark DA, Emonet T. Odour motion sensing enhances navigation of complex plumes. Nature 611:754–761, 2022.</a> <span class="tag">Abstract only.</span></li>
<li>Lochmatter T et al. A comparison of casting and spiraling algorithms for odor source localization in laminar flow. 2008. <span class="tag">Not opened.</span></li>
<li><a href="https://arxiv.org/pdf/2112.10861">Loisy A, Eloy C. Searching for a source without gradients: how good is infotaxis and how to beat it. arXiv:2112.10861, 2022.</a> <span class="tag">Excerpts only.</span></li>
<li><a href="https://arxiv.org/pdf/2607.13853">Magalhães H, Baptista R, Marques L. Merging Reaction to Cognition: A Hybrid Cognitive Strategy for Odour Source Localisation in Natural Environments. arXiv:2607.13853; J. Field Robotics, 2026.</a> <span class="tag">Abstract only.</span></li>
<li><a href="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12468182/">Magalhães H, Marques L. Entropy Reduction Across Odor Fields. Entropy 27(9):909, 2025.</a> <span class="tag">Abstract only.</span></li>
<li>Ojeda P, Monroy J, Gonzalez-Jimenez J. Robotic gas source localization with probabilistic mapping and online dispersion simulation. IEEE Trans. Robotics 40:3551–3564, 2024. <span class="tag">Not opened.</span></li>
<li><a href="https://arxiv.org/abs/2501.12812v1">Ojeda P, Monroy J, Gonzalez-Jimenez J. PSGSL: A Probabilistic Framework Integrating Semantic Scene Understanding and Gas Sensing for Gas Source Localization. arXiv:2501.12812, 2025.</a> <span class="tag">Abstract only.</span></li>
<li><a href="https://activep-ws.github.io/accepted_papers/16_Semantic_GSL_Semantically_G.pdf">Park H, Jang H, Kim S, Lee J, Kim J, Oh H. Semantic-GSL. Workshop version; journal version in IEEE Robotics and Automation Letters 11(12), 2026.</a> <span class="tag">Abstract only.</span></li>
<li><a href="https://elifesciences.org/reviewed-preprints/102906.pdf">Rando M et al. Q-learning with temporal memory to navigate turbulence. eLife reviewed preprint 102906.</a> <span class="tag">Abstract and reviews only; first author from memory.</span></li>
<li>Schmuker M, Bahr V, Huerta R. Exploiting plume structure to decode gas source distance using metal-oxide gas sensors. Sensors and Actuators B 235:636–646, 2016. <span class="tag">Not opened.</span></li>
<li><a href="https://arxiv.org/pdf/2610.20970">Shen J, Shigaki S. A wind memory for odour source search in reversing wind. arXiv:2610.20970, 2026.</a> <span class="tag">Abstract only; preprint.</span></li>
<li><a href="https://www.nature.com/articles/s42256-022-00599-w">Singh SH, van Breugel F, Rao RPN, Brunton BW. Emergent behaviour and neural dynamics in artificial agents tracking odour plumes. Nature Machine Intelligence 5:58–70, 2023.</a> <span class="tag">Abstract only.</span></li>
<li><a href="https://doi.org/10.1002/adrr.70200">Thomas et al. Onboard Airflow Sensing for Odor Source Localization on a 50 g Quadrotor. Advanced Robotics Research, 2026.</a> <span class="tag">Abstract only.</span></li>
<li>Vergassola M, Villermaux E, Shraiman BI. 'Infotaxis' as a strategy for searching without gradients. Nature 445:406–409, 2007. <span class="tag">Not opened.</span></li>
<li><a href="https://doi.org/10.1371/journal.pcbi.1003861">Voges N, Chaffiol A, Lucas P, Martinez D. Reactive Searching and Infotaxis in Odor Source Localization. PLoS Comput. Biol. 10(10):e1003861, 2014.</a> <span class="tag">Abstract only.</span></li>
<li><a href="https://arxiv.org/pdf/2612.05331">Wang M, Zheng Q, Chen L. STAR: Sensing Transport Across Regions for Robotic Gas Source Localization. arXiv:2612.05331, 2026.</a> <span class="tag">Read in full; preprint.</span></li>
<li>Zarzhitsky D, Spears DF and colleagues. Fluxotaxis for multi-robot chemical plume tracing, 2000s. <span class="tag">Not opened; cited from memory.</span></li>
<li><a href="https://arxiv.org/html/2605.13208">Calibration-Free Gas Source Localization with Mobile Robots: Source Term Estimation Based on Concentration Measurement Ranking. arXiv:2605.13208, 2026.</a> <span class="tag">Abstract only; authors not recorded.</span></li>
<li><a href="https://arxiv.org/pdf/2608.28214">Probabilistic Multi-Robot Gas Source Localization with Uncalibrated Sensors: A Distributed Estimation Approach. arXiv:2608.28214, 2026.</a> <span class="tag">Abstract only; authors not recorded.</span></li>
<li><a href="https://arxiv.org/pdf/2611.25067v1">Mapping the Wind to Find the Source: Online Physics-Informed Gas Source Localization with Mobile Robots. arXiv:2611.25067, 2026.</a> <span class="tag">Excerpts only; authors not recorded.</span></li>
<li><a href="https://arxiv.org/pdf/2605.21329">Smart strategies to navigate turbulent odor plumes reorienting to local wind. arXiv:2605.21329, 2026.</a> <span class="tag">Excerpts only; authors not recorded.</span></li>
<li><a href="https://arxiv.org/pdf/2604.26095">Distill-Belief: Closed-Loop Inverse Source Localization and Characterization in Physical Fields. arXiv:2604.26095, 2026.</a> <span class="tag">Title and reference list only.</span></li>
</ul>
</div>
{:/nomarkdown}
