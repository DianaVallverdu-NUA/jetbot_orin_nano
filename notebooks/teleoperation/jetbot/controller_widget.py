import ipywidgets.widgets as widgets
from IPython.display import display

class ControllerWidget(object):

    def _make_button(self, label, style='', icon=''):
        return widgets.Button(
            description=label, button_style=style, icon=icon,
            layout=widgets.Layout(width='100px', height='60px')
        )

    def build_layout(self):
        self.speed_slider = widgets.FloatSlider(
            value=0.4, min=0.1, max=1.0, step=0.05,
            description='Speed', continuous_update=True,
            layout=widgets.Layout(width='300px')
        )
        self.forward_btn  = self._make_button('Forward',  'success', 'arrow-up')
        self.backward_btn = self._make_button('Backward', 'success', 'arrow-down')
        self.left_btn     = self._make_button('Left',     'info',    'arrow-left')
        self.right_btn    = self._make_button('Right',    'info',    'arrow-right')
        self.stop_btn     = self._make_button('STOP',     'danger',  'stop')
    
        spacer = lambda: widgets.Label(layout=widgets.Layout(width='100px', height='60px'))
    
        dpad = widgets.VBox([
            widgets.HBox([spacer(), self.forward_btn, spacer()]),
            widgets.HBox([self.left_btn, self.stop_btn, self.right_btn]),
            widgets.HBox([spacer(), self.backward_btn, spacer()]),
        ])
        
        self.controls = widgets.VBox([dpad, self.speed_slider])

    def display(self):
        display(self.controls)

    def link_buttons(self, robot):
        self.forward_btn.on_click(lambda b: robot.drive('forward', self.speed_slider.value))
        self.backward_btn.on_click(lambda b: robot.drive('backward', self.speed_slider.value))
        self.left_btn.on_click(lambda b: robot.drive('left', self.speed_slider.value))
        self.right_btn.on_click(lambda b: robot.drive('right', self.speed_slider.value))
        self.stop_btn.on_click(lambda b: robot.drive('stop', self.speed_slider.value))

        def on_speed_change(change):
            if robot.current_direction != 'stop':
                robot.drive(robot.current_direction, self.speed_slider.value)
    
        self.speed_slider.observe(on_speed_change, names='value')

