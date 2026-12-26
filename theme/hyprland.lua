-- Loaded only while this theme is current. Reloading a different theme
-- drops the shader along with the border colours.
local active = "#ff9d00"
local inactive = "#643600"
hl.config({
  decoration = {
    screen_shader = os.getenv("HOME") .. "/.local/state/omarchy/current/theme/ember.frag",
  },
  general = { col = { active_border = active, inactive_border = inactive } },
  group = { col = { border_active = active, border_inactive = inactive } },
})
