import numpy as np
from manim import *

class WhirlpoolM51_Final_3D(ThreeDScene):
    def construct(self):
        self.camera.background_color = "#000005"
        tightness = 0.38
        arms_count = 2
        
        # Position Function
        def get_spiral_pos(theta, arm_offset): 
            r = 0.4 * np.exp(tightness * theta)
            x = r * np.cos(theta + arm_offset) + np.random.normal(0, 0.4)
            y = r * np.sin(theta + arm_offset) + np.random.normal(0, 0.4)
            z = np.random.normal(0, 0.1)
            return np.array([x, y, z])

        # For 3D Stable
        galaxy_main = Group()
        
        # Create Glowing Stars
        for arm in range(arms_count):
            offset = arm * TAU / arms_count
            for _ in range(1600):
                t = np.sqrt(np.random.random()) * 7.5 
                pos = get_spiral_pos(t, offset)
                dist = np.linalg.norm(pos[:2])
                color = interpolate_color(YELLOW_A, BLUE_B, clip(dist/4, 0, 1))
                
                star = Dot(point=pos, radius=0.015, color=color)
                base_op = np.random.uniform(0.3, 0.8)
                star.set_opacity(base_op)
                
                # Individual Star Update
                star.add_updater(
                    lambda m, dt, bo=base_op: m.set_opacity(bo + np.random.uniform(-0.2, 0.2))
                )
                galaxy_main.add(star)

        # Create NGC 5195
        comp_center = get_spiral_pos(7.5, 0)
        companion_core = Sphere(center=comp_center, radius=0.28).set_color("#E6B89C")
        
        companion_stars = Group()
        for _ in range(450):
            rel_pos = np.array([np.random.normal(0, 0.5), np.random.normal(0, 0.5), np.random.normal(0, 0.12)])
            c_star = Dot(point=comp_center + rel_pos, radius=0.015, color=ORANGE)
            # NGC 5195 Stars Glow
            c_star.add_updater(lambda m: m.set_opacity(np.random.uniform(0.2, 0.7)))
            companion_stars.add(c_star)
        
        main_core = Sphere(center=ORIGIN, radius=0.45).set_color(YELLOW)

        # Assembly
        full_system = Group(galaxy_main, companion_stars, companion_core, main_core)
        
        # Rotation Of The System
        full_system.add_updater(lambda m, dt: m.rotate(0.15 * dt, axis=OUT))

        # Camera
        
        # Phi=0 Top View 
        # Zoom=0.4 
        self.set_camera_orientation(phi=0 * DEGREES, theta=-90 * DEGREES, zoom=0.45)
        self.add(full_system)
        self.wait(4)

        # Zoom=0.6
        self.move_camera(
            phi=70 * DEGREES, 
            theta=-45 * DEGREES, 
            zoom=0.6,
            run_time=7, 
            rate_func=smooth
        )
        
        # The Final Round-Robin Of The Galaxy
        self.begin_ambient_camera_rotation(rate=0.08) 
        self.wait(12)
