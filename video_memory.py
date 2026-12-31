import marimo

app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    mo.md("# Video Tensor Memory Explorer")
    return (mo,)


@app.cell
def _(mo):
    resolution = mo.ui.dropdown(
        ["720p", "1080p", "1440p", "2160p"],
        value="1080p",
        label="Resolution"
    )
    duration = mo.ui.slider(
        1, 20, value=10, label="Duration"
    )
    fps = mo.ui.dropdown(
        ["16", "24", "30", "60"],
        value="16", label="FPS"
    )
    mo.vstack([resolution, duration, fps])
    return resolution, duration, fps


@app.cell
def _(mo, resolution, duration, fps):
    w, h = {
        "720p": (1280, 720),
        "1080p": (1920, 1080),
        "1440p": (2560, 1440),
        "2160p": (3840, 2160)
    }[resolution.value]

    frames = duration.value * int(fps.value)
    memory = w * h * frames * 3 * 2 / 1024**3

    mo.md(f"""
    ## Estimated FP16 RGB Tensor Memory
    - Resolution: {w} x {h}
    - Frames: {frames}
    - Raw tensor memory: {memory:.3f} GiB

    Theoretical RGB storage estimate only.
    Actual model memory requires GPU testing.
    """)
    return


if __name__ == "__main__":
    app.run()
