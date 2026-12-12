
import numpy as np
import bpy
import sys 

sys.path.append("C:\\Users\\simon\\Kodeprojekter\\Celestial bodies\\src")

from constants import *
from classes import *
from save_and_load import *


def animate_main():
    system_name = "Solar System"
    times_specs = [0, year, 365]

    system = load_system(system_name)
    position_trajectories = load_trajectories(system, times_specs)


    delete_all_objects()
    initialize_camera()
    initialize_bodies(system)
    construct_frames(system, times_specs, position_trajectories)


###
# Delete all objects to clear the scene
### 
def delete_all_objects():
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()


###
# Create a camera
### 
def initialize_camera():
    bpy.ops.object.camera_add(location=(0, 3, 2), rotation=(1, 0, np.pi), scale=(1, 1, 1))


###
# Create appropriate spheres for each celestial body
### 
def initialize_bodies(system):
    for i, body in enumerate(system.bodies):
        r = system.normalize_length(body.radius)
        
        bpy.ops.mesh.primitive_uv_sphere_add(location=system.initial_positions_norm[i], scale=(r, r, r))
        bpy.ops.object.shade_smooth()
        bpy.context.selected_objects[0].name = body.name


###
# Function to update positions of bodies for animation
### 
def update_bodies(scene, system, position_trajectories):
    times_n = scene.frame_current
    for i in range(system.N):
        obj = bpy.data.objects[system.body_names[i]]
        obj.location = system.normalize_length(position_trajectories[times_n, i, :])
        obj.data.update()


###
# Build the frames of the animation
### 
def construct_frames(system, times_specs, position_trajectories):
    bpy.data.scenes['Scene'].frame_start = 0
    bpy.data.scenes['Scene'].frame_end = times_specs[2] - 1

    update_func = lambda scene : update_bodies(scene, system, position_trajectories)
    
    bpy.app.handlers.frame_change_pre.clear()
    bpy.app.handlers.frame_change_pre.append(update_func)




animate_main()