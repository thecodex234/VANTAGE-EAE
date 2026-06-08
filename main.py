from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
app=Ursina()
Sky()
player=FirstPersonController(mouse_sensitivity=Vec2(90,90),
                             y=2,
                             orgin_y=0.5,
                             speed=15,
                             jump_height=3.5,
                             jump_up_duration=1,
                             gravity=0.5,
                             cursor_color=color.red)
ground=Entity(model='plane',scale=(100,1,100),color=color.gray,texture='white_cube',texture_scale=(100,100),
              collider='box')
wall=Entity(model='cube', scale=(1, 5, 10), x=5, y=2.5, collider='box', color=color.orange)

app.run()