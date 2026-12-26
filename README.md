# Ember

Ember is an Omarchy bar widget for a dark, amber desktop. The theme gives terminal text, highlights and status colours distinct roles. A Hyprland screen shader also covers composited content such as web pages, photos and apps that use their own colours.

![Ember palette preview on a plain background](preview.png)

## Quick install

Run `omarchy plugin add https://github.com/TimExcellent/omarchy-ember.git --enable`. The widget starts in manual mode. No shortcut is added automatically. The theme is installed on first activation.

## Use

Click the half-sun to switch on or off. The full sun means Ember is active. Right-click to enable or disable the local 21:00–07:00 schedule. A clock appears when scheduling is on. Enabling applies the current period immediately. Disabling keeps the current theme. A manual change lasts until the next boundary. Leave the widget enabled for automatic switching. It checks local time every 30 seconds while scheduled, including after waking from sleep.

The controller also works from a terminal.

```sh
cd ~/.config/omarchy/plugins/tmd.ember
./ember toggle
./ember schedule 22:30 06:45
./ember schedule off
./ember off
./ember status
```

For a shortcut, check `omarchy menu keybindings --print` first. If free, add this line to `~/.config/hypr/bindings.lua` and check `hyprctl reload` and `hyprctl configerrors`.

```lua
o.bind("SUPER + ALT + N", "Toggle Ember", "$HOME/.config/omarchy/plugins/tmd.ember/ember toggle")
```

## Dependencies and local installation

Tested on Omarchy 4.6.3 with Hyprland 0.57.2, Omarchy Shell (Quickshell), Python 3.11+ and the stock Ristretto backgrounds. Review the code first. For a local install run these commands from the extracted project directory.

```sh
dest="$HOME/.config/omarchy/plugins/tmd.ember"
omarchy plugin validate . &&
mkdir -p "$HOME/.config/omarchy/plugins" &&
mkdir "$dest" &&
cp -r manifest.json BarWidget.qml i18n theme ember "$dest/" &&
chmod +x "$dest/ember" &&
omarchy-shell shell rescanPlugins &&
omarchy plugin enable tmd.ember --section right
```

## Colour choices

| Role | RGB hex | Purpose |
| --- | --- | --- |
| Background | #140900 | Low, warm shadow |
| Body | #ffc400 | Amber reading text, 12.30 to 1 contrast against the background |
| Selection | #592900 | Dark copper under light text |
| Error | #ff4800 | Vermilion |
| Success | #a6ce00 | Yellow-green |
| Warning | #ffda00 | Bright gold |
| Blue ANSI slot | #e98b00 | Ochre links and directory names |

Every RGB entry ends in 00. The shader leaves these entries alone, maps pure blue to copper so blue text stays visible against black, caps white at amber and outputs zero blue. Some other colours will look alike. Switch off for colour-sensitive work. This affects all Hyprland outputs. Screen captures, hardware cursors, direct scanout and content outside the session may bypass the shader. Zero digital blue does not establish zero blue wavelengths from the panel. Brightness and the existing night-light settings are left alone.

## Files, removal and recovery

On first use Ember copies its theme including a small Hyprland Lua module and shader to `~/.config/omarchy/themes/ember-night`. It copies Launch and Industrial Moon locally from Omarchy's Ristretto theme. No wallpaper is bundled or downloaded. A pre-existing unrelated theme or active screen shader blocks activation from the controller. Avoid combining with another scheduler. Settings and the previous theme name live in `~/.local/state/omarchy/ember`. Switching uses the standard Omarchy theme command, including its normal app, browser and splash retints. Omarchy remembers the wallpaper.

Use the widget or controller to save the previous theme. Picking Ember Night directly from the theme menu bypasses that step. If necessary, run `omarchy theme set tokyo-night` to recover. To uninstall, disable scheduling, switch off, remove the optional binding and run `omarchy plugin remove tmd.ember`. The two directories above can then be removed after checking for personal edits. Updates preserve the installed theme. Move its folder aside while off and run `./ember prepare` to regenerate from the current plugin version.

## Development

Run `python3 -B -m unittest -v`, `glslangValidator theme/ember.frag`, `omarchy plugin validate .` and `omarchy agent look plugin .`. After `./ember prepare`, preview with `omarchy agent look theme ~/.config/omarchy/themes/ember-night`. The preview simulates the theme before screen filtering.

## License

Ember is available under the [MIT license](LICENSE). The preview was rendered with Omarchy's theme preview tool on a plain background. Ristretto wallpaper files are read from your own installation and remain subject to their original terms.
