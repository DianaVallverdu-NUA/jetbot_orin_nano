import traitlets
import ipywidgets.widgets as widgets
from IPython.display import display
from .image import bgr8_to_jpeg

class CameraWidget():

    def __init__(self):
        self.image = widgets.Image(format='jpeg', width=300, height=300)

    def link_camera(self, camera):
        camera_link = traitlets.dlink((camera, 'value'), (self.image, 'value'), transform=bgr8_to_jpeg)
        

    def display(self):
        display(self.image)