"""Eight original teaching figures for transport, measurement and olfactory robotics.

Run from the repository root: python3 tools/figures/learning_extensions.py
All numerical examples are deterministic SYNTHETIC models, not device measurements.
No figure depicts ODK internals or reproduces a publication's diagram.

Numerical models:
* A zero-order-held first-order system obeys y[k+1] = a*y[k] + (1-a)*u[k],
  a = exp(-dt/tau). The transport example cascades a pure delay and two such systems.
* Smoothing uses 21 equally weighted samples at 10 Hz. The causal window ends at
  the reporting time; the centered window uses 10 future samples. No fitting occurs.
* The plume example uses five unit-height rectangular pulses, each 0.15 s long,
  followed by a first-order response with tau=0.8 s. t90=tau*ln(10).
* Clock rows are an invented schedule. A missing transmitted record has no value.

CSV comments specify the model and units. Accessible SVG titles/descriptions and
temporary PNG previews use the established course style. Assertions check the
numerical conclusions shown in the figures; source arrays are exported unchanged.
"""
from pathlib import Path

import numpy as np

from style import (figure, diagram, box, arrow, save, plt, DATA, BG, FG, MUTED,
                   GRID, TEAL, ORANGE, BLUE, PURPLE, RED)


LEARNING = DATA / "learning"
LEARNING.mkdir(parents=True, exist_ok=True)


def export_csv(slug, columns, arrays, model):
    """Write plotted numbers with provenance; NaN means absent, never zero."""
    values = np.column_stack(arrays)
    with (LEARNING / f"{slug}.csv").open("w") as handle:
        handle.write("# SYNTHETIC teaching data; not measurements of the ODK or any device.\n")
        handle.write(f"# {model}\n")
        handle.write("# Blank cells are absent observations, not zeros.\n")
        handle.write(",".join(columns) + "\n")
        for row in values:
            handle.write(",".join("" if np.isnan(value) else f"{value:.9g}" for value in row) + "\n")


def first_order(u, dt, tau):
    """Exact updates for a zero-order-held input; y[0]=0 at the first timestamp."""
    y = np.zeros(len(u))
    a = np.exp(-dt / tau)
    for k in range(1, len(u)):
        y[k] = a * y[k - 1] + (1 - a) * u[k - 1]
    return y


def transport_cascade():
    slug = "m03-transport-cascade"
    dt, delay, tau_path, tau_sensor = 0.01, 0.6, 0.8, 1.8
    t = np.arange(0, 40 + dt / 2, dt)
    u = ((t >= 2) & (t < 8)).astype(float)
    shift = round(delay / dt)
    delayed = np.r_[np.zeros(shift), u[:-shift]]
    path = first_order(delayed, dt, tau_path)
    sensed = first_order(path, dt, tau_sensor)
    assert np.all(path[t <= 2 + delay] == 0)
    assert np.all((sensed >= 0) & (sensed <= 1))
    assert abs(path.sum() * dt - 6) < 1e-6
    assert abs(sensed.sum() * dt - 6) < 1e-5
    assert sensed.argmax() > path.argmax()
    export_csv(slug, ["time_s", "input_normalized", "delayed_input_normalized", "path_normalized", "path_and_sensor_normalized"],
               [t, u, delayed, path, sensed],
               "Unit pulse from 2 to 8 s; pure delay 0.6 s; path tau=0.8 s; sensor tau=1.8 s; dt=0.01 s. Exact first-order zero-order-hold recurrence in the source.")
    fig, axes = figure(1, 2, size=(12, 4.8), sharey=True)
    for ax in axes:
        ax.set(xlim=(0, 16), ylim=(-0.05, 1.12), xlabel="Time (s)")
        ax.grid(alpha=0.3)
    axes[0].step(t, u, where="post", color=BLUE, label="Source pulse")
    axes[0].plot(t, path, color=TEAL, label="After path")
    axes[0].set(ylabel="Normalized signal", title="A. The path delays and spreads arrival")
    axes[0].text(8.9, 0.79, "Delay 0.6 s\nPath τ = 0.8 s", fontsize=11, color=TEAL)
    axes[0].legend(loc="lower right")
    axes[1].plot(t, path, color=TEAL, label="At sensor inlet")
    axes[1].plot(t, sensed, color=ORANGE, label="After path + sensor")
    axes[1].set(title="B. Sensor dynamics add further memory")
    axes[1].text(8.9, 0.79, "Sensor τ = 1.8 s", fontsize=11, color=ORANGE)
    axes[1].legend(loc="lower right")
    fig.suptitle("Two sources of delay in one recording · synthetic model", fontsize=17)
    save(fig, slug, "Transport and sensor dynamics form a cascade",
         "Synthetic first-order model. A unit pulse from 2 to 8 seconds passes through a 0.6-second delay and a path time constant of 0.8 seconds. A sensor time constant of 1.8 seconds adds lag and a longer recovery tail. Two panels isolate the path and sensor contributions. These are teaching parameters, not ODK measurements. The source exports all curves to CSV.")


