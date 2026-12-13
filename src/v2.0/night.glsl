// -- night.frag
#include "../v1.2/garden.glsl"
uniform sampler2D channels, breakWave;
uniform vec4 meters, breaths;
uniform float sleeve, cut, dry, solo;

const float PI = 3.14159265;
const float TAU = 6.28318531;
const vec3 pearl = vec3(1.,.926,.712);
const vec3 amber = vec3(1.,.497,.187);
const vec3 spring = vec3(.60,1.,.52);

float hair(float d, float w) { return 1.-smoothstep(w,w+1.,abs(d)); }
vec2 rotate(vec2 p, float a) {
    float c=cos(a), s=sin(a);
    return mat2(c,s,-s,c)*p;
}

float flint(vec2 p) {
    vec2 t=abs(p);
    return exp(-dot(t,t)*.010)*.41 + exp(-t.x*.065-t.y*1.62)
         + exp(-t.y*.12-t.x*1.4);
}

// The two painted margins carry different channels. A kick lights a
// shoulder of the arc, while the treble extends the fine engraved ticks.
vec3 aureole(vec2 p, bool left) {
    vec2 q=p-vec2(left ? 146. : 1774.,151.);
    float r=length(q);
    if (!left) q.x=-q.x;
    if (r<146. || r>334. || q.x<0.) return vec3(0.);
    float a=atan(q.y,q.x);
    float u=(a+1.)/1.88;
    if (u<=0. || u>=1.) return vec3(0.);
    float fade=smoothstep(0.,.18,u)*(1.-smoothstep(.77,1.,u));
    float section=u*96.;
    float edge=(fract(section)-.5)*r*1.88/96.;
    float band = (floor(section)+.5)/96.;
    vec2 value=texture(channels,vec2(band,.5)).rg;
    float sound=left ? value.x : value.y;
    float radius=210. + 6.*meters.z;
    float dist=r-radius;
    float size=(4.+52.*sound)*(1.-.5*dry);
    vec3 pigment=mix(gold,left ? vec3(1.,.39,.22) : spring,u);
    float light=.64*hair(edge,.58)*hair(dist-.5*size,.5*size);
    float line=.39*hair(dist+8.,.18)+.26*hair(dist+13.,.08);
    float tip=hair(dist-size,.65)*hair(edge,.72);
    float beat=exp(-abs(dist-4.)/22.);
    float stepAngle=.55*sin(moment*.7);
    vec2 flare=q-(radius-8.)*vec2(cos(stepAngle),sin(stepAngle));
    return fade*((light*pigment+tip*pearl*.48+gold*line)*(.56+.54*sound)
               + amber*.29*beat*meters.x + gold*.72*flint(flare));
}

// Polar microgrooves with grazing reflections, a raised edge, and
// a sleeve illustration at the centre. The radial meter is independent
// of the disc's rotation so each frequency keeps the same position.
vec3 record(vec2 q, vec3 paper) {
    float r=length(q);
    float theta=atan(q.y,q.x);
    float spin=(moment-3.2)*TAU*17./148.8;
    float angle=theta-spin;
    float rim=393.;
    float fringe=exp(-abs(r-rim)/46.);
    vec3 c=paper*(1.-.82*(1.-smoothstep(372.,451.,length(q-vec2(9.,21.)))));
    float u=fract(theta/TAU+.25);
    float spoke=192.*u;
    float band=(floor(spoke)+.5)/96.;
    vec2 levels=texture(channels,vec2(band<1.?band:2.-band,.5)).rg;
    float value=band<1. ? levels.y : levels.x;
    float bar=3.+value*55.;
    float mark=hair((fract(spoke)-.5)*13.,1.8)*hair(r-rim-13.-.5*bar,.5*bar);
    c += (gold*.062+amber*.09*meters.x)*fringe;
    c += mix(amber,gold,value)*mark*(.46+.43*value);
    c += gold*.54*hair(r-rim-6.,.36);
    if (r>rim+1.) return c;
    float track=r+.22*sin(angle);
    float thread=.5+.5*cos(TAU*track*.5);
    float groove=.5+.5*cos(TAU*track/7.);
    float lathe=.5+.5*cos(.202*r+.46*sin(r*.137));
    float key=abs(cos(theta+1.14+.034*sin(moment*.38)));
    float wide=pow(key,8.);
    float flank=pow(abs(cos(theta-.67)),22.);
    float blade=pow(key,86.);
    float grit=texture(grain,(q+vec2(19.,87.))/256.).r-.5;
    float sheen=.14+.18*wide+.04*flank+.41*blade;
    float gloss= .48+.20*thread+.20*groove+.16*lathe;
    vec3 disc=vec3(.032,.021,.026)+vec3(.54,.33,.28)*sheen*gloss;
    disc += vec3(.59,.68,.70)*(wide*.16+blade*.29+flank*.11)*gloss;
    disc += grit*.033 + amber*(.04+.07*meters.x)*wide;
    for (int i=0;i<4;i++) {
        float gap=r-(237.+float(i)*37.);
        disc *= 1.-.45*hair(gap,.7);
        disc += pearl*.17*hair(gap-1.6,.12)*(.47+wide);
    }
    disc += pearl*(.41*hair(r-391.,.34)+.12*hair(r-387.,.21))*(.42+wide);
    float label=196.;
    if(r<label+4.) {
        vec2 art=rotate(q,-spin);
        vec3 paint=serpent(art*1.07+vec2(243.,251.));
        vec3 printColor=paint*vec3(.95,.95,.85)+pearl*(.025+.068*wide);
        disc=mix(disc,printColor,1.-smoothstep(label-.75,label+.75,r));
        disc += gold*(.83*hair(r-label,.83)+.41*hair(r-label+6.,.17));
        vec3 pin=mix(vec3(.16,.042,.02),pearl,.46+.42*cos(theta-2.3));
        disc=mix(disc,pin,1.-smoothstep(8.,9.,r));
        disc=mix(disc,vec3(.035,.018,.016),1.-smoothstep(3.,4.,r));
    }
    vec2 glimmer=vec2(cos(angle),sin(angle))*r;
    disc+=gold*flint(glimmer-vec2(0.,390.))*.75;
    return mix(c,disc,1.-smoothstep(rim-1.,rim+1.,r));
}

