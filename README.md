# Pytri

A rotating RGB triangle rasterized pixel-by-pixel using Python and Pygame.

Inspired by [Tsoding: Terminal is All You Need](https://youtu.be/hKXsGZGeOic?si=gqBmwe4Theoxb7Ct).

![Pytri](./triangle.gif)

## How it works

### 1. Triangle rotation

The three vertices rotate around a common center, separated by 120°.

Their positions are calculated using sine and cosine:

\[
x_i = c_x + r\cos(\theta_i)
\]

\[
y_i = c_y + r\sin(\theta_i)
\]

where:

\[
\theta_i = \theta + \frac{2\pi i}{3}
\]

### 2. Triangle rasterization

Instead of using Pygame's polygon-drawing function, the program determines which individual pixels belong to the triangle.

It calculates a bounding box around the three vertices and tests the center of each pixel inside that region.

### 3. Barycentric coordinates

For each pixel \(P\), three weights describe its position relative to the triangle's vertices \(A\), \(B\), and \(C\):

\[
P = u_1 A + u_2 B + u_3 C
\]

with:

\[
u_1 + u_2 + u_3 = 1
\]

The weights are calculated by solving a 2×2 linear system using matrix inversion.

A pixel belongs to the triangle when:

\[
u_1 \geq 0,\quad u_2 \geq 0,\quad u_3 \geq 0
\]

### 4. RGB interpolation

Each vertex is assigned a primary color:

- A: Red (255, 0, 0)
- B: Green (0, 255, 0)
- C: Blue (0, 0, 255)

The same barycentric weights interpolate the color of every pixel:

\[
Color(P) = u_1 Color(A) + u_2 Color(B) + u_3 Color(C)
\]

This produces the RGB gradient across the triangle.

## Run

Requires Python and Pygame CE.

```bash
python -m pip install pygame-ce
python main.py
```

Press `Esc` or close the window to exit.
