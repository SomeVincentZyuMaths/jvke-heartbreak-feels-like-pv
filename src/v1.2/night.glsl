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

uniform sampler2D plate;
uniform float arc;
uniform bool snakeOnly;

// Inverse displacement is evaluated on the original pigment. Only the
// silhouette moves, so the brushstrokes of the exposed branch stay fixed.
vec2 displacement(vec2 q, float lift) {
    float head = (1. - smoothstep(187., 259., q.x + .33*(q.y-147.)))
               * (1. - smoothstep(149., 184., q.y));
    vec2 neck = vec2(-23., -20.) + .086*vec2(113.-q.y, q.x-182.);
    float bend = exp(-dot((q-vec2(255.,150.))/vec2(28.,34.),
                          (q-vec2(255.,150.))/vec2(28.,34.)));
    float coil = smoothstep(261.,335.,q.y) * (1. - smoothstep(355.,430.,q.y))
               * (1. - smoothstep(155.,261.,q.x));
    return (neck*head + vec2(5.,-5.)*bend)*lift + vec2(-10.,4.)*coil*lift*lift;
}

float strokeDistance(vec2 p, vec2 a, vec2 b) {
    vec2 ab = b-a;
    float t = clamp(dot(p-a,ab)/max(dot(ab,ab),.001),0.,1.);
    return length(p-a-ab*t);
}

vec3 serpent(vec2 q) {
    const vec2 origin = vec2(412.,550.);
    vec3 source = texture(coverArt,(origin+q)/1254.,-.25).rgb;
    if (q.x < 65. || q.x > 356. || q.y < 7. || q.y > 460.) return source;
    float lift = .5+.5*cos(arc);
    vec2 sampleAt = q;
    for (int i=0; i<5; ++i) sampleAt = q-displacement(sampleAt,lift);
    vec3 base = textureLod(plate,q/512.,.16).rgb;
    float alpha = textureLod(plate,sampleAt/512.,.1).a;
    vec3 scales = textureLod(coverArt,(origin+sampleAt)/1254.,.08).rgb;
    vec3 painted = mix(base,scales,alpha);
    // Hold the weight of the coil where it wraps around the trunk.
    float neck = 1.-smoothstep(178.,213.,q.y);
    float belly = smoothstep(258.,285.,q.y)*(1.-smoothstep(207.,257.,q.x));
    float area = max(neck,belly)*smoothstep(79.,124.,q.x)
               * (1.-smoothstep(291.,335.,q.x))*(1.-smoothstep(418.,450.,q.y));
    vec3 result = mix(source,painted,area);
    // A quick forked tongue at the peak of each lift, picked out in rose gold.
    float peak = abs(atan(sin(arc),cos(arc)));
    float flick = 1.-smoothstep(.045,.28,peak);
    if (flick > .015 && q.y < 112. && q.x < 168.) {
        vec2 mouth = vec2(157.,96.);
        vec2 p = q-mouth-displacement(mouth,lift);
        vec2 tip = vec2(-25.,-13.+3.*sin(arc*21.))*flick;
        float d = strokeDistance(p,vec2(0.),tip);
        d = min(d,strokeDistance(p,tip,tip+vec2(-8.,.1)*flick)+.42);
        d = min(d,strokeDistance(p,tip,tip+vec2(-4.8,-6.7)*flick)+.42);
        float opacity = (1.-alpha)*smoothstep(.05,.48,flick);
        result = mix(result,vec3(.19,.016,.023),opacity*(1.-smoothstep(1.05,2.25,d)));
        result = mix(result,vec3(1.,.54,.36),opacity*(1.-smoothstep(.18,1.18,d)));
    }
    return result;
}

void main() {
    if (snakeOnly) {
        color = vec4(serpent(uv*512.),1.);
        return;
    }
    vec2 p = vec2(uv.x, 1. - uv.y) * vec2(1920., 1080.);
    vec2 drift = vec2(12. * sin(.167*moment), 9. * sin(.21*moment));

    // Frame both blossoms above the score. Use a separate close-up so even
    // the nearest petals have more than one source texel per screen pixel.
    vec2 flowerUV = (p - vec2(189., 162.) + drift) / (818. + 17.*sin(.128*moment))
                  + vec2(.334, .281);
    vec2 snakeUV = (p - vec2(1724., 198.) - drift*.64) / (1015. + 28.*sin(.147*moment))
                 + vec2(.535, .648);
    // Carry the blooms together on the branch, tapering to its fixed base.
    float breeze = sin(moment*1.439897 + 1.2)*.68 + sin(moment*.719948)*.32;
    float spring = 1. - smoothstep(.25,.67,flowerUV.x);
    flowerUV += vec2(.009*breeze,.006*sin(moment*1.439897))*spring;
    vec3 flowers = texture(flowerArt, flowerUV, -.38).rgb;
    vec3 snake = serpent(snakeUV*1254.-vec2(412.,550.));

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
