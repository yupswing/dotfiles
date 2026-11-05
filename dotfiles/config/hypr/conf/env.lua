-- Variabili d'ambiente
-- Doc: https://wiki.hypr.land/Configuring/Advanced-and-Cool/Environment-variables/
hl.env("XDG_CURRENT_DESKTOP", "Hyprland")
hl.env("XDG_SESSION_DESKTOP", "Hyprland")
hl.env("XDG_SESSION_TYPE", "wayland")

hl.env("XCURSOR_THEME", "Vimix-white-cursors")
hl.env("XCURSOR_SIZE", "28")
hl.env("HYPRCURSOR_SIZE", "28")

-- Forza Electron/Chromium/VS Code su Wayland (Ozone)
hl.env("ELECTRON_ENABLE_WAYLAND", "1")
hl.env("ELECTRON_OZONE_PLATFORM_HINT", "auto")
hl.env("OZONE_PLATFORM_HINT", "auto")
hl.env("GTK_USE_PORTAL", "1")

-- Alcune cose per app specifiche
hl.env("KITTY_ENABLE_WAYLAND", "1")

-- #TAG_LINUX_THEME
-- GTK: niente GTK_THEME. Lo riceve solo chi parte da Hyprland, non le app avviate
-- da D-Bus (es. File Roller), quindi lo stesso programma si apriva a volte col
-- tema e a volte senza. GTK3 prende il tema da settings.ini/gsettings, GTK4
-- (libadwaita) da ~/.config/gtk-4.0/gtk.css se presente.
hl.env("GTK_APPLICATION_PREFER_DARK_THEME", "1")
-- Tema/icone/dark mode stanno in dconf (non in un file): le riapplico a ogni avvio, costa nulla
hl.exec_cmd([[
  gsettings set org.gnome.desktop.interface gtk-theme '{{@@ GTK_THEME @@}}' &&
  gsettings set org.gnome.desktop.interface icon-theme 'Tela-dark' &&
  gsettings set org.gnome.desktop.interface color-scheme 'prefer-dark'
]])
-- Qt
hl.env("QT_QPA_PLATFORM", "wayland;xcb")
hl.env("QT_QPA_PLATFORMTHEME", "gtk3")
hl.env("QT_WAYLAND_DISABLE_WINDOWDECORATION", "1")
