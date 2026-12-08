---
source: https://partner.steamgames.com/doc/features/steam_controller/action_manifest_file
timestamp: 2026-12-08
title: features_steam_controller_action_manifest_file.md
---

Action Manifest Files
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Features](https://partner.steamgames.com/doc/features) > [Steam Input](https://partner.steamgames.com/doc/features/steam_controller) > [Action Manifest Files](https://partner.steamgames.com/doc/features/steam_controller/action_manifest_file)
##  Overview
Custom configuration files can be included directly within your game depots for a number of benefits:  

  * Official configurations can be checked into Perforce or other revision control tools  

  * Managing configurations between different branches of your game or between a public and private AppID is easier  

  * Updates are atomic rather than being done via two publishing steps in Steamworks


##  Format
The action manifest file is an extension of the [In-Game Actions File](https://partner.steamgames.com/doc/features/steam_controller/iga_file) which includes an extra section containing a list of official configurations broken out by type:  

"Action Manifest" { "configurations" { } "actions" { } "localization" { } } 
For information about the action and localization sections please see the [In-Game Actions File](https://partner.steamgames.com/doc/features/steam_controller/iga_file) documentation.
##  Configuration List
In the controller configuration section the configurations are listed by controller type, then by priority for loading. The "path" value is listed relative to the Action Manifest file's location on-disk.  

"Action Manifest" { "configurations" { "controller_xboxone" { "0" { "path" "xbox_controller.vdf" } } "controller_steamcontroller_gordon" { "0" { "path" "steam_controller.vdf" } "1" { "path" "steam_controller_motion_controls.vdf" } } } "actions" { } "localization" { } } 
  
Supported controller type strings:  
  
  
| Steam Deck Controller  | controller_neptune  |  
| --- | --- |  
| Steam Controller  | controller_steamcontroller_gordon  |  
| Xbox 360  | controller_xbox360  |  
| Xbox One  | controller_xboxone  |  
| Xbox One Elite Controller  | controller_xboxelite  |  
| PlayStation 3 Controller  | controller_ps3  |  
| PlayStation 4 Controller  | controller_ps4  |  
| DualSense Controller  | controller_ps5  |  
| DualSense Edge Controller  | controller_ps5_edge  |  
| Nintendo Switch Pro Controller  | controller_switch_pro  |  
| Nintendo Switch 2 Pro Controller  | controller_switch2_pro  |  
| Nintendo Joy-Con (L)  | controller_switch_joycon_left  |  
| Nintendo Joy-Con (R)  | controller_switch_joycon_right  |  
| Nintendo Joy-Con Pair  | controller_switch_joycon_pair  |  
| Remote Play Touch Controller  | controller_mobile_touch  |  
| Generic Gamepads  | controller_generic  |  
##  Setting up an Action Manifest File
There are two main ways to setup your action manifest file, either starting from scratch or using an existing IGA file.
##  Starting with an In-Game Actions file
##  Step 1 - Setting up Dev-mode for Steam Input
Before editing the Action Manifest File, we need to enable Steam Input dev-mode so that we can export configurations as a developer and receive error messages if we make mistakes when editing the actions manifest.  
  
1) Go to Steam Big PIcture Mode ->Settings->System and turn on Dev mode for Steam  
  
![export_prestep_1.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/export_prestep_1.png)  
  
2) Go to the developer section and turn on "Steam Input Layout Dev Mode"  
  
![export_prestep_2.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/export_prestep_2.png)
##  Step 2 - Save a configuration
If you have an existing IGA file you can save your current configuration out in the controller configuration screen.  
  
1) Select the Gear Icon  
  
![export_step_1.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/export_step_1.png)  
  
2) Select "Export layout"  
  
![export_step_2.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/export_step_2.png)  
  
3) Select a Title and Description for you game and export the configuration.
Reminder: you will want to double check that you've setup localization tokens in the action manifest for each language supported by your game 
##  Step 3 - Find your configuration
Next you will run the following Steam URL to dump the configuration into your OS-specific documents folder, ex: My Documents on Windows (replace `[your app id]` with your title's AppID):  
  
Windows Commandline:  

start steam://dumpcontrollerconfig?appid=[your app id]
  
SteamOS devices:  
  
Use the `Get Controller Config` command in the devkit tool (on the default Devkits tab - see [steamdeck/loadgames](https://partner.steamgames.com/doc/steamdeck/loadgames)  
  
Linux Commandline (requires desktop mode on SteamOS devices):  

xdg-open steam://dumpcontrollerconfig?appid=[your app id]
The Linux command writes out a .vdf file to /tmp  
  
Copy both the configuration and your existing IGA file into the desired location inside the game folder.
##  Step 4 - Convert the IGA file to Action Manifest file
To convert your IGA file to an Action Manifest edit the file and add a "configuration" section including a listing for the controller configuration you just exported. This is an example from the Steamworks SDK:  

"configurations" { "controller_xboxone" { "0" { "path" "xbox_controller.vdf" } } "controller_steamcontroller_gordon" { "0" { "path" "steam_controller.vdf" } } } 
##  Step 5 - Set the Steamworks settings
To set your Steamworks settings in the partner site, navigate to the Steam Input settings. Next set the dropdown to "Custom Configuration (Bundled with game)" and enter the path where the action manifest is located:  
  
![gamebundledconfigdropdown.PNG](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/gamebundledconfigdropdown.PNG)
##  Debugging a game that uses an Action Manifest File
When running the game through Steam the Action Manifest file will automatically be pulled from your game depots. If you're running via the IDE and have the game installed Steam will also use the Action Manifest file from your Steam depots. However if you're running without the game installed in Steam or have local changes you need to make then you can override the Action Manifest path with the SetInputActionManifestPath API call. This override will be remembered for the rest of the Steam session. There's an example of it's use in the Steamworks SDK:  

char rgchCWD[1024]; if ( !_getcwd( rgchCWD, sizeof( rgchCWD ) ) ) { strcpy( rgchCWD, "." ); } char rgchFullPath[1024]; #if defined(_WIN32) _snprintf( rgchFullPath, sizeof( rgchFullPath ), "%s\\\%s", rgchCWD, "steam_input_manifest.vdf" ); #elif defined(OSX) _snprintf( rgchFullPath, sizeof( rgchFullPath ), "%s/steamworksexample.app/Contents/Resources/%s", rgchCWD, "steam_input_manifest.vdf" ); #else _snprintf( rgchFullPath, sizeof( rgchFullPath ), "%s/%s", rgchCWD, "steam_input_manifest.vdf" ); #endif SteamInput()->SetInputActionManifestFilePath( rgchFullPath ); 
