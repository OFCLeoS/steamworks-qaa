---
source: https://partner.steamgames.com/doc/features/steam_controller/touch_menus
timestamp: 2026-12-08
title: features_steam_controller_touch_menus.md
---

Touch Menus
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Features](https://partner.steamgames.com/doc/features) > [Steam Input](https://partner.steamgames.com/doc/features/steam_controller) > [Touch Menus](https://partner.steamgames.com/doc/features/steam_controller/touch_menus)
A touch menu is an on-screen overlay of game actions, displayed as a grid of choices selectable with a controller. These are very similar to [Radial Menus](https://partner.steamgames.com/doc/features/steam_controller/radial_menus), except that instead of aiming a virtual pointer to select an action, the player must touch a specific location on the input device.  
  
You can use these to e.g. switch weapons in a first-person shooter, toggle hotkeys in a real-time-strategy game or MMO, or any other use you can think of. Touch menus can be configured in many different ways in both behavior and appearance, and can be adorned with custom labels and icons (provided by either Valve, the developer, or the player).  
  
Here's an example of a touch menu in _[XCOM 2](http://store.steampowered.com/app/268500/XCOM_2/)_ , binding the numeric hotkeys:  
  
![xcom2_touch_menu_button_ex.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/xcom2_touch_menu_button_ex.png)  
  
Touch menus are available in both native and legacy mode, but can only be driven by a trackpad.  
To create a touch menu, select a trackpad in your game's configuration, and select "Touch Menu" as the input style.  
  
![touch_menu_create.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/touch_menu_create.png)  
  
Here's what the touch menu configuration screen looks like:  
  
![xcom2_touch_menu.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/xcom2_touch_menu.png)
##  Basic Options
##  Menu Activation Style
  
This works in the exact same way as it does for [Radial Menus](https://partner.steamgames.com/doc/features/steam_controller/radial_menus).
##  Touch Menu Button Count
  
How many buttons will appear in your touch menu grid. Choices are 2, 4, 7, 9, 12, 13, or 16. Any buttons you leave unbound will simply appear blank, so if you have, say, 14 actions to bind, you should pick "16" and leave two blank.
##  On-Screen Horizontal / Vertical Position
  
Same as in [Radial Menus](https://partner.steamgames.com/doc/features/steam_controller/radial_menus)
##  Menu Opacity
  
Same as in [Radial Menus](https://partner.steamgames.com/doc/features/steam_controller/radial_menus)
##  Menu Size
  
Same as in [Radial Menus](https://partner.steamgames.com/doc/features/steam_controller/radial_menus)
##  Display Binding Label on Button
  
Same as in [Radial Menus](https://partner.steamgames.com/doc/features/steam_controller/radial_menus)
##  Menu Buttons
  
Each "Menu Button X" option can have an action (and/or legacy key binding) assigned to it. The basic configuration screen has four menu buttons, but you can assign up to sixteen (select "Additional Settings" for bindings for menu buttons 5-16).  
  
![xcom2_touch_menu_button.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/xcom2_touch_menu_button.png)
##  Menu Button Icons
  
You can assign icons to each touch menu button, either picking from Valve's default icons, or provide your own.  
  
The method for doing this is identical to the one described in the [Radial Menus](https://partner.steamgames.com/doc/features/steam_controller/radial_menus) document.  
  
Touch menus and radial menus draw from the exact same source files.
##  Further Reading
  * [The Steam Controller Configurator's Untapped Power](http://www.gamasutra.com/blogs/LarsDoucet/20170125/289904/The_Steam_Controller_Configurators_Untapped_Power.php)  

  * [Input Sources](https://partner.steamgames.com/doc/features/steam_controller/input_source)  

  * [Input Source Modes](https://partner.steamgames.com/doc/features/steam_controller/input_source_modes)  

  * [Mode Shifting](https://partner.steamgames.com/doc/features/steam_controller/mode_shifting)  

  * [Mouse Regions](https://partner.steamgames.com/doc/features/steam_controller/mouse_regions)  

  * [Radial Menus](https://partner.steamgames.com/doc/features/steam_controller/radial_menus)

  