vec3 jacket(vec2 p) {
    vec2 camera=vec2(11.*sin(.33*moment),9.*cos(.49*moment));
    vec2 source=(p+camera+vec2(34.,54.))/2050.;
    vec3 paint=texture(coverArt,source).rgb;
    vec3 blossoms=texture(flowerArt,vec2(1.-source.x,source.y)*vec2(1.,1.56)).rgb;
    float hot=smoothstep(618.,1460.,p.x);
    float margin=1.-smoothstep(-14.,245.,min(p.y,1000.-p.y));
    float shade=.069+.82*hot+.40*margin;
    vec3 base=vec3(.145,.018,.024)+mix(blossoms,paint,hot)*shade;
    base*=1.-.27*smoothstep(.31,.69,length((p-vec2(920.,530.))/vec2(1670.,975.)));
    vec2 q=(p-vec2(1391.,449.)-camera*.45)/(.956+.024*sin(moment*.28)+.008*meters.x);
    vec3 c=record(q,base);
    c += dust(p,99.,1.44)*.81;
    // One circular wave for each of the four isolated opening piano notes.
    const vec4 notes=vec4(.91,2.105,3.306,4.64);
    for(int i=0;i<4;i++){
        float age=moment-notes[i];
        if(age>0. && age<1.35) {
            float d=length(q)-200.-186.*age;
            c+=gold*.55*exp(-age*1.78)*(hair(d,.64)+.38*exp(-abs(d)/11.));
        }
    }
    return c;
}

vec3 breathRings(vec2 p) {
    float radius=length((p-vec2(960.,180.))*vec2(.68,1.));
    float result=0.;
    for(int i=0;i<4;i++){
        float age=moment-breaths[i]+.047;
        if(age>0. && age<1.02){
            float d=radius-125.-290.*age;
            float power=smoothstep(0.,.058,age)*(1.-smoothstep(.18,1.,age));
            result+=power*(hair(d,.66)*.73+.24*exp(-abs(d)/17.));
        }
    }
    return mix(spring,pearl,.42)*result*(1.-smoothstep(257.,329.,p.y));
}

vec3 soloSound(vec2 p) {
    // Two-sided audio history. Eight rapid accents travel from the centre.
    vec2 q=p-vec2(960.,168.);
    float distance=abs(q.x);
    float age=distance/520.;
    float position=(moment - age - 128.)/6.;
    vec2 level=texture(breakWave,vec2(position,.5)).rg;
    float amp=q.x<0. ? level.x : level.y;
    float h=amp*142.;
    float y=abs(q.y);
    vec3 pigment=mix(gold, q.x<0. ? vec3(1.,.23,.14) : spring, distance/510.);
    float stripe=hair((fract(q.x/4.)-.5)*4.,.80);
    float glint=hair(y-h,1.2);
    float energy=hair(y,h)*stripe*(.42+.39*amp)+.41*glint+.12*exp(-abs(y-h)/12.);
    return pigment*energy*(1.-smoothstep(410.,665.,distance));
}

void main() {
    vec2 p=vec2(uv.x,1.-uv.y)*vec2(1920.,1080.);
    vec3 c=vec3(0.);
    if (sleeve<1.) {
        c=garden(p);
        float top=1.-smoothstep(245.,395.,p.y);
        float wing=smoothstep(340.,875.,abs(p.x-960.));
        vec3 rings=aureole(p,true)+aureole(p,false);
        float weight=meters.x*.084+meters.z*.124;
        c += top*(rings+vec3(1.,.27,.13)*weight*wing);
        c *= 1.-dry*.46;
        c += top*dust(p,74.,1.27)*(.08+.63*meters.y);
        if(moment>73.4 && moment<75.62) c+=breathRings(p);
        if(solo>0.) c+=soloSound(p)*solo;
        c*=1.-cut*.95;
    }
    if(sleeve>0.) c=mix(c,jacket(p),sleeve);
    color=vec4(c,1.);
}