def measurement_choice():
    fig, ax = diagram("Choose a measurement that can answer the question", size=(12, 6.2), xlim=(0, 12), ylim=(0, 6.2))
    for x, title in [(1.5, "CONTROL"), (5, "OBSERVATION"), (9.35, "WHAT REMAINS AMBIGUOUS")]:
        ax.text(x, 5.8, title, ha="center", color=MUTED, fontsize=11)
    rows = [
        (4.25, "Amperometry\nHold potential", "Current vs time\ni(t)", "A transient can mix transport,\ncharging and reaction kinetics.", TEAL),
        (2.55, "Cyclic voltammetry\nSweep and reverse", "Current vs potential\nforward + return", "A peak depends on scan rate,\nelectrodes and conditions.", ORANGE),
        (0.85, "Impedance\nSmall AC perturbation", "Magnitude + phase\nZ(f)", "A finite frequency band may fit\nseveral different circuits.", BLUE),
    ]
    for y, control, observed, limit, color in rows:
        box(ax, 0.15, y, 2.7, 1.15, control, color=color)
        box(ax, 3.5, y, 3, 1.15, observed, color=color)
        box(ax, 7.2, y, 4.3, 1.15, limit, color=color)
        arrow(ax, (2.9, y + 0.575), (3.45, y + 0.575), color=color)
        arrow(ax, (6.55, y + 0.575), (7.15, y + 0.575), color=color)
    ax.text(6, 0.15, "Generic electrochemical methods: an observation is not a unique material or mechanism.",
            ha="center", color=MUTED, fontsize=11)
    save(fig, "m06-measurement-choice", "Match electrochemical measurements to identifiable questions",
         "Three rows compare amperometry, voltammetry and impedance. Holding potential gives current over time, but transport, charging and reaction can mix. Sweeping potential gives a curve that depends on scan rate and conditions. A small alternating perturbation gives impedance, but a finite frequency band may admit several circuits. This is a generic measurement-choice diagram, not an ODK internal schematic.")


