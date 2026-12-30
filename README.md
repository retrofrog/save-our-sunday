# Save Our Sunday

## ▶ [Play it live in your browser](https://retrofrog.github.io/save-our-sunday/)

Free, with no login or install. Works on PC and phone.

[![Title screen: click to play](docs/title.png)](https://retrofrog.github.io/save-our-sunday/)

A cute roguelike survivor game for one or two players. Kopi the bear and Susu the panda went camping, and the chores came too. Last eight minutes in the forest or jungle, then send The Monday home.

## Run it yourself

Download or clone this repo and open `index.html` in Chrome, Edge or Firefox. The whole game is that one file: there is nothing to install or build. It also works on a phone or tablet with touch controls.

## Controls

| Action | 1 player | 2 players: Susu | 2 players: Kopi |
|---|---|---|---|
| Move | WASD or arrows | WASD | Arrow keys |
| Roll | F | F | / |
| Hug | Space or Enter | Space or Enter | Space or Enter |
| Swap leader | Q | | |

Esc pauses and M mutes. The title screen has a full screen button where the browser supports it.

**On a phone or tablet:** drag to move and tap to roll. With 2 players, each person uses their own half of the screen, and playing sideways gives more room.

## Outfits to unlock

| Set | How to earn it |
|---|---|
| Pyjama party | Send The Monday home once |
| Bee and honey | Win a 2 player run |
| Star heroes | Find 6 secrets |

## Windows app (optional, on hold)

The browser version comes first for now, so this build may be older than the game.

1. Open the [latest release](../../releases/latest).
2. Download `SaveOurSunday-<version>-portable.exe` and double-click it. There is nothing to install.

The file is not code-signed, so Windows SmartScreen may warn you the first time. Choose **More info**, then **Run anyway**. The game needs 64-bit Windows 10 or later and works offline.

## Work on the game

The whole game is `index.html`. Edit it and refresh the browser to see the change. The commands below are only for the Windows app.

```
npm install
npm start              # run the desktop app
npm run build:win      # portable .exe in dist/
npm run build:installer  # installer, on Windows only
```

`scripts/prepare.js` copies the game into `desktop/app` and swaps the online font for the bundled one.

## Credits

The Grandstander font is used under the SIL Open Font License. See `desktop/fonts/OFL.txt`.
