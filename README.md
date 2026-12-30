# Save Our Sunday

![Title screen](docs/title.png)

A cute roguelike survivor game for one or two players. Kopi the bear and Susu the panda went camping, and the chores came too. Last eight minutes in the forest or jungle, then send The Monday home.

## Play on Windows

1. Open the [latest release](../../releases/latest).
2. Download `SaveOurSunday-<version>-portable.exe` and double-click it. There is nothing to install.

The file is not code-signed, so Windows SmartScreen may warn you the first time. Choose **More info**, then **Run anyway**. The game needs 64-bit Windows 10 or later and works offline.

## Controls

| Action | 1 player | 2 players: Susu | 2 players: Kopi |
|---|---|---|---|
| Move | WASD or arrows | WASD | Arrow keys |
| Roll | F | F | / |
| Hug | Space or Enter | Space or Enter | Space or Enter |
| Swap leader | Q | | |

Esc pauses, M mutes and F11 toggles full screen (Windows app only).

## Work on the game

The whole game is `index.html`. Open it in a browser to play or test it.

```
npm install
npm start              # run the desktop app
npm run build:win      # portable .exe in dist/
npm run build:installer  # installer, on Windows only
```

`scripts/prepare.js` copies the game into `desktop/app` and swaps the online font for the bundled one.

## Credits

The Grandstander font is used under the SIL Open Font License. See `desktop/fonts/OFL.txt`.