def observation_clocks():
    slug = "m10-observation-clocks"
    source = np.arange(6, dtype=float)
    received = np.array([0.12, 1.28, 2.15, np.nan, 4.45, 5.18])
    display = np.array([0.5, 1.5, 2.5, np.nan, 4.5, 5.5])
    value = np.array([0.2, 0.25, 0.55, np.nan, 0.6, 0.3])
    good = np.isfinite(received)
    assert np.all(received[good] > source[good])
    assert np.all(display[good] >= received[good])
    assert np.flatnonzero(~good).tolist() == [3]
    export_csv(slug, ["counter", "source_time_s", "receive_time_s", "display_time_s", "reported_value_arbitrary_units"],
               [source, source, received, display, value],
               "Invented schedule: source events every 1 s, variable transmission latency and display refresh. Record counter 3 is absent downstream. No clock offset or chemical response is modelled.")
    fig, (ax, bx) = figure(1, 2, size=(12, 5.1), gridspec_kw={"width_ratios": [1.25, 1]})
    for k in np.flatnonzero(good):
        ax.plot([source[k], received[k], display[k]], [2, 1, 0], color=GRID, lw=1.4)
    ax.scatter(source, np.full(6, 2), color=TEAL, s=45, label="Source event")
    ax.scatter(received[good], np.ones(good.sum()), color=ORANGE, s=45, label="Received")
    ax.scatter(display[good], np.zeros(good.sum()), color=BLUE, s=45, label="Displayed")
    ax.axvspan(2.85, 3.35, color=RED, alpha=0.1)
    ax.text(3.1, 0.85, "record 3\nmissing", ha="center", color=RED, fontsize=11)
    ax.set(xlim=(-0.25, 5.8), ylim=(-0.5, 2.6), yticks=[0, 1, 2], yticklabels=["Display", "Receive", "Source"],
           xlabel="Time on an assumed common clock (s)", title="A. Three timestamps can describe one event")
    ax.grid(axis="x", alpha=0.25)
    bx.scatter(source[good], value[good], color=TEAL, s=60)
    bx.axvspan(2.7, 3.3, color=RED, alpha=0.1)
    bx.text(3, 0.14, "No observation\n≠ zero", color=RED, ha="center", fontsize=12)
    bx.set(xlim=(-0.25, 5.7), ylim=(0, 0.8), xlabel="Reported source time (s)",
           ylabel="Recorded value (arbitrary units)", title="B. Preserve the missing observation")
    bx.grid(alpha=0.25)
    fig.suptitle("Source, receipt and display times · invented schedule", fontsize=16)
    save(fig, slug, "Distinguish source, receipt and display timing",
         "An invented schedule shows six source events at one-second spacing. Variable delays separate source, receive and display timestamps. Record 3 is missing after transmission. The second panel plots only the five recorded values and leaves the missing observation blank rather than replacing it with zero. A common clock is assumed solely for this diagram; real streams require clock alignment. This is not a model of chemical response.")


def moving_average(values, samples, centered=False):
    if centered:
        half = samples // 2
        padded = np.pad(values, (half, half), mode="edge")
    else:
        padded = np.pad(values, (samples - 1, 0), mode="edge")
    return np.convolve(padded, np.ones(samples) / samples, mode="valid")


def causal_and_centered():
    slug = "m14-causal-and-centered"
    dt, n = 0.1, 21
    t = np.arange(121) * dt
    step = (t >= 5).astype(float)
    raw = step + 0.04 * np.sin(2 * np.pi * 0.7 * t) + 0.02 * np.cos(2 * np.pi * 1.9 * t)
    causal, centered = moving_average(raw, n), moving_average(raw, n, True)
    causal_ideal, centered_ideal = moving_average(step, n), moving_average(step, n, True)
    assert np.all(causal_ideal[t < 5] == 0)
    assert np.any(centered_ideal[t < 5] > 0)
    assert abs(t[np.flatnonzero(causal_ideal >= 0.5)[0]] - 6) < 1e-12
    assert abs(t[np.flatnonzero(centered_ideal >= 0.5)[0]] - 5) < 1e-12
    export_csv(slug, ["time_s", "step_normalized", "raw_with_deterministic_ripple", "causal_mean_21", "centered_mean_21"],
               [t, step, raw, causal, centered],
               "Unit step at 5 s plus 0.04*sin(2*pi*0.7*t)+0.02*cos(2*pi*1.9*t); dt=0.1 s; 21-point equal-weight means with edge padding. Centered mean needs 10 future samples (1 s).")
    fig, (ax, bx) = figure(1, 2, size=(12, 5), gridspec_kw={"width_ratios": [1.25, 1]})
    ax.plot(t, raw, color=MUTED, lw=1, alpha=0.7, label="Synthetic samples")
    ax.plot(t, causal, color=ORANGE, label="Causal mean")
    ax.plot(t, centered, color=TEAL, label="Centered mean")
    ax.axvspan(4, 5, color=TEAL, alpha=0.12)
    ax.axvline(5, color=FG, lw=1, ls="--")
    ax.text(2.9, 0.62, "Centered output\nuses the future", ha="center", color=TEAL, fontsize=11)
    ax.set(xlim=(2, 9), ylim=(-0.1, 1.15), xlabel="Time (s)", ylabel="Normalized signal",
           title="A. A smoother trace can hide look-ahead")
    ax.grid(alpha=0.25)
    ax.legend(loc="lower right", fontsize=10)
    bx.axvspan(5, 6.6, color=RED, alpha=0.12)
    bx.axvline(5, color=FG, ls="--", lw=1.2)
    bx.plot([3, 5], [1, 1], color=ORANGE, lw=9, solid_capstyle="butt")
    bx.plot([4, 6], [0, 0], color=TEAL, lw=9, solid_capstyle="butt")
    bx.scatter([3, 5], [1, 1], color=ORANGE, s=35)
    bx.scatter([4, 6], [0, 0], color=TEAL, s=35)
    bx.text(5.55, 1.35, "Future", color=RED, ha="center", fontsize=11)
    bx.text(4.1, -0.65, "21 samples at 10 Hz\nEndpoints span 2 s", ha="center", color=MUTED, fontsize=11)
    bx.set(xlim=(2.6, 6.4), ylim=(-1, 1.7), yticks=[0, 1], yticklabels=["Centered", "Causal"],
           xlabel="Sample time used for output at t = 5 s", title="B. Check the sample window")
    bx.grid(axis="x", alpha=0.25)
    fig.suptitle("Causal filtering or retrospective smoothing? · synthetic example", fontsize=16)
    save(fig, slug, "Causal and centered smoothing use different information",
         "A synthetic unit step at 5 seconds with deterministic ripple is smoothed with 21 equally weighted samples at 10 Hz. A causal average uses samples from 3 to 5 seconds for its output at 5 seconds. A centered average uses 4 to 6 seconds, requiring one second of future data and producing an apparent rise before the true onset. The second panel shows these windows explicitly. No measured sensor data are shown.")


