from manim import *
import operator as op
class ChargeParticle(Dot):
    CONFIG = {
        "radio": 0.5
    }
    def __init__(self, sign=True, **kwargs):
        super().__init__(**kwargs)
        self.set(width=self.CONFIG['radio'])
        self.set_color(BLUE)
        TEX = "+" if sign else "-"
        self.add(Tex(TEX))

        # Atributos para movimiento
        self.velocity = rotate_vector(np.random.random()*RIGHT, np.random.uniform(0, TAU))
        self.charge = 1 if sign else -1
        self.center = np.array(self.get_center())
        self.vector_func = None  # <-- aquí guardaremos la función del campo

    def set_vector_field(self, func):
        """Asignar la función del campo vectorial a esta partícula."""
        self.vector_func = func
        self.add_updater(self.update_particle)

    def update_particle(self, dt):
        if self.vector_func is None:
            return

        # Calculamos fuerza en el centro actual
        force = self.vector_func(self.get_center())

        # Movemos la partícula
        self.center += self.velocity * dt

        # Rebote contra los bordes de la pantalla
        for i, L in zip([0,1], [config['frame_width']/2, config['frame_height']/2]):
            if abs(self.center[i]) > L:
                self.center[i] = np.sign(self.center[i])*L
                self.velocity[i] *= -1*op.mul(np.sign(self.velocity[i]), np.sign(self.center[i]))

        # Aplicamos desplazamiento
        self.move_to(self.center)
