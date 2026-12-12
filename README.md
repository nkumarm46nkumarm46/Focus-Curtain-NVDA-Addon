# Focus Curtain NVDA Add-on

**Version:** 2.4  
**Author:** Naveen Kumar M  
**Organisation:** EnAble India  
**Repository:** https://github.com/nkumarm46nkumarm46/Focus-Curtain-NVDA-Addon

## Overview

Focus Curtain automates NVDA’s built-in Screen Curtain according to the application that currently has focus. You can add individual applications to a saved list. Screen Curtain is enabled when focus moves to an application in that list and disabled when focus moves to an application that is not selected. An all-applications mode is also available.

## Features

- Automatically enables Screen Curtain for applications in the selected application list.
- Automatically disables Screen Curtain for applications that are not selected.
- Provides an all-applications mode.
- Saves the selected application list and mode in the NVDA configuration folder so the settings are retained when NVDA restarts.

## Keyboard shortcuts

### NVDA+G — Add or remove the current application

Move focus to the application and press **NVDA+G**. If the application is not in the list, it is added. If it is already in the list, it is removed. The add-on announces the action. Adding an application enables application-based automation.

### NVDA+H — Toggle Screen Curtain for all applications

Press **NVDA+H** to enable Screen Curtain for all applications. Press it again to turn Screen Curtain off and leave all-applications mode. **Turning all-applications mode off also clears the per-application selection list.** Add applications again with NVDA+G if you want to use application-based automation.

## How application-based automation works

1. Switch to the application you want Screen Curtain to cover.
2. Press NVDA+G to add that application.
3. Switch between applications. Screen Curtain is enabled for applications in the list and disabled for applications not in the list.
4. To remove an application, focus it and press NVDA+G again.

The add-on identifies applications using the application name reported by NVDA. It does not provide a graphical settings dialog or a browseable list of saved applications.

## Settings and data

Settings are stored in `focusCurtainSettings.json` in the NVDA configuration folder. The file contains the automation-enabled state, all-applications mode, and names of selected applications. The add-on does not include network or cloud synchronisation functionality.

## Behaviour and limitations

- Focus Curtain controls NVDA’s built-in Screen Curtain, which covers the entire display; it does not black out only the focused application window.
- It does not provide separate curtains for individual windows within the same application.
- Application-specific rules depend on NVDA providing an application name for the focused or foreground object. If no name is available, the add-on cannot apply an application-specific rule for that focus event.
- In all-applications mode, Screen Curtain remains enabled as focus moves between applications.
- Turning all-applications mode off with NVDA+H clears the saved per-application list.
- There is no separate pause or disable-automation shortcut.

## Compatibility and testing status

The supplied `manifest.ini` declares **NVDA 2026.1** as the minimum required version and **NVDA 2026.1** as the last tested version. The supplied documentation states that this build had not been executed inside NVDA as part of that documentation update. Please verify installation and behaviour in NVDA before treating the build as tested or publishing it as verified.

## Repository contents

- `globalPlugins/focusCurtain.py` — add-on implementation.
- `manifest.ini` — NVDA add-on metadata.
- `readme.html` — packaged user guide.
- `doc/en/readme.html` — English user guide for NVDA documentation.

## Installation

Install the `.nvda-addon` package through NVDA’s Add-on Store or open the package and follow NVDA’s installation prompts. Restart NVDA if requested. To remove the add-on, locate Focus Curtain in NVDA’s Add-on Store installed add-ons list and use the available remove option. Restart NVDA if requested.

For detailed user instructions, see [`doc/en/readme.html`](doc/en/readme.html).

## Author and organisation

**Naveen Kumar M**  
**EnAble India**  
Survey No. 9, Purva Gainz, 2nd Floor, Beratana Agrahara, Lavakusha Nagar, Hosur Main Road, Bengaluru, Karnataka 560100, India.  
Website: https://www.enableindia.org/

## Licence

No licence file was included in the supplied add-on. The repository owner should choose and add a licence before others are permitted to reuse, modify, or redistribute the source code.