def grouped_evaluation():
    fig, ax = diagram("Separate the recording groups before learning anything", size=(12, 6.4), xlim=(0, 12), ylim=(0, 6.5))
    ax.text(2.5, 6.1, "A. WHOLE GROUPS STAY TOGETHER", ha="center", color=MUTED, fontsize=11)
    ax.text(8.7, 6.1, "B. PREPROCESSING IS PART OF THE MODEL", ha="center", color=MUTED, fontsize=11)
    groups = [(4.65, "Group A  →  TRAIN", TEAL), (3.5, "Group B  →  TRAIN", TEAL),
              (2.35, "Group C  →  VALIDATION", ORANGE), (1.2, "Group D  →  TEST", BLUE)]
    for y, text, color in groups:
        box(ax, 0.25, y, 4.5, 0.85, text, color=color)
    ax.text(2.5, 0.45, "A group is the day, device or site\nwhose transfer you intend to test.",
            ha="center", color=MUTED, fontsize=11)
    stages = [(4.9, "Fit on TRAIN only\nscaler · feature selection · model", TEAL),
              (3.45, "Choose settings with VALIDATION\napply training-fitted transforms", ORANGE),
              (2.0, "Freeze the complete pipeline\nbefore looking at TEST", PURPLE),
              (0.55, "Evaluate TEST once\nreport each held-out group", BLUE)]
    for y, text, color in stages:
        box(ax, 6.1, y, 5.3, 0.95, text, color=color)
    for upper, lower in zip(stages[:-1], stages[1:]):
        arrow(ax, (8.75, upper[0]), (8.75, lower[0] + 0.95))
    ax.plot([5.4, 5.4], [0.3, 5.8], color=GRID)
    save(fig, "m15-grouped-evaluation", "Split whole recording groups and fit preprocessing on training data",
         "A conceptual workflow assigns complete recording groups A and B to training, C to validation and D to final testing. A group represents the day, device or site whose transfer is under study. The pipeline fits scaling, feature selection and model parameters only on training data, chooses settings using validation, then freezes before scoring the test groups. The diagram contains no accuracy results.")


