// -- event.vert
in vec4 note;
in float family;
uniform float moment, speed;
uniform vec4 screenRows[8];
out vec2 local;
flat out float widthPx, weight, playing, past, visibility;
flat out int kind;

void main() {
    kind = int(family+.5);
    int lane = kind < 2 ? kind+1 : (kind == 5 ? 0 : kind+3);
    vec4 row = screenRows[lane];
    visibility = smoothstep(.10,.68,row.y/row.w);
    float x = 704. + (note.x-moment)*speed;
    widthPx = kind<2 ? max(2.,(note.y-note.x)*speed) : 0.;
    if (visibility <= .001 || x > 1836. || x+widthPx < 260.) {
        gl_Position = vec4(2.,2.,0.,1.);
        return;
    }

    weight = note.w;
    // Keep short grace notes visible through at least one display refresh.
    float age = moment-note.x;
    float release = moment-note.y;
    playing = smoothstep(-.014,.024,age)
            * (1.-smoothstep(.0, .13, kind<2 ? release : age));
    past = smoothstep(.0,.16,release);
    const vec2 corners[4] = vec2[4](vec2(0,0),vec2(1,0),vec2(0,1),vec2(1,1));
    vec2 corner = corners[gl_VertexID];
    local = vec2(mix(-10.,widthPx+10.,corner.x),mix(-9.,9.,corner.y));
    float y = row.x + (note.z-row.z)*row.y/row.w;
    vec2 p = vec2(x,y)+local;
    gl_Position = vec4(p.x/960.-1., 1.-p.y/540., 0., 1.);
}

// -- event.frag
in vec2 local;
flat in float widthPx, weight, playing, past, visibility;
flat in int kind;
uniform float renderWidth, scoreOpacity, speed;
out vec4 color;

float stripe(float d, float r) { return 1.-smoothstep(r,r+.98,d); }

float mark(vec2 q) {
    if (kind < 2) {
        float body = length(vec2(q.x-clamp(q.x,0.,widthPx),q.y));
        float tip = length((q-vec2(.55,0.))*vec2(.86,1.));
        float stroke = stripe(body,.59+.83*weight+.12*playing);
        return max(stroke,stripe(tip,1.76+.68*weight+.18*playing));
    }
    if (kind == 5) return stripe(abs(q.x),.46)*stripe(abs(q.y+1.),2.6);
    float r = 2.05+weight*2.05+playing*.73;
    if (kind == 2) return stripe(length(q),r);
    if (kind == 3) {
        float d = abs(q.x)+abs(q.y);
        return max(stripe(abs(d-r),.84),.45*playing*stripe(d,r));
    }
    float diagonal = min(abs(q.x-q.y*.77),abs(q.x+q.y*.77))*.79;
    return stripe(diagonal,.65)*stripe(length(q),r+.5);
}

void main() {
    float x = gl_FragCoord.x*1920./renderWidth;
    if (x<272. || x>1824.) discard;
    // Integrate the silhouette over a 12 ms shutter. Only
    // edges soften; the fixed playhead and the pitch centre stay sharp.
    vec2 stepX = vec2(.004*speed,0.);
    float coverage = (mark(local-stepX)+mark(local)+mark(local+stepX))/3.;
    float edge = smoothstep(0.,14.,min(x-272.,1824.-x));
    vec3 pigment = kind==0 ? petal : kind==1 ? leaf :
                   kind==2 ? pollen : kind==3 ? bud : vec3(.827,.847,.682);
    if (kind==5) pigment=leaf;
    pigment = mix(pigment,stem,.43*past);
    pigment = mix(pigment,pollen,playing);
    if (kind<2) pigment = mix(pigment,petal,.64*playing*stripe(abs(local.y),.36));
    color = vec4(pigment,coverage*edge*(.82+.18*weight)*visibility*scoreOpacity);
}

// -- strike.vert
in vec4 note;
in float family;
uniform vec4 pianoRows[2];
uniform float moment, scoreOpacity;
out vec2 offsetPx;
flat out float power, attack;
void main() {
    vec4 row = pianoRows[int(family+.5)];
    float age = moment-note.x;
    if (age < -.018 || moment >= note.y+.13 || row.y < 1.) {
        gl_Position = vec4(2.,2.,0.,1.);
        return;
    }
    float y = row.x+(note.z-row.z)*row.y/row.w;
    float rise = smoothstep(-.018,.018,age);
    float release = 1.-smoothstep(0.,.13,moment-note.y);
    attack = exp(-max(0.,age)/.086);
    power = scoreOpacity*rise*release*(.60+.40*note.w);
    const vec2 corners[4] = vec2[4](vec2(-1,-1),vec2(1,-1),vec2(-1,1),vec2(1,1));
    offsetPx = corners[gl_VertexID]*vec2(28.,17.);
    vec2 p = vec2(704.,y)+offsetPx;
    gl_Position = vec4(p.x/960.-1.,1.-p.y/540.,0.,1.);
}
