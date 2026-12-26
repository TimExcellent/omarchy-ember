# Ember

A screen-wide blue-channel filter for Omarchy. Toggle it from the bar, use a keyboard shortcut or set an overnight schedule. Ember works with your current theme and wallpaper.

![Ember filter and colour comparison](preview.png)

## Install

```sh
omarchy plugin add https://github.com/TimExcellent/omarchy-ember.git --enable
```

Requires Omarchy Shell, a Lua-configured Hyprland with `hyprctl eval` and Python 3.10+. Tested on Omarchy 4.6.3 with Hyprland 0.57.2. No additional theme, internet service or background daemon is needed.

## Controls

- Click the half-sun in the bar to turn the filter on. Click the full sun to turn it off.
- Right-click to enable the 21:00–07:00 local schedule. A clock appears. Right-click again to stop scheduling and keep the current state.
- A manual toggle overrides the schedule until the next scheduled change. Enabling a schedule applies the current period immediately.

To choose different hours or control Ember from the terminal, run these commands individually.

```sh
cd ~/.config/omarchy/plugins/tmd.ember
./ember schedule 22:30 06:45
./ember status
./ember toggle
./ember schedule off
./ember off
```

For an optional shortcut, check `omarchy menu keybindings --print` for conflicts. If available, add this line to `~/.config/hypr/bindings.lua`, then run `hyprctl reload` and `hyprctl configerrors`.

```lua
o.bind("SUPER + ALT + N", "Toggle Ember filter", "$HOME/.config/omarchy/plugins/tmd.ember/ember toggle")
```

## How it works

Ember sets Hyprland's runtime screen shader. It leaves pixels with no blue component unchanged, maps white to amber, and gives saturated blue a copper tint so blue links remain visible. All composited outputs are affected. Some colours will look alike. Switch off for colour-sensitive work.

The shader writes zero to the blue channel. Physical panel emissions depend on the display. Hardware cursors, screen captures, direct scanout and content outside the session may bypass the effect. Ember leaves brightness, night light and theme selection alone.

Hyprland has one screen shader slot. Ember refuses to replace another active shader and skips a scheduled activation if the slot is busy. While the filter or schedule is enabled, the widget checks every 30 seconds for schedule changes and restores an active filter after a configuration reload. Keep the widget enabled for this behaviour. Preferences live in `~/.local/state/omarchy/ember/filter.json`.

## Upgrade from 0.1

Version 0.2 removes the theme installer and switcher. Before upgrading, disable the old schedule and toggle the old Ember Night theme off. Its theme-local shader will otherwise occupy the shader slot. Back up the old local theme directory before installing the optional, separate [Ember Night palette](https://github.com/TimExcellent/omarchy-ember-night-theme). Version 0.2 uses a separate preferences file and starts in manual mode.

## Remove

```sh
~/.config/omarchy/plugins/tmd.ember/ember schedule off
~/.config/omarchy/plugins/tmd.ember/ember off
omarchy plugin remove tmd.ember
```

Remove the optional shortcut if you added it. If the plugin was already removed, `hyprctl reload` clears residual runtime settings.

## Checks

Run `omarchy plugin validate .`, `python3 -B -m unittest -v` and `glslangValidator ember.frag`. Preview the bar widget with `omarchy agent look plugin .`.

[MIT license](LICENSE)