def plume_sampling_response():
    slug = "m16-plume-sampling-response"
    dt, tau, interval = 0.01, 0.8, 1.0
    t = np.arange(0, 10 + dt / 2, dt)
    u = np.zeros_like(t)
    for onset in [1.15, 2.15, 4.15, 4.65, 7.15]:
        start = round(onset / dt)
        u[start:start + 15] = 1
    y = first_order(u, dt, tau)
    sampled = np.arange(0, len(t), round(interval / dt))
    raw_samples = np.full_like(t, np.nan)
    filtered_samples = np.full_like(t, np.nan)
    raw_samples[sampled], filtered_samples[sampled] = u[sampled], y[sampled]
    t90 = tau * np.log(10)
    step_response = first_order(np.ones_like(t), dt, tau)
    measured_crossing = t[np.flatnonzero(step_response >= 0.9)[0]]
    assert 0 <= measured_crossing - t90 < dt
    assert np.count_nonzero(np.diff(np.r_[0, u]) == 1) == 5
    assert np.all(u[sampled] == 0)
    assert np.any(y[sampled] > 0)
    export_csv(slug, ["time_s", "plume_normalized", "chemical_response_normalized", "instantaneous_sample", "response_sample"],
               [t, u, y, raw_samples, filtered_samples],
               "Five 0.15 s unit pulses begin at 1.15,2.15,4.15,4.65,7.15 s; first-order tau=0.8 s; dt=0.01 s; sampling every 1 s starting at 0; t90=0.8*ln(10)=1.842068 s.")
    fig, (ax, bx) = figure(1, 2, size=(12, 5.7), gridspec_kw={"width_ratios": [1.45, 1]})
    ax.step(t, u, where="post", color=TEAL, lw=1.6, label="Plume events")
    ax.plot(t, y, color=ORANGE, label="Chemical response")
    ax.scatter(t[sampled], y[sampled], color=ORANGE, s=36, zorder=4, label="Response sampled at 1 Hz")
    ax.scatter(t[sampled], u[sampled], facecolors="none", edgecolors=BLUE, s=40, zorder=5,
               label="Instantaneous samples: all miss")
    ax.set(xlim=(0, 10), ylim=(-0.05, 1.15), xlabel="Time (s)", ylabel="Normalized signal",
           title="A. Brief events can fall between samples")
    fig.legend(*ax.get_legend_handles_labels(), loc="outside lower center", ncols=2, fontsize=10)
    ax.grid(alpha=0.25)
    lengths = [0.15, interval, t90]
    for y_pos, length, color in zip([2, 1, 0], lengths, [TEAL, BLUE, ORANGE]):
        bx.barh(y_pos, length, height=0.25, color=color)
        bx.text(length + 0.06, y_pos, f"{length:.2f} s", color=color, va="center", fontsize=11)
    bx.set(xlim=(0, 2.55), ylim=(-0.65, 2.65), yticks=[0, 1, 2],
           yticklabels=["Step-response t₉₀", "Sample interval", "Event duration"],
           xlabel="Duration (s)", title="B. Three distinct timescales")
    bx.grid(axis="x", alpha=0.25)
    bx.text(1.25, -0.5, "t₉₀ = τ ln(10), with τ = 0.8 s", ha="center", color=MUTED, fontsize=10.5)
    fig.suptitle("Sampling speed is not chemical response speed · synthetic model", fontsize=16)
    save(fig, slug, "Separate plume duration, sample interval and chemical response",
         "Five synthetic plume events each last 0.15 seconds. Instantaneous sampling at one-second intervals misses all five because of their chosen phase. A first-order response with time constant 0.8 seconds leaves broadened, attenuated tails that may be sampled, without preserving the original event structure. A second panel compares event duration 0.15 seconds, sample interval 1 second and step-response t90 of 1.84 seconds. These parameters do not specify ODK performance.")


def active_sensing_loop():
    fig, ax = diagram("A sensing action changes the evidence available next", size=(12, 6.1), xlim=(0, 12), ylim=(0, 6))
    ax.text(3.2, 5.6, "A. CLOSE THE LOOP", ha="center", color=MUTED, fontsize=11)
    box(ax, 0.25, 3.8, 2.6, 1.1, "Observe\ngas · pose · time", color=TEAL)
    box(ax, 3.8, 3.8, 2.6, 1.1, "Update belief\nkeep uncertainty", color=BLUE)
    box(ax, 3.8, 1.35, 2.6, 1.1, "Choose action\nunder a stated goal", color=ORANGE)
    box(ax, 0.25, 1.35, 2.6, 1.1, "Move and sample\naccount for delay", color=PURPLE)
    arrow(ax, (2.9, 4.35), (3.75, 4.35))
    arrow(ax, (5.1, 3.75), (5.1, 2.5))
    arrow(ax, (3.75, 1.9), (2.9, 1.9))
    arrow(ax, (1.55, 2.5), (1.55, 3.75))
    ax.text(3.2, 0.6, "Log the action as well as the reading.\nThe policy influences where data are collected.",
            ha="center", color=MUTED, fontsize=11)
    ax.plot([7, 7], [0.4, 5.25], color=GRID)
    ax.text(9.55, 5.6, "B. TWO REASONS TO MOVE", ha="center", color=MUTED, fontsize=11)
    box(ax, 7.55, 3.55, 4, 1.35, "Exploit\nMove toward the most likely\nsource under the current belief.", color=ORANGE)
    box(ax, 7.55, 1.45, 4, 1.35, "Explore\nChoose a new sample that can\ndistinguish competing explanations.", color=BLUE)
    ax.text(9.55, 0.6, "Compare policies with the same starts,\nbudgets and independent success rule.",
            ha="center", color=MUTED, fontsize=11)
    save(fig, "m17-active-sensing-loop", "Active sensing connects observations, beliefs and actions",
         "A closed loop links gas, pose and time observations to an uncertain belief, an action chosen under an explicit goal, and movement that determines the next sample. The second panel distinguishes moving toward a likely source from moving to resolve uncertainty. Policies should be compared using matched starting conditions, budgets and an independent success criterion. This is an original conceptual robotics diagram, not a device architecture.")


