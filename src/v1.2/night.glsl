// -- night.frag
#include "garden.glsl"
uniform bool snakeOnly;

void main() {
    vec2 p = vec2(uv.x, 1. - uv.y) * vec2(1920., 1080.);
    color = vec4(snakeOnly ? serpent(uv*512.) : garden(p), 1.);
}
