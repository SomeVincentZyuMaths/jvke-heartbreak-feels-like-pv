// -- night.frag
in vec2 uv;
out vec4 color;
uniform sampler2D coverArt, grain;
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

void main(){
    vec2 p = vec2(uv.x,1.-uv.y)*vec2(1920.,1080.);
    float t=moment;
    // Two crops of the same painting meet in the dark centre. Keep the snake
    // beside the lyrics, clear of the piano roll, even during camera movement.
    vec2 drift = vec2(16.*sin(.167*t), 12.*sin(.21*t));
    vec2 leftUV = (p + vec2(655.,44.)+drift)/2130.;
    leftUV.x -= .27*smoothstep(850.,1920.,p.x);
    float scale = 1060.+49.*sin(.147*t);
    vec2 rightUV = (p-vec2(1724.,202.)-drift*.64)/scale+vec2(.535,.648);
    vec3 leftArt = texture(coverArt,leftUV).rgb;
    vec3 rightArt = texture(coverArt,rightUV).rgb;
    float rightWeight = smoothstep(1080.,1510.,p.x)*(1.-smoothstep(.85,1.,rightUV.y));
    vec3 branch = mix(leftArt,rightArt,rightWeight);
    float radial=length((p-vec2(960.,192.))/vec2(806.,403.));
    float edge=smoothstep(.52,1.045,radial);
    float shade=(.075+.83*edge)*(1.-.68*smoothstep(266.,546.,p.y));
    shade *= 1.-.68*smoothstep(.09,.26,leftArt.g-leftArt.r)*(1.-rightWeight);
    vec3 base=mix(vec3(.155,.018,.034),vec3(.067,.013,.023),edge);
    vec3 ink=base+branch*shade*(.91+.12*energy);
    ink += dust(p,106.,.64)*.41*(1.-smoothstep(300.,540.,p.y));
    ink += smoothstep(.54,.99,branch.g)*gold*shade*(.04+.09*bloom);
    float scales=smoothstep(.10,.33,rightArt.g-max(rightArt.r,rightArt.b));
    float aura=exp(-5.*dot(rightUV-vec2(.54,.65),rightUV-vec2(.54,.65))*9.);
    float glimmer = snakePulse*smoothstep(1490.,1630.,p.x);
    ink += glimmer*(vec3(.015,.095,.01)*aura + vec3(.17,.30,.15)*scales);
    color=vec4(ink,1.);
}