def independent_evaluation():
    fig, ax = diagram("Keep observation, prediction and reference evidence separate", size=(12, 6.3), xlim=(0, 12), ylim=(0, 6.3))
    ax.text(3.8, 5.9, "A. THE MODEL CANNOT DEFINE ITS OWN TRUTH", ha="center", color=MUTED, fontsize=11)
    box(ax, 0.15, 4.1, 2.2, 1.1, "Observations\ngas + vision\naligned timestamps", color=TEAL, fontsize=11)
    box(ax, 2.95, 4.1, 1.9, 1.1, "Frozen model\nunder test", color=ORANGE, fontsize=11)
    box(ax, 5.45, 4.1, 2, 1.1, "Prediction\n+ uncertainty", color=BLUE, fontsize=11)
    arrow(ax, (2.4, 4.65), (2.9, 4.65))
    arrow(ax, (4.9, 4.65), (5.4, 4.65))
    box(ax, 0.15, 1.3, 2.8, 1.35, "Independent reference\nknown source / external\nmeasurement / adjudication", color=PURPLE, fontsize=11)
    box(ax, 4.45, 1.3, 3, 1.35, "Held-out evaluation\nerror · uncertainty\nfailures + exclusions", color=BLUE, fontsize=11)
    arrow(ax, (3, 1.975), (4.4, 1.975), color=PURPLE)
    arrow(ax, (6.45, 4.05), (6.45, 2.7), color=BLUE)
    ax.text(3.8, 0.5, "Reference labels are withheld from prediction and scoring is specified in advance.",
            ha="center", color=MUTED, fontsize=10.5)
    ax.plot([7.95, 7.95], [0.3, 5.45], color=GRID)
    ax.text(10, 5.9, "B. TEST WHAT FUSION ADDS", ha="center", color=MUTED, fontsize=11)
    for y, text, color in [(4.45, "Gas only", TEAL), (3.3, "Vision only", ORANGE),
                            (2.15, "Gas + vision", BLUE), (1.0, "Control: shuffled pairing", PURPLE)]:
        box(ax, 8.35, y, 3.3, 0.8, text, color=color, fontsize=11.5)
    ax.text(10, 0.4, "Same held-out sessions + metric\nReport costs and failed predictions too.",
            ha="center", color=MUTED, fontsize=10.5)
    save(fig, "m19-independent-evaluation", "Evaluate multimodal predictions against independent evidence",
         "Observations from gas and vision enter a frozen model, which produces a prediction and uncertainty. A separate independent reference enters the held-out evaluator, not the prediction path. A comparison panel lists gas-only, vision-only, gas-plus-vision and shuffled-pairing control models under the same sessions and metric. No performance numbers are asserted, and model output is not treated as ground truth.")


def main():
    transport_cascade()
    measurement_choice()
    observation_clocks()
    causal_and_centered()
    grouped_evaluation()
    plume_sampling_response()
    active_sensing_loop()
    independent_evaluation()
    print("Validated synthetic model assertions; exported 8 SVGs, 8 temporary PNG previews and 4 CSVs.")


if __name__ == "__main__":
    main()
