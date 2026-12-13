// -- details.frag
in vec2 uv;
out vec4 color;
uniform sampler2D trace, journey, overtones;
uniform float moment, duration, speed, top, headY, opacity, scoreFade, fps;
uniform vec2 residual;
uniform vec4 breaths;
const vec3 gold = vec3(1., .726, .37);
const vec3 jade = vec3(.45, .908, .699);
const vec3 silk = vec3(1., .92, .739);

float stroke(float x, float w) { return 1. - smoothstep(w, w+.95, abs(x)); }

vec4 songMap(vec2 p) {
    float u = (p.x - 731.) / 756.;
    if (u < 0. || u > 1. || abs(p.y) > 22. || scoreFade < .001) discard;
    float head = (u - moment/duration)*756.;
    float col = u * float(textureSize(journey, 0).x);
    vec2 levels = texture(journey, vec2(u,.5)).rg;
    float h = (p.y < 0. ? levels.x : levels.y)*16. + .5;
    float crest = 1. - smoothstep(h-.7, h+.7, abs(p.y));
    float ink = crest*stroke((fract(col)-.5)*2.1,.33);
    vec3 tint = mix(gold, jade, smoothstep(.1,.95,u));
    float line = stroke(p.y,.12)*.19;
    float position = stroke(head,.44)*stroke(p.y,16.);
    float stone = stroke(abs(head)+abs(p.y+17.),3.);
    float alpha = max(max(ink, line)*(.33+.55*step(head,0.)), max(position,stone));
    vec3 c = mix(tint, silk, exp(-abs(head)/9.));
    return vec4(c, alpha * opacity * scoreFade);
}

// 'partials' carries one tracked peak in each register of the separated
// accompaniment. This layer is independent of the published piano notes.
vec4 harmonics(vec2 p) {
    float t = moment+(p.x-704.)/speed;
    if (p.x<272. || p.x>1824. || t<0. || t>duration || scoreFade<.001) discard;
    float count = float(textureSize(overtones, 0).x);
    float frame = t*fps;
    float i = floor(frame);
    vec4 a = texture(overtones,vec2((i+.5)/count,.5));
    vec4 b = texture(overtones,vec2((i+1.5)/count,.5));
    vec4 sampleAt = mix(a,b,fract(frame));
    // A jump to another overtone is a new ridge, not a glissando.
    vec2 jumps = step(vec2(1.6), abs(a.xz-b.xz));
    vec2 pitch = mix(sampleAt.xz, fract(frame)<.5 ? a.xz : b.xz, jumps);
    vec2 energy = smoothstep(vec2(.10),vec2(.97),sampleAt.yw);
    vec2 y = residual.x + residual.y * (.90 - (pitch-35.)*.80/57.);
    vec2 d = abs(y-p.y);
    float strike = exp(-abs(p.x-704.)/9.);
    vec2 line = 1.-smoothstep(.25+.61*energy,1.32+.61*energy,d);
    vec2 alpha = sqrt(energy)*(line*.87 + .32*exp(-d*.48));
    vec3 hue = mix(jade,gold,step(alpha.y,alpha.x));
    float ink = max(alpha.x,alpha.y);
    return vec4(mix(hue,silk,strike),min(1.,ink*(1.+strike))*opacity*scoreFade);
}

void main() {
    vec2 p = vec2(uv.x, 1.-uv.y)*vec2(1920.,1080.);
    if (p.y >= residual.x && p.y < residual.x+residual.y) {
        color = harmonics(p);
        return;
    }
    if (p.y < top) {
        color = songMap(p-vec2(0.,headY));
        return;
    }
    float y = p.y-top;
    if (y > 79.5 || p.x < 67. || p.x > 1851.) discard;
    vec3 c = vec3(.110, .028, .038) + .024*vec3(1.,.67,.49)*cos(p.x*.004);
    float opacityHere = .81;
    float play = p.x - 704.;
    float t = moment + play / speed;
    float shine = exp(-abs(play)/10.);
    if (p.x >= 272. && p.x < 1824. && t>=0. && t<duration) {
        vec2 size = vec2(textureSize(trace,0));
        float x = (t*60.+.5)/size.x;
        if (y >= 20. && y < 48.) {
            // Keep high partials at the top. Average neighbourhood samples
            // when displaying 86 measured frequencies in 28 screen pixels.
            float bin = (1.5 + (47.5-y)/27.*(size.y-2.))/size.y;
            vec2 at = vec2(x,bin);
            vec2 dv = vec2(0.,1./size.y);
            float f = (.50*texture(trace,at).r + .25*texture(trace,at+dv).r + .25*texture(trace,at-dv).r);
            vec3 hot = mix(vec3(.965,.316,.214),gold,smoothstep(.23,.68,f));
            c += mix(hot,silk,smoothstep(.53,1.,f)) * f * (1.03+.40*shine);
            for (int i=0; i<4; i++) {
                float distance = (t-breaths[i])*speed;
                c += jade*(.4*stroke(distance,.74) + .12*exp(-abs(distance)/6.));
            }
        } else if (y >= 49.) {
            float side = texture(trace,vec2(x,.5/size.y)).r;
            float dy = abs(y-63.);
            float profile = 12.*side;
            float fill = 1.-smoothstep(profile-.6,profile+.6,dy);
            c += jade*(.11*stroke(dy,.24)+.32*fill+.57*stroke(dy-profile,.12)*smoothstep(.02,.3,side));
        }
        if (y>20.) c += gold*(.13*shine + .88*stroke(play,.53));
        c += gold*.12*stroke(y-48.,.05);
    }
    c += gold * (.34*stroke(y,.55)+.30*stroke(y-79.,.55));
    color = vec4(c, opacity*opacityHere);
}
