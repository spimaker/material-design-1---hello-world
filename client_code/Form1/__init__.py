from ._anvil_designer import Form1Template
from anvil import *

class Form1(Form1Template):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)


    # Any code you write here will run before the form opens.

  def text_box_1_pressed_enter(self, **event_args):
    my_message = self.text_box_1.text
    alert('You typed: ' + my_message)