import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo


    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Color Led emulation
    """)


@app.class_definition
class RGBLED:
    """An LED with three independently adjustable light channels."""

    def __init__(self, red=0, green=0, blue=0):
        self._dependents = []
        self.set_rgb(red, green, blue)

    @property
    def rgb(self):
        return self.red, self.green, self.blue

    def subscribe(self, dependent):
        self._dependents.append(dependent)
        dependent.update(self)

    def set_rgb(self, red, green, blue):
        channels = (red, green, blue)
        if any(type(value) is not int or not 0 <= value <= 255 for value in channels):
            raise ValueError("RGB channels must be integers from 0 to 255.")
        self.red, self.green, self.blue = channels
        for dependent in self._dependents:
            dependent.update(self)


@app.cell(hide_code=True)
def _():
    import io
    import pygame

    class RGBLEDView:
        """Draw the LED with pygame and export it for display in marimo."""

        def __init__(self, model):
            self.surface = pygame.Surface((256, 192))
            model.subscribe(self)

        def update(self, model):
            self.surface.fill((22, 25, 31))
            center = (128, 96)
            pygame.draw.circle(self.surface, (68, 74, 84), center, 65)
            pygame.draw.circle(self.surface, model.rgb, center, 61)

        def png(self):
            buffer = io.BytesIO()
            pygame.image.save(self.surface, buffer, "led.png")
            return buffer.getvalue()

    return (RGBLEDView,)


@app.cell(hide_code=True)
def _(RGBLEDView, mo):
    led = RGBLED(red=255)
    led_view = RGBLEDView(led)

    red_slider = mo.ui.slider(0, 255, value=led.red, label="Red", show_value=True)
    green_slider = mo.ui.slider(0, 255, value=led.green, label="Green", show_value=True)
    blue_slider = mo.ui.slider(0, 255, value=led.blue, label="Blue", show_value=True)
    mo.vstack([red_slider, green_slider, blue_slider])
    return blue_slider, green_slider, led, led_view, red_slider


@app.cell(hide_code=True)
def _(blue_slider, green_slider, led, led_view, mo, red_slider):
    led.set_rgb(red_slider.value, green_slider.value, blue_slider.value)
    mo.image(led_view.png(), alt=f"LED with RGB values {led.rgb}", width=256)


if __name__ == "__main__":
    app.run()
