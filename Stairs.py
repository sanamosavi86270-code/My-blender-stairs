# Import the Blender Python API
import bpy

# Import the math module for trigonometric functions
import math

# Select all objects in the scene
bpy.ops.object.select_all(action='SELECT')

# Delete all selected objects
bpy.ops.object.delete()

# Define the number of steps to create
number_of_steps = 20

# Define the height of each step
step_height = 0.2

# Define the rotation angle between each step (in radians)
rotation_angle = 0.3

# Loop through each step
for i in range(number_of_steps):
    # Add a new cube mesh to the scene
    bpy.ops.mesh.primitive_cube_add(size=2)
    
    # Get reference to the newly created cube
    step = bpy.context.active_object
    
    # Scale the cube to make it look like a step (wider, shorter, flatter)
    step.scale = (1.5, 0.5, 0.1)
    
    # Set the vertical position based on step number
    step.location.z = i * step_height
    
    # Rotate each step around the Z axis
    step.rotation_euler.z = i * rotation_angle
    
    # Position each step along the X axis using cosine for circular distribution
    step.location.x = math.cos(i * rotation_angle) * 2
    
    # Position each step along the Y axis using sine for circular distribution
    step.location.y = math.sin(i * rotation_angle) * 2
