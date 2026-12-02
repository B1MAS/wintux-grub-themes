# WinTux for Kali Linux and Windows 11

Two **1920×1200** GRUB themes for a dual-boot setup. Use the arrow keys to select Kali Linux and the left hand lights up. Select Windows 11 and the Windows logo in the right hand glows blue. Each GIF shows a close-up of both menu states.

| Turquoise Kali dragon | Classic Tux penguin |
| --- | --- |
| ![Switching between the Kali dragon and Windows 11](previews/dragon.gif) | ![Switching between Tux and Windows 11](previews/tux.gif) |
| [Download the Dragon theme](https://github.com/B1MAS/wintux-grub-themes/releases/download/v1.0.0/WinTux-Dragon-1920x1200.zip) | [Download the Tux theme](https://github.com/B1MAS/wintux-grub-themes/releases/download/v1.0.0/WinTux-Tux-1920x1200.zip) |

## Installation on Kali Linux

Both themes require a graphical GRUB menu with existing entries for Kali Linux and Windows. To check whether GRUB supports `1920x1200`, press **c** at the boot menu, run `videoinfo`, and press **Esc** to return.

1. Download and extract the ZIP for your preferred theme.
2. Open a terminal in the extracted folder that contains `install.sh`.
3. Run `sudo sh install.sh`, then reboot.

The installer copies the theme files to `/boot/grub/themes/`, writes the settings to `/etc/default/grub.d/99-wintux11.cfg`, and runs `update-grub`. The boot menu waits eight seconds for a selection. To switch themes, run the other theme's installer.

To restore your previous appearance, remove the WinTux settings and update GRUB.

```sh
sudo rm -f /etc/default/grub.d/99-wintux11.cfg
sudo update-grub
```

## Credits

The layout and fonts come from AlexanderKh's [WinTux Dualboot Fullscreen GRUB Theme](https://github.com/AlexanderKh/wintux-dualboot-fullscreen-grub-theme). The hands are based on [WinTux Dualboot by ABOhiccups](https://www.pling.com/p/1497147/). The artwork for these two variants was adapted with ImageGen. Both ZIPs include the original attribution notices and font licenses.
