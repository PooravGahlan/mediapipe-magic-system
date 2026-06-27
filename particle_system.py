"""
particle_system.py

Particle engine for Mystic Dual-Hand Spell Shield.
"""

from dataclasses import dataclass
import random
import math
import cv2


@dataclass
class Particle:
    x: float
    y: float
    vx: float
    vy: float
    life: float
    max_life: float
    size: float
    rotation: float
    color: tuple

    def update(self):
        self.x += self.vx
        self.y += self.vy

        self.vx *= 0.98
        self.vy *= 0.98

        self.rotation += 0.1

        self.life -= 0.02

    @property
    def alive(self):
        return self.life > 0

    @property
    def alpha(self):
        return max(0, self.life / self.max_life)



class ParticleSystem:

    def __init__(self, max_particles=1000):
        self.max_particles = max_particles
        self.particles = []


    def emit(self, x, y, amount=10, color=(0,255,255)):

        for _ in range(amount):

            if len(self.particles) >= self.max_particles:
                break

            particle = Particle(
                x=x,
                y=y,
                vx=random.uniform(-3,3),
                vy=random.uniform(-3,3),
                life=random.uniform(20,80),
                max_life=80,
                size=random.uniform(2,6),
                rotation=random.random()*math.pi,
                color=color
            )

            self.particles.append(particle)



    def update(self):

        for particle in self.particles:
            particle.update()

        self.particles = [
            p for p in self.particles
            if p.alive
        ]



    def draw(self, frame):

        for particle in self.particles:

            brightness = int(
                255 * particle.alpha
            )

            color = (
                min(255, particle.color[0]),
                min(255, particle.color[1]),
                min(255, particle.color[2])
            )

            cv2.circle(
                frame,
                (
                    int(particle.x),
                    int(particle.y)
                ),
                int(particle.size),
                color,
                -1,
                cv2.LINE_AA
            )