# WinTux для Kali Linux и Windows 11

Две темы GRUB для экрана **1920×1200**. При выборе Kali подсвечивается левая ладонь, при выборе Windows 11 загорается синий знак справа. Каждая GIF показывает два кадра темы крупным планом. В меню кадр меняется при выборе пункта стрелками.

| Бирюзовый дракон Kali | Классический пингвин Tux |
| --- | --- |
| ![Дракон Kali и Windows 11](previews/dragon.gif) | ![Пингвин Tux и Windows 11](previews/tux.gif) |
| [Скачать тему с драконом](https://github.com/B1MAS/wintux-grub-themes/releases/download/v1.0.0/WinTux-Dragon-1920x1200.zip) | [Скачать тему с пингвином](https://github.com/B1MAS/wintux-grub-themes/releases/download/v1.0.0/WinTux-Tux-1920x1200.zip) |

## Установка в Kali

Темы рассчитаны на уже настроенный графический GRUB с пунктами Kali Linux и Windows. Проверить доступность режима `1920x1200` можно командой `videoinfo` в консоли GRUB (клавиша **c** в меню, **Esc** для возврата).

1. Скачайте ZIP нужного варианта и распакуйте его.
2. Откройте терминал в распакованной папке, где лежит `install.sh`.
3. Выполните `sudo sh install.sh`, затем перезагрузите компьютер.

Скрипт копирует ресурсы в `/boot/grub/themes/`, создаёт настройку `/etc/default/grub.d/99-wintux11.cfg` и запускает `update-grub`. Меню ждёт выбора восемь секунд. Чтобы сменить оформление, запустите установщик второго варианта.

Чтобы вернуть прежнее оформление, удалите настройку темы и обновите GRUB:

```sh
sudo rm -f /etc/default/grub.d/99-wintux11.cfg
sudo update-grub
```

## Основа и авторы

Компоновка и шрифты взяты из [WinTux Dualboot Fullscreen GRUB Theme](https://github.com/AlexanderKh/wintux-dualboot-fullscreen-grub-theme) от AlexanderKh. Основа композиции с руками — [WinTux Dualboot](https://www.pling.com/p/1497147/) от ABOhiccups. Для этих вариантов графика переработана с помощью ImageGen. Исходные уведомления об авторстве и лицензии шрифтов включены в оба архива.
