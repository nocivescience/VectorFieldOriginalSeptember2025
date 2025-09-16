from manim import *
import numpy as np

# --- Definimos el campo Coulomb ---
def coulomb_field(charges, radius=0.5):
    def func(point):
        result = np.zeros(3)
        for carga in charges:
            center = carga.get_center()
            q = carga.charge
            r = point - center
            norm = np.linalg.norm(r)
            if norm < 1e-6:  # evitar división por 0
                continue
            if norm < radius:
                r /= radius**3
            else:
                r /= norm**3
            result += q * r
        return result
    return func


class MovingCharges(Scene):
    def construct(self):
        # --- Creamos dos cargas con signo ---
        pos_charge = Dot(color=BLUE).move_to([-2, 0, 0])
        pos_charge.charge = +1

        neg_charge = Dot(color=RED).move_to([2, 0, 0])
        neg_charge.charge = -1

        charges = VGroup(pos_charge, neg_charge)

        # --- Creamos el campo vectorial ---
        vector_field = ArrowVectorField(coulomb_field(charges))

        # --- Updater para actualizar el campo si las cargas se mueven ---
        def update_field(field):
            new_field = ArrowVectorField(coulomb_field(charges))
            field.become(new_field)

        vector_field.add_updater(update_field)

        self.add(vector_field, charges)

        # --- Animamos las cargas para que se muevan ---
        self.play(pos_charge.animate.shift(RIGHT*4), run_time=4)
        self.play(neg_charge.animate.shift(LEFT*4), run_time=4)

        self.wait()
