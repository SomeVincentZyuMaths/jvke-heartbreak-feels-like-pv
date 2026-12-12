// -- night.frag
in vec2 uv;
out vec4 color;
uniform sampler2D coverArt, flowerArt, grain;
uniform float moment, energy, bloom, snakePulse;
const vec3 gold = vec3(1., .818, .462);
const vec3 pale = vec3(.822,.927,.794);

float randomAt(vec2 p) {
    return texture(grain, (p+.5)/256.).r;
}

vec3 dust(vec2 pos, float spacing, float drift) {
    vec2 p = (pos + vec2(moment*drift, moment*drift*.38)) / spacing;
    vec2 cell = floor(p);
    float r = randomAt(cell);
    vec2 offset = vec2(r,randomAt(cell+vec2(33.,124.)));
    vec2 d = (fract(p)-mix(vec2(.14),vec2(.86), offset))*spacing;
    float halo = exp(-dot(d,d)/14.);
    float star = exp(-dot(d,d)/(.4+1.9*r*r));
    float glow = .64+.36*cos(.9*moment+offset.y*123.);
    return mix(pale,gold,r)*(.1*halo+star)*glow*(.22+.78*r);
}

void main() {
    vec2 p = vec2(uv.x, 1. - uv.y) * vec2(1920., 1080.);
    vec2 drift = vec2(12. * sin(.167*moment), 9. * sin(.21*moment));

    // Frame both blossoms above the score. Use a separate close-up so even
    // the nearest petals have more than one source texel per screen pixel.
    vec2 flowerUV = (p - vec2(189., 162.) + drift) / (818. + 17.*sin(.128*moment))
                  + vec2(.334, .281);
    vec2 snakeUV = (p - vec2(1724., 185.) - drift*.64) / (1015. + 28.*sin(.147*moment))
                 + vec2(.535, .648);
    vec3 flowers = texture(flowerArt, flowerUV, -.38).rgb;
    vec3 snake = texture(coverArt, snakeUV, -.25).rgb;

    // The shaded centre falls between the crops to keep type legible and
    // hide the texture boundaries throughout the camera move.
    float left = 1. - smoothstep(313., 671., p.x);
    float right = smoothstep(1257., 1598., p.x);
    float top = 1. - smoothstep(246., 502., p.y);
    float edge = smoothstep(.48, 1.04, length((p-vec2(960.,186.))/vec2(813.,417.)));
    vec3 burgundy = mix(vec3(.196,.025,.042), vec3(.055,.012,.018), edge);
    vec3 canvas = texture(coverArt, (p+drift*.4)/1990.).rgb;
    float subdued = dot(canvas,vec3(.42,.36,.22));
    vec3 ink = burgundy + vec3(.075,.022,.023)*subdued;
    vec3 paint = flowers*left*(1. - smoothstep(445., 684., p.y))
               + snake*right*(1. - smoothstep(399., 521., p.y));
    float shade = (.047+.85*edge)*(.19+.81*top);
    ink += paint*shade*(.91+.105*energy);
    ink += dust(p,106.,.64)*.34*top;
    ink += smoothstep(.54,.99,paint.g)*gold*shade*(.028+.062*bloom);

    // Keep the dark edges between painted scales even at full vocal accent.
    float scales = smoothstep(.12,.42,snake.g-max(snake.r,snake.b));
    vec2 delta = snakeUV-vec2(.54,.65);
    float aura = exp(-45.*dot(delta,delta));
    float pulse = snakePulse * right * (1. - smoothstep(300.,432.,p.y));
    ink += pulse * (vec3(.012,.084,.01)*aura + vec3(.155,.235,.12)*scales);
    color = vec4(ink,1.);
}
