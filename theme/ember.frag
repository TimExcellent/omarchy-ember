#version 320 es
precision highp float;
in vec2 v_texcoord;
uniform sampler2D tex;
out vec4 fragColor;

void main() {
    vec4 pixel = texture(tex, v_texcoord);
    // Leave every palette colour untouched. Give even pure blue text a
    // copper floor, while mapping white to the theme's reading colour.
    vec2 warm = max(pixel.rg, pixel.b * vec2(0.80, 0.34));
    warm.g = min(warm.g, 1.0 - pixel.b * (59.0 / 255.0));
    fragColor = vec4(warm, 0.0, pixel.a);
}
